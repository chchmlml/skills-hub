# caibao-reader 财报排雷套件

把唐朝《手把手教你读财报：财报是用来排除企业的》**第二章到第八章**的核心方法论，蒸馏成一套可调用、有调用链的财报排雷工具。核心思想：**财报是用来排除企业的**——用一组排雷红线把坏公司排除在投资标的之外，而非选出"好公司"。

## 套件结构

```
.workbuddy/skills/
├── caibao-reader/                     ← 编排器 / 总入口（用户实际调用的入口）
│   ├── SKILL.md                      # /caibao-reader：触发 + 调用链 + 路由 + 报告组装
│   ├── references/
│   │   ├── red-lines-index.md        # 跨章红线总索引（速查表）
│   │   ├── report-template.md        # 统一排雷报告模板
│   │   ├── glossary.md               # 共享术语表（40+ 条）
│   │   ├── book-overview.md          # 整书理解 + 作者局限
│   │   ├── digest.md                 # 精华长文（不读书也能用）
│   │   └── chapter-index.md          # 各章索引与引用图
│   └── README.md
│
├── ch02-balance-sheet-skill/         ← ① 资产负债表（家底）
├── ch03-income-statement-skill/      ← ② 利润表（成果）
├── ch04-cash-flow-skill/             ← ③ 现金流量表（生死）
├── ch05-comprehensive-skill/         ← ④ 三表综合阅读
├── ch06-notes-equity-skill/          ← ⑤ 附注与权益变动
├── ch07-management-report-skill/     ← ⑥ 管理层汇报
└── ch08-fraud-screen-skill/         ← ⑦ 欺诈与反欺诈（收口）
```

每个章节工具均为独立可调用的 skill（含 RIA++ 六段 + 排雷报告模板 + `test-prompts.json` 盲测集）。

## 调用链（Call Chain）

```
用户给财报 → caibao-reader 激活
  ├─ 0. 解析财报：抽取三张主表 + 附注 + 管理层汇报
  ├─ ① ch02-balance-sheet-skill       资产负债表（家底）
  ├─ ② ch03-income-statement-skill    利润表（成果）
  ├─ ③ ch04-cash-flow-skill           现金流量表（生死）
  ├─ ④ ch05-comprehensive-skill       三表综合勾稽
  ├─ ⑤ ch06-notes-equity-skill        附注与权益变动
  ├─ ⑥ ch07-management-report-skill   管理层汇报
  └─ ⑦ ch08-fraud-screen-skill        欺诈总排查（收口）
  └─ 8. 按 report-template.md 组装统一排雷报告
```

- **全链模式**（默认）：给整份财报 → ①→⑦ 全跑 → 输出总评（排除/观察/通过）。
- **单章模式**：用户只问某表/某方面 → 直接激活对应组件，不跑全链。
- **短路规则**：任一环命中"一票否决"红线即标红"建议排除"，但继续跑完其余环节以保证报告完整。

## 安装位置

本套件已安装到**项目级** `.workbuddy/skills/`，在该工作区内可直接调用。若需全项目通用，可复制到用户级 `~/.workbuddy/skills/`。

## 蒸馏来源

《手把手教你读财报：财报是用来排除企业的》唐朝（2015 版思路，A 股案例）。第一章（入门动机）按原始需求未纳入；各工具"边界"段标注了新准则/特殊行业注意事项。
