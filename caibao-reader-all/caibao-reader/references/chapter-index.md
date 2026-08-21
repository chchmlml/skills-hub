# 《手把手教你读财报》— Skill Index

> 本书由 cangjie-skill 蒸馏，共产出 **7** 个 skills（对应第二章至第八章）。
> 处理时间: 2026-08-21

## 关于这本书
- **作者**: 唐朝
- **出版年**: 2015（首版）
- **一句话主旨**: 财报是用来排除企业的——用逐章的排雷红线把坏公司筛出去。
- **整书理解**: 见 [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md)
- **精华长文**: [DIGEST.md](./DIGEST.md)
- **术语词典**: [GLOSSARY.md](./GLOSSARY.md)

---

## Skill 列表（按书本章节顺序）

### 单表工具（基础层）
- [`ch02-balance-sheet-skill`](../ch02-balance-sheet-skill/SKILL.md) — 资产负债表排雷：先看家底，四比值+18条红线（投资高手关心的表）
- [`ch03-income-statement-skill`](../ch03-income-statement-skill/SKILL.md) — 利润表排雷：营收/毛利率/费用率/收现比（资本市场追捧的表）
- [`ch04-cash-flow-skill`](../ch04-cash-flow-skill/SKILL.md) — 现金流量表排雷：经营/投资/筹资肖像、生死线（事关存亡的表）

### 综合与深挖（进阶层）
- [`ch05-comprehensive-skill`](../ch05-comprehensive-skill/SKILL.md) — 三表综合阅读：勾稽、杜邦、同业对比、整体质量
- [`ch06-notes-equity-skill`](../ch06-notes-equity-skill/SKILL.md) — 权益变动表与附注排雷：挖正文看不见的风险
- [`ch07-management-report-skill`](../ch07-management-report-skill/SKILL.md) — 管理层汇报排雷：从文字措辞与"温差"里排雷

### 总排查（收口层）
- [`ch08-fraud-screen-skill`](../ch08-fraud-screen-skill/SKILL.md) — 财报欺诈总排查：事反必妖、有疑就杀，跨表+财报外信号

---

## 引用图

```mermaid
graph LR
    ch02[ch02-balance-sheet-skill] -->|composes-with| ch05[ch05-comprehensive-skill]
    ch03[ch03-income-statement-skill] -->|composes-with| ch05
    ch04[ch04-cash-flow-skill] -->|composes-with| ch05
    ch02 -->|composes-with| ch08[ch08-fraud-screen-skill]
    ch03 -->|composes-with| ch08
    ch04 -->|composes-with| ch08
    ch05 -->|composes-with| ch08
    ch06[ch06-notes-equity-skill] -->|composes-with| ch08
    ch07[ch07-management-report-skill] -->|composes-with| ch08
    ch05 -.->|depends-on| ch02
    ch05 -.->|depends-on| ch03
    ch05 -.->|depends-on| ch04
```

图例:
- `-->`  composes-with（组合使用）
- `-.->` depends-on（依赖前置）

---

## 推荐学习 / 使用顺序

1. **ch02-balance-sheet-skill** — 排雷第一站，最详细，建立"先找钱后花钱"的速读习惯
2. **ch03-income-statement-skill** — 看利润但记住"利润≠挣钱"
3. **ch04-cash-flow-skill** — 看生死线，验证利润含金量
4. **ch05-comprehensive-skill** — 三表交叉验证，整体质量判断
5. **ch06-notes-equity-skill** — 附注深挖，正文看不见的风险
6. **ch07-management-report-skill** — 管理层文字排雷
7. **ch08-fraud-screen-skill** — 总排查收口（事反必妖、有疑就杀）

> 实际给一份财报时，可按"单表→综合→附注→管理层→总排查"顺序逐层激活，或直接从 ch08 总排查触发后再下钻。

---

## 安装使用

本目录是构建产物，宿主不会从这里加载 skill。要让 agent 真正调用，把 skill 目录复制到宿主的 skills 目录：

```bash
# 用户级（所有项目可用）
cp -r ch02-balance-sheet-skill ~/.workbuddy/skills/
# …… 其余 6 个同理

# 或项目级
cp -r ch02-balance-sheet-skill /Users/forrest/code/workbuddy/.workbuddy/skills/
```

---

## 接入 darwin-skill

所有 skill 均带有 `test-prompts.json`（darwin-skill 兼容格式），可直接接入自动进化：

```
darwin evolve books/tangchao-caibao/
```

---

## 审计轨迹
- 候选单元池: [candidates/](./candidates/)
- 被淘汰的候选: [rejected/](./rejected/)（本章无淘汰，7 章均通过三重验证）
- BOOK_OVERVIEW: [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md)
- 三重验证: [verified.md](./verified.md)
