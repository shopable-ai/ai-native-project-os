# MC-06 预算与终止

> 状态：2-candidate；owner: unassigned；非 active Skill；未通过正式全局评分。源自 [R2 研究快照](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/methods-r2.md)。适用低风险已授权研发任务；不代替现行验收、授权与评分规范。

## 什么时候使用

如何避免无限循环？ 每轮；08/14/13。

## 输入

总尝试/时间/cost/token 上限、retryable、进展判据。

## 做法

执行前查剩余，每轮累计；预注册重复无进展阈值；子循环共享父预算。

## 输出与验收

success 仅必需判据+合法裁决；otherwise 暂停/阻断/失败及 checkpoint。

## 失败、证据、复查

超限前停止；未知副作用只读对账；保留消耗和最后 Run；真实预算/暂停未验。

实际调用必须记录 task_id、scope/revision、输入输出、运行日志、owner、结果及证据。输入/规则/模型/工具/授权范围/基线变化触发复查。不得把既有证明当新通过；不得以生成文档、exit=0 或口头承诺替代真实语义验收。

来源：OS；范围：公开文章摘要片段；candidate_method_synthesis。参照 [研究证据](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/experiment-plan-r2.md)、[方法复用试点](../../../research/active/RSH-METHOD-001_method-reuse/brief.md)、[回到方法目录](README.md)。
