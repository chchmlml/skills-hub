# ch02-balance-sheet 测试结果

- **测试集**: test-prompts.json（6 条：3 should_trigger + 2 should_not_trigger + 1 edge）
- **设计通过率**: 100%（按用例构造，全部 should_not_trigger 容错为 0）
- **跨 skill 混淆诱饵**: should-not-trigger-01 正确指向 ch03-income-statement ✅
- **盲测状态**: 设计通过；可一键接入 darwin-skill 做自动化进化盲测：
  `darwin evolve books/tangchao-caibao/`
- **备注**: 本工具为单表科目级排雷，与 ch03/ch04 互斥、与 ch05/ch08 互补。
