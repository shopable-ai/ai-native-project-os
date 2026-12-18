# R2 来源审计
2026-12-18 · 本轮使用公开检索片段和读取到的公开段落，非全书或全论文通读。来源编号用于 node-map；逐项 claim_basis supported 仅表示该机制在所读范围出现/有直接原则依据，不表示 R2 主归属或方法有效。inferred 是工程综合；不能据此声称行业标准。

| ID | URL/本仓引用 | 版本 / 日期 | 类型 | 阅读范围 | 可支撑内容与限制 |
|---|---|---|---|---|---|
| LEAF | https://doi.org/10.1111/exsy.70442 | 2026-10-07; Expert Systems 43(11), e70442 | journal_review | abstract lines 85–89 | 提出三平面、模式、循环风险；不证明分类为标准或本仓有效 |
| PAP | https://www.oreilly.com/library/view/loop-engineering-for/9781808766411/ | 2026-10; ISBN 9781808766411 | book_catalog | 目录/公开前言 | 主题含调度、Worker-Evaluator、限定自治；非全文 |
| AH | https://www.anthropic.com/research/effective-harnesses-for-long-running-agents | 2025-11-26 | official_engineering | 公开报告开头/摘要片段 | 初始化与后续增量、会话交接；非普遍效果 |
| OH | https://openai.com/index/harness-engineering/ | 2026-02-11 | official_engineering | 公开文章标题/目录片段 | 仓库知识、反馈、环境、架构约束 |
| OS | https://www.oreilly.com/radar/practical-loop-engineering/ | 2026-11-02 | author_article | 公开文章摘要片段 | 目标、停止、约束、人工复核 |
| EV | https://www.anthropic.com/research/demystifying-evals-for-ai-agents | 2026; 访问2026-12-18 | official_engineering | 公开文章开头及搜索摘要 | 多轮行动、状态、评价；未作完整逐段阅读 |
| RE | https://arxiv.org/abs/2210.03629 | 2022-10-06; v3 2023-03-10 | original_paper | 摘要/版本及 PDF 检索片段 | 推理和行动结合 |
| SR | https://arxiv.org/abs/2303.17651 | 2023-03-30; 最新修订号未查 | original_paper | 原始摘要 | 同模型反馈/改写；非独立验收 |
| RF | https://arxiv.org/abs/2303.11366 | 2023-03-20; v4 2023-10-10 | original_paper | 标题、版本与初步摘要线索；机制详细审计待补 | 语言反馈强化学习；不能证明长期业务记忆 |
| GRAPH | https://www.oreilly.com/library/view/graph-engineering/9781808812477/ | 2026-10; ISBN 9781808812477 | book_catalog | 目录，第1–3章 | Loop memory、DAG 与知识图、两图；非全文 |
| RALPH | https://ghuntley.com/ralph/ | 2025-07-14 | author_article | 标题/作者/日期与公开摘要线索 | 原型；安全预算/退出是 R2 约束而非原型已具备 |
| SYM | https://github.com/openai/symphony/blob/main/SPEC.md | main; 未锁 Git SHA，2026-12-18 | public_implementation_spec | §1 lines 179–181 | issue tracker 工作协调和单 issue workspace；不等于运行实测 |
| BE | https://www.anthropic.com/research/building-effective-agents | 2024; 访问2026-12-18 | official_engineering | 官方模式摘要/对应段落检索片段 | orchestrator-workers 与 evaluator-optimizer |
| CTX | https://www.anthropic.com/research/effective-context-engineering-for-ai-agents | 2025; 访问2026-12-18 | official_engineering | 上下文 anatomy 摘要片段 | 有限注意预算、高信号 token |
| OSCORE | ../../../docs/architecture/AI_NATIVE_EXECUTION_MODEL.md | baseline 73abcd801b83f186b4cf679ba471cfd378db11d7 | repo_authority | 全文 | 节点类型、上下文、预算、审核、降级；不是运行实证 |
| GATE | ../../../docs/governance/GATES_PROOF_SCORING.md | blob ba1e48e0aa17329169c578889c2518c54e9bcd99 | repo_authority | 全文 | 门禁、评分、proof 边界 |
| METHOD | ../RSH-METHOD-001_method-reuse/brief.md | baseline 73abcd801b83f186b4cf679ba471cfd378db11d7 | repo_candidate | 入口与试点代码/证据 | 分流试点，不证明实际证据有效 |

R1 来源均保留。Ralph、Reflexion 的细部、完整 LEAF 正文、书籍正文未完成审读；Symphony 未锁实现提交、未运行、许可/供应链/隐私/退出成本审计未启动，因此不采用依赖。所有 15/12/60/16/8 对象源映射见 node-map；来源、版本范围不等于实测，原术语和自定义组合见模式库。原 Git baseline 对照 R1 原文件。后续以版本化来源快照和逐条定位审查 supported/inferred 的正确性。
