# financial-report-analysis-skill

基于唐朝《手把手教你读财报：财报是用来排除企业的》**第二章至第八章**蒸馏而成的财报排雷分析技能。
核心理念：**财报是用来排除企业的**——用七套分析方法并行筛查一家公司，再汇总成一份统一的
"排除 / 关注 / 保留"分析报告。

## 它做什么

把一份财报拆成 7 个维度，**每个维度一个独立参考（references/）、一个并行子分析师**：

| 维度 | 参考 | 关注重点 |
|---|---|---|
| 资产负债表 | `references/ch02_balance_sheet.md` | 货币资金/应收预付存货/生产资产/投资资产/有息负债 |
| 利润表 | `references/ch03_income_statement.md` | 营收含金量/毛利率/费用率/扣非 |
| 现金流量表 | `references/ch04_cash_flow.md` | 三大活动 + 8 种现金流肖像 + 净现比 |
| 综合阅读与财务指标 | `references/ch05_comprehensive.md` | 安全/盈利/成长/营运四类比率 + 勾稽 |
| 权益变动与财报附注 | `references/ch06_equity_notes.md` | 会计政策变更/分红/关联担保/研发资本化 |
| 管理层汇报 | `references/ch07_management_report.md` | 会计数据/董事会报告/重要事项 vs 三表 |
| 欺诈与反欺诈 | `references/ch08_fraud.md` | 10 类操纵手法 → 三表痕迹 → 红旗 |

子分析师**同步（并行）**分析同一份财报，最后由主代理汇总成统一报告。

## 安装

```bash
# 方式一：运行自带安装脚本（自动探测平台）
./install.sh

# 方式二：直接拷贝到技能目录
cp -R financial-report-analysis-skill ~/.workbuddy/skills/
# 通用符号链接（便于跨工具发现）
ln -sfn "$(pwd)/financial-report-analysis-skill" ~/.agents/skills/financial-report-analysis-skill
```

## 使用

新会话中输入：

```
/financial-report-analysis-skill 分析贵州茅台 2023 年报
```

或直接把年报/财报文本/三表数据发给代理，并说"财报分析 / 排雷 / 排除企业"。

流程（技能内部自动执行）：
1. `scripts/parse_report.py` 把输入归一化为共享 `report_context.md`；
2. 主代理**并行派出 7 个子分析师**（每个只读一个维度参考，输出固定 schema）；
3. `scripts/aggregate.py` 合并 7 份结论，统计红旗、给出总结论（任一维度"排除"→排除企业）。

也可一键起手（生成 7 个子代理提示词）：

```bash
python3 scripts/run_pipeline.py --input annual_report.pdf --results results
```

## 验证

```bash
python3 scripts/check_pipeline.py .        # 管线/编译检查
python3 scripts/run_evals.py --validate     # eval 规格校验
```

## 边界

- 本技能是**排雷/排除**工具，不是估值或买卖建议。
- 子分析师只基于所提供数据下结论；数据缺失时标注"无法判断"。
- 所有方法、科目、红旗均源自唐朝原书，参考文件按需加载。

许可证：MIT
