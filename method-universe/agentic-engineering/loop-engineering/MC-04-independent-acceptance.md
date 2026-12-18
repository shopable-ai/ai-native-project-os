# MC-04 独立验收

> 状态：2-candidate；owner: unassigned；非 active Skill；未通过正式全局评分。源自 [R2 研究快照](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/methods-r2.md)。适用低风险已授权研发任务；不代替现行验收、授权与评分规范。

## 什么时候使用

怎样防止生成者自说完成？ 生成后；11/MC-01。

## 输入

冻结用例、输出、环境、独立可读日志。

## 做法

确定性 verifier 优先；分开生成与审核上下文，逐条对照实际结果。

## 输出与验收

验收矩阵（每项预期/实际/证据）、失败与缺失；不可自改阈值。

## 失败、证据、复查

错配/缺失/跳过→不通过；记录全部 attempts、verifier 身份和指纹；真实独立审核未运行。

实际调用必须记录 task_id、scope/revision、输入输出、运行日志、owner、结果及证据。输入/规则/模型/工具/授权范围/基线变化触发复查。不得把既有证明当新通过；不得以生成文档、exit=0 或口头承诺替代真实语义验收。

来源：GATE；范围：全文；candidate_method_synthesis。参照 [研究证据](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/experiment-plan-r2.md)、[方法复用试点](../../../research/active/RSH-METHOD-001_method-reuse/brief.md)、[回到方法目录](README.md)。
