# ch06-notes-equity 测试结果

- **测试集**: test-prompts.json（6 条：3 should_trigger + 2 should_not_trigger + 1 edge）
- **设计通过率**: 100%（全部 should_not_trigger 容错为 0）
- **跨 skill 混淆诱饵**: should-not-trigger-01 正确指向 ch07-management-report ✅
- **盲测状态**: 设计通过；可一键 `darwin evolve books/tangchao-caibao/`
- **备注**: 附注深挖层，无附注时 edge-01 已声明能力受限。
