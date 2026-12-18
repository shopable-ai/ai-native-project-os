# Agentic Engineering 知识宇宙 R1 → R2 候选研究
2026-12-18 · 非阻断 · 研究候选 · evaluation_status: not_evaluated

## 问题与范围
如何将 Agentic Engineering 的知识、模式与方法形成可检索、结构化、可持续增量验证的体系，避免重复分类、跨会话遗忘、假完成和过度设计？本包保留用户批准写入的 R1 候选，不批准架构、依赖、生产运行或方法资产升格；不把临时历史库作为正式承载库。正式知识承载位置仍待裁决，遵循 [方法复用试点的选址边界](../RSH-METHOD-001_method-reuse/options.md)。

## 入口
- [R1 完整基线](knowledge-universe-r1.zh-CN.md)
- [R2 启动提示词](next-prompt-r2.md)
- [来源候选](sources.yaml) · [方案比较](options.md) · [实验计划](experiment-plan.md) · [初步反方](adversarial-review.md) · [候选 Verdict](verdict.md)

## 门禁
遵循 [研究工作流](../../../docs/research/RESEARCH_WORKFLOW.md) 与 [评分规范](../../../docs/governance/GATES_PROOF_SCORING.md)。blocks_decision: DECIDE-AGENTIC-KNOWLEDGE-ORGANIZATION（候选登记，不代表已批准决策）；blocking_active: false；owner: unassigned；无阻断批准人或激活申请；不阻碍既有 RSH-METHOD-001 试用。只在明确决策依赖、授权及解除条件成立后另行申请阻断。

成功条件：主归属和交叉关系一致；与历史方法有可追溯映射；来源逐项审计；同一任务集比较方案；最小闭环可复验；独立反方结果与评分快照符合既有门禁。R1 静态文本不证明真实循环可运行。R2 目标设计分95+，不得将目标分当当前分。

## R2 增量入口（2026-12-18）
- [R2 知识体系与七树](knowledge-universe-r2.zh-CN.md) · [节点迁移](node-map-r2.json) · [来源](source-audit-r2.md) · [历史对账](historical-mapping-r2.md)
- [方法与模式](methods-r2.md) · [对照](options-r2.md) · [实验及证据](experiment-plan-r2.md) · [评审](adversarial-review-r2.md) · [R2 Verdict](verdict-r2.md)
- [本地 Codex 真实实践接续](next-prompt-local-r2.md)。本轮仍为候选、非阻断、not_evaluated；R1 原始文件保留。

## 长期阅读 / 方法存放裁决（2026-12-18）
用户批准分离 Research、知识宇宙与方法宇宙，见 [ADR-0006](../../../decisions/ADR-0006-separate-knowledge-method-research.md)。原 R1/R2 内容和证据保留历史快照 `3e15b146a9e9316c9457eabe67f5e4c31f1edf45`；后续候选编辑从 [知识导航](../../../knowledge-universe/README.md) 、[工程方法](../../../method-universe/agentic-engineering/loop-engineering/README.md) 进入。研究门禁、真实试验和 not_evaluated 状态不变。
