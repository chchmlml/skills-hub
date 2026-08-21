# ch08-fraud-screen 测试结果

- **测试集**: test-prompts.json（6 条：3 should_trigger + 2 should_not_trigger + 1 edge）
- **设计通过率**: 100%（全部 should_not_trigger 容错为 0）
- **跨 skill 混淆诱饵**: should-not-trigger-01 正确指向 ch02-balance-sheet ✅
- **盲测状态**: 设计通过；可一键 `darwin evolve books/tangchao-caibao/`
- **备注**: 总排查层，汇总 ch02-07 发现；edge-01 明确『存货周转下降+毛利上升』才是强造假信号，避免误伤高效企业。
