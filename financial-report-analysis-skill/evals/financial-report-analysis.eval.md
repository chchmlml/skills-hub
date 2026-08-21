# Eval spec — financial-report-analysis-skill

Bundled loss function for the 财报排雷分析 skill. Binary checks verify the skill
is structurally intact; golden cases are seeded input reports the skill should be
able to screen. LLM-judge criteria are printed for manual / autoresearch-universal
grading (the runner does not grade them).

```json
{
  "skill": "financial-report-analysis-skill",
  "criteria": [
    {
      "id": "refs_present",
      "text": "All 7 chapter references exist under references/",
      "type": "command",
      "cmd": "test -f references/ch02_balance_sheet.md && test -f references/ch03_income_statement.md && test -f references/ch04_cash_flow.md && test -f references/ch05_comprehensive.md && test -f references/ch06_equity_notes.md && test -f references/ch07_management_report.md && test -f references/ch08_fraud.md"
    },
    {
      "id": "scripts_compile",
      "text": "All Python scripts compile without syntax errors",
      "type": "command",
      "cmd": "python3 -m py_compile scripts/parse_report.py scripts/aggregate.py scripts/run_pipeline.py scripts/check_pipeline.py scripts/run_evals.py"
    },
    {
      "id": "entrypoints_present",
      "text": "SKILL.md and AGENTS.md exist",
      "type": "command",
      "cmd": "test -f SKILL.md && test -f AGENTS.md"
    },
    {
      "id": "covers_seven_dimensions",
      "text": "The consolidated report must surface all 7 dimensions from the book (资产负债表/利润表/现金流量表/综合/权益附注/管理层/欺诈)",
      "type": "llm-judge"
    },
    {
      "id": "explicit_verdict",
      "text": "The report must state an explicit 排除/关注/保留 verdict with rationale and >=3 verifiable next steps",
      "type": "llm-judge"
    }
  ],
  "golden": [
    { "id": "healthy", "input": "golden_healthy.txt", "expected_status": "pending-first-green" },
    { "id": "redflags", "input": "golden_redflags.txt", "expected_status": "pending-first-green" },
    { "id": "fraud", "input": "golden_fraud.txt", "expected_status": "pending-first-green" }
  ]
}
```

<!-- end of eval spec -->
