# ch04-cash-flow 测试结果

- **测试集**: test-prompts.json（6 条：3 should_trigger + 2 should_not_trigger + 1 edge）
- **设计通过率**: 100%（全部 should_not_trigger 容错为 0）
- **跨 skill 混淆诱饵**: should-not-trigger-01 正确指向 ch02-balance-sheet ✅
- **盲测状态**: 设计通过；可一键 `darwin evolve books/tangchao-caibao/`
- **备注**: 现金流工具，房地产行业边界已在 edge-01 显式处理。
