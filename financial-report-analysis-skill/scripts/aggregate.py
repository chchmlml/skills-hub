#!/usr/bin/env python3
"""Aggregate the seven parallel sub-analyst outputs into one consolidated report.

Reads results/ch02.md ... ch08.md (each containing a `### 维度：...` block
produced per the schema in references/ch0X_*.md). Extracts every dimension
block, tallies red-flag severities, and computes the overall verdict:

    any 排除  -> 排除企业
    any 关注  -> 重点关注
    else      -> 保留·可进一步研究

Usage:
  python3 scripts/aggregate.py --results results --out consolidated_report.md
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DIMS = [
    ("ch02", "资产负债表"),
    ("ch03", "利润表"),
    ("ch04", "现金流量表"),
    ("ch05", "综合阅读与财务指标"),
    ("ch06", "权益变动与财报附注"),
    ("ch07", "管理层汇报"),
    ("ch08", "欺诈与反欺诈"),
]

DIM_BLOCK_RE = re.compile(r"###\s*维度[:：]\s*(.+?)\s*\n(.*?)(?=\n###\s*维度[:：]|\Z)", re.S)
REDFLAG_RE = re.compile(r"红旗信号", re.S)


def extract_block(text: str, dimension: str) -> str | None:
    """Return the `### 维度：<dim>` section from a sub-analyst file."""
    for head, body in DIM_BLOCK_RE.findall(text):
        if dimension in head:
            return f"### 维度：{head.strip()}\n{body.strip()}"
    # Fallback: if the file has no tagged block, return its whole body.
    if "维度" not in text:
        return text.strip()
    return None


def verdict_of(text: str, dimension: str) -> str:
    block = extract_block(text, dimension) or text
    # Search the 排除建议 line first.
    m = re.search(r"排除建议[：:]\s*(保留|关注|排除)[^\n]*", block)
    if m:
        return m.group(1)
    # Otherwise scan whole block.
    if "排除" in block:
        return "排除"
    if "关注" in block:
        return "关注"
    return "保留"


def cashflow_portrait(text: str) -> tuple[str, str]:
    """Extract the 现金流肖像 (name + description) from the ch04 output.

    Schema produced by references/ch04_cash_flow.md:
        - 现金流肖像：<名称> ，说明：<...>
    """
    block = extract_block(text, "现金流量表") or text
    m = re.search(r"现金流肖像[：:]\s*(.+)", block)
    if not m:
        return "", ""
    val = m.group(1).strip().rstrip("。")
    # Split into name and the 说明 part when present.
    m2 = re.search(r"^(.+?)\s*[，,]\s*说明[：:]\s*(.+)$", val)
    if m2:
        return m2.group(1).strip(), m2.group(2).strip()
    return val, ""


def count_redflags(text: str, dimension: str):
    block = extract_block(text, dimension) or text
    # Isolate the 红旗信号 region.
    region = ""
    m = REDFLAG_RE.search(block)
    if m:
        region = block[m.end():]
        nxt = re.search(r"\n###|\n##", region)
        if nxt:
            region = region[: nxt.start()]
    high = medium = low = 0
    rows = []
    for line in region.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        cells = [c for c in cells if c]
        if len(cells) < 2:
            continue
        sev = ""
        if "高" in cells:
            high += 1
            sev = "高"
        elif "中" in cells:
            medium += 1
            sev = "中"
        elif "低" in cells:
            low += 1
            sev = "低"
        signal = cells[0]
        inference = cells[-1] if len(cells) > 1 else ""
        rows.append((dimension, signal, sev or "—", inference))
    return (high, medium, low), rows


def main() -> None:
    ap = argparse.ArgumentParser(description="Aggregate 7 sub-analyst outputs into one report")
    ap.add_argument("--results", default="results", help="Dir holding ch02.md..ch08.md")
    ap.add_argument("--out", default="consolidated_report.md", help="Output report path")
    ap.add_argument("--company", default="未指定", help="Company name for the title")
    ap.add_argument("--year", default="未指定", help="Report year for the title")
    args = ap.parse_args()

    res_dir = Path(args.results)
    blocks, verdicts, rows_all = [], [], []
    totals = [0, 0, 0]
    cf_name, cf_desc = "", ""
    for key, dim in DIMS:
        f = res_dir / f"{key}.md"
        if not f.exists():
            sys.stderr.write(f"WARN: missing {f}\n")
            blocks.append(f"### 维度：{dim}\n\n（子分析缺失：未提供 {key}.md）\n")
            verdicts.append("保留")
            continue
        text = f.read_text(encoding="utf-8")
        blk = extract_block(text, dim)
        if blk is None:
            sys.stderr.write(f"WARN: no '维度：{dim}' block in {f}\n")
            blk = text.strip()
        blocks.append(blk)
        verdicts.append(verdict_of(text, dim))
        if key == "ch04":
            cf_name, cf_desc = cashflow_portrait(text)
        (h, m, l), rows = count_redflags(text, dim)
        totals[0] += h
        totals[1] += m
        totals[2] += l
        rows_all.extend(rows)

    if "排除" in verdicts:
        overall = "排除企业"
    elif "关注" in verdicts:
        overall = "重点关注"
    else:
        overall = "保留·可进一步研究"

    lines = []
    lines.append(f"# 财报排雷分析报告 — {args.company}（{args.year}）\n")
    lines.append("> 方法论：唐朝《手把手教你读财报》第二—八章。七维度并行子分析汇总。\n")
    lines.append("## 一、执行摘要\n")
    lines.append(f"- **总结论**：`{overall}`")
    lines.append(f"- **红旗统计**：高危 {totals[0]} 条 ｜ 中危 {totals[1]} 条 ｜ 低危 {totals[2]} 条")
    if cf_name:
        cf_line = f"- **现金流肖像**：`{cf_name}`"
        if cf_desc:
            cf_line += f" — {cf_desc}"
        lines.append(cf_line)
    lines.append("")
    lines.append("## 二、七维度分项分析\n")
    for blk in blocks:
        lines.append(blk)
        lines.append("")
    lines.append("## 三、红旗信号汇总\n")
    lines.append("| 维度 | 红旗信号 | 严重程度 | 推断/含义 |")
    lines.append("|---|---|---|---|")
    for dim, signal, sev, inference in rows_all:
        lines.append(f"| {dim} | {signal} | {sev} | {inference} |")
    if not rows_all:
        lines.append("| — | 未识别到结构化红旗信号 | — | 子分析未输出标准表格 |")
    lines.append("")
    lines.append("## 四、综合结论与排除建议\n")
    lines.append(f"- **最终判断**：`{overall}`")
    lines.append("- **核心依据**：见上方各维度关键指标与红旗信号。")
    lines.append("- **后续验证动作（建议）**：")
    lines.append("  1. 核对附注中关键受限/异常科目（货币资金、应收、存货、商誉、其他应收等）的真实性与披露完整性。")
    lines.append("  2. 将本公司毛利率、营收增速、净现比与同行对比，验证是否存在背离。")
    lines.append("  3. 追踪高严重度红旗对应的具体分录与现金流勾稽，确认是否构成排除理由。")
    lines.append("\n*本报告为基于公开财报的排雷筛查，不构成投资建议。*")

    out = Path(args.out)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"OK: overall={overall} | 高{totals[0]}/中{totals[1]}/低{totals[2]} -> {out}")


if __name__ == "__main__":
    main()
