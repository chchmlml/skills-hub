# financial-report-analysis-skill (AGENTS.md)

**Purpose.** A "排除企业" (rule-out-the-bad) financial-report analyzer built on 唐朝's
《手把手教你读财报》 chapters 2–8. It splits a company's annual report into seven
analytical dimensions (balance sheet, income statement, cash flow, comprehensive
ratios, equity & notes, management discussion, fraud detection), analyzes each
dimension **in parallel** via sub-agents, then aggregates into one consolidated
"排除 / 关注 / 保留" report.

**Activation triggers.**
- Slash: `/financial-report-analysis-skill <company / year / file / 排雷 request>`
- Natural language: "财报分析", "读财报", "排雷", "排除企业", "财务造假", "年报分析", "三大报表".
- When the user attaches an annual report (PDF/text) or three-statement data and asks to analyze / screen / check for fraud.

**Usage (for the executing agent).**
1. Normalize the input into a shared `report_context` (use `scripts/parse_report.py` for PDF).
2. Spawn **7 parallel sub-agents** (one per `references/ch0X_*.md`), each restricted to its single dimension and its output schema (the "### 维度：…" block defined in each reference's section 五).
3. Collect the 7 blocks into `results/ch02.md … ch08.md`.
4. Run `scripts/aggregate.py --results results --out consolidated_report.md` to merge and compute the overall verdict (any 排除 → 排除企业; else any 关注 → 重点关注; else 保留).
5. Deliver the consolidated report (template: `assets/report_template.md`) with an explicit verdict and ≥3 verifiable next steps.

**Key files.** `SKILL.md` (full workflow) · `references/` (7 per-chapter frameworks) · `scripts/` (parse/aggregate/orchestrate) · `assets/report_template.md` · `evals/`.

**Boundaries.** Screening/red-flag tool only — not valuation or buy/sell advice. Sub-agents must reason only from supplied data; mark "unable to judge" when data is missing.
