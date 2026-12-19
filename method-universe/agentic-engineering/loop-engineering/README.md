# Loop Engineering · 方法卡目录

8 张实际可调用的 R2 工作候选方法卡。先按问题选卡，应用现有 Run/Evidence/验收门禁，记录每次执行；不自动设为 active Skill，不把已生成方法等同已验证能力。

| 实际问题 | 方法卡 |
|---|---|
| 任务从何时算完成？ | [MC-01 完成契约](MC-01-completion-contract.md) |
| 上次做过什么、如何接着做？ | [MC-02 状态恢复](MC-02-state-recovery.md) |
| 如何只修改一个就绪的工作包？ | [MC-03 增量执行](MC-03-incremental-execution.md) |
| 怎样防止生成者自说完成？ | [MC-04 独立验收](MC-04-independent-acceptance.md) |
| 怎样保护已通过的 80%？ | [MC-05 回归保护](MC-05-regression-protection.md) |
| 如何避免无限循环？ | [MC-06 预算与终止](MC-06-budget-termination.md) |
| 修复结果如何成为可复用经验？ | [MC-07 经验沉淀](MC-07-experience-distillation.md) |
| 如何验证新模型或工具真的提高效果？ | [MC-08 受控演进](MC-08-controlled-evolution.md) |

[知识与 16 个模式](https://github.com/shopable-ai/knowledge-universe/blob/main/domains/agentic-engineering/README.md) · [原 R2 快照](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/methods-r2.md) · [本地真实任务接续](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/next-prompt-local-r2.md)

最小调用：MC-01 → 选择 MC-02（恢复）或 MC-03（增量）→ MC-04 验收 → MC-05 回归保护；MC-06 全程约束；MC-07/08 在有真实结果时使用。具体任务按需选择，禁止机械完整执行八卡。真实任务未完成，72/8/20 分流 fixture 已重放但不证明业务效果。
