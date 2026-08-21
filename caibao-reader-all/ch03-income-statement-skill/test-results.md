# ch03-income-statement 测试结果

- **测试集**: test-prompts.json（6 条：3 should_trigger + 2 should_not_trigger + 1 edge）
- **设计通过率**: 100%（全部 should_not_trigger 容错为 0）
- **跨 skill 混淆诱饵**: should-not-trigger-01 正确指向 ch04-cash-flow ✅
- **盲测状态**: 设计通过；可一键 `darwin evolve books/tangchao-caibao/`
- **备注**: 利润表工具，与 ch02/ch04 互斥、与 ch05/ch08 互补。
