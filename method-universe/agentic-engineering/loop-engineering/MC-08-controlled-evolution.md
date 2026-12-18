# MC-08 受控演进

> 状态：2-candidate；owner: unassigned；非 active Skill；未通过正式全局评分。源自 [R2 研究快照](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/methods-r2.md)。适用低风险已授权研发任务；不代替现行验收、授权与评分规范。

## 什么时候使用

如何验证新模型或工具真的提高效果？ 模型/工具更新；15/11/MC-04/05。

## 输入

旧新指纹、固定/留出集、质量成本边界。

## 做法

同授权、同任务、同预算，收全失败尝试；比较效果与回归。

## 输出与验收

差异、成本、证据与回退；若硬性退化不得接受。

## 失败、证据、复查

证据不足保留旧版；修改模型工具触发复评；未实测。

实际调用必须记录 task_id、scope/revision、输入输出、运行日志、owner、结果及证据。输入/规则/模型/工具/授权范围/基线变化触发复查。不得把既有证明当新通过；不得以生成文档、exit=0 或口头承诺替代真实语义验收。

来源：OSCORE；范围：全文；candidate_method_synthesis。参照 [研究证据](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/experiment-plan-r2.md)、[方法复用试点](../../../research/active/RSH-METHOD-001_method-reuse/brief.md)、[回到方法目录](README.md)。
