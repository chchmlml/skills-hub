#!/usr/bin/env python3
"""Single-entry orchestrator for the financial-report-analysis skill.

It wires the mechanical parts of the pipeline in code so the agent runs ONE
command instead of sequencing steps from prose:

  1. Normalize the input report -> <results>/report_context.md
  2. Generate 7 ready-to-use sub-agent prompts (one per chapter/reference)
     into <results>/prompts/, each pointing at the shared context file.
  3. Print the exact instructions for the agent to (a) spawn the 7 sub-agents
     in parallel, (b) drop their outputs into <results>/ch02.md..ch08.md, and
     (c) run aggregate.py to produce the consolidated report.

The middle step (executing the 7 sub-agents) is inherently an agent action and
is intentionally left to the agent runtime.

Usage:
  python3 scripts/run_pipeline.py --input annual_report.pdf --results results
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

DIMS = [
    ("ch02_balance_sheet.md", "资产负债表"),
    ("ch03_income_statement.md", "利润表"),
    ("ch04_cash_flow.md", "现金流量表"),
    ("ch05_comprehensive.md", "综合阅读与财务指标"),
    ("ch06_equity_notes.md", "权益变动与财报附注"),
    ("ch07_management_report.md", "管理层汇报"),
    ("ch08_fraud.md", "欺诈与反欺诈"),
]

PROMPT_TEMPLATE = """你是财报分析的子分析师，只负责【{dim}】这一个维度。
1. 先读取参考：{skill_dir}/references/{ref}
2. 以下是待分析公司的财报上下文（report_context）：
   —— 财报见文件：{context_path} ——
3. 严格按该参考第五章"子分析师执行协议"的方法与输出 schema 执行，只分析本维度，不越界。
4. 输出必须严格使用参考中定义的"### 维度：{dim}"块（核心结论 / 关键指标表 / 红旗信号表 / 排除建议），不要额外加其它章节。
"""


def main() -> None:
    ap = argparse.ArgumentParser(description="Orchestrate the 7-dimension financial-report pipeline")
    ap.add_argument("--input", required=True, help="Annual report (pdf/txt/md/json/csv)")
    ap.add_argument("--results", default="results", help="Working dir for context/prompts/outputs")
    ap.add_argument("--skill-dir", default=None, help="Skill root (auto-detected if omitted)")
    args = ap.parse_args()

    skill_dir = Path(args.skill_dir).resolve() if args.skill_dir else Path(__file__).resolve().parent.parent
    res_dir = Path(args.results)
    res_dir.mkdir(parents=True, exist_ok=True)
    prompts_dir = res_dir / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)

    # Step 1: normalize input.
    sys.path.insert(0, str(skill_dir / "scripts"))
    from parse_report import normalize  # noqa: E402
    src = Path(args.input)
    if not src.exists():
        sys.stderr.write(f"ERROR: input not found: {src}\n")
        raise SystemExit(2)
    context = normalize(src)
    context_path = res_dir / "report_context.md"
    context_path.write_text(f"# 财报上下文（来源：{src.name}）\n\n{context}\n", encoding="utf-8")

    # Step 2: generate 7 sub-agent prompts.
    for ref, dim in DIMS:
        prompt = PROMPT_TEMPLATE.format(
            dim=dim, ref=ref, skill_dir=skill_dir, context_path=context_path
        )
        (prompts_dir / f"{ref.replace('.md', '')}.prompt.md").write_text(prompt, encoding="utf-8")

    # Step 3: print execution instructions.
    print(f"OK: context -> {context_path}")
    print(f"OK: 7 sub-agent prompts -> {prompts_dir}/")
    print("\nNEXT (agent action):")
    print("  1. Spawn the 7 sub-agents IN PARALLEL, one per prompt file in prompts/.")
    print("  2. Save each sub-agent's reply to results/ch02.md ... results/ch08.md")
    print("     (filename = the chapter key: ch02_balance_sheet -> results/ch02.md, etc.)")
    print("  3. Run:")
    print(f"       python3 {skill_dir/'scripts'/'aggregate.py'} --results {res_dir} --out {res_dir/'consolidated_report.md'}")


if __name__ == "__main__":
    main()
