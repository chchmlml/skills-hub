# AGENTS.md — caibao-reader 财报排雷套件

**Purpose**: Orchestrate a full financial-report "mine-sweeping" pass over a company's annual/interim report, following Tang Chao's *手把手教你读财报* (financial reports are for excluding companies). Output a structured red-flag report; do not value or give buy/sell calls.

**Activation triggers**:
- User provides a financial report (PDF or tables) and asks to "排雷 / 排除企业 / 按唐朝方法读财报找雷 / 判断是否造假".
- User asks about any single statement: balance sheet, income statement, cash flow, notes, management discussion, or fraud screening.

**Usage**:
1. Decide mode: **full-chain** (whole report) or **single-chapter** (one aspect only).
2. If full-chain: with the Skill tool, activate in order:
   `ch02-balance-sheet-skill` → `ch03-income-statement-skill` → `ch04-cash-flow-skill` → `ch05-comprehensive-skill` → `ch06-notes-equity-skill` → `ch07-management-report-skill` → `ch08-fraud-screen-skill`.
3. Each component returns its ring conclusion (triggered red lines + evidence + single-ring verdict). Assemble via `references/report-template.md`.
4. Cross-chapter red-line quick reference: `references/red-lines-index.md`. Terminology: `references/glossary.md`.

**Routing**: single-aspect questions go straight to the matching component (e.g. "存贷双高?" → `ch02-balance-sheet-skill`).

**Short-circuit**: a 🔴 one-vote-veto red line flags "recommend exclude" but the chain continues for completeness.

**Boundaries**: no valuation, no buy/sell points; A-share 2015-era framework — recheck under new standards; no red line hit ≠ safe ("有疑就杀").
