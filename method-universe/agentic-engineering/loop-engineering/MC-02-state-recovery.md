# MC-02 状态恢复

> 状态：2-candidate；owner: unassigned；非 active Skill；未通过正式全局评分。源自 [R2 研究快照](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/methods-r2.md)。适用低风险已授权研发任务；不代替现行验收、授权与评分规范。

## 什么时候使用

上次做过什么、如何接着做？ 跨会话；AE-04/12、MC-01。

## 输入

HEAD、checkpoints、旧 Run、Evidence、权限。

## 做法

查实际版本、证据新鲜度与受影响项；恢复新 Run，保留旧 Run。

## 输出与验收

通过/待复验/失败/阻断分组、下一步、恢复指纹；未知副作用先对账。

## 失败、证据、复查

版本或授权失效→待复验/暂停；保存前后 hash 与读回；未实证。

实际调用必须记录 task_id、scope/revision、输入输出、运行日志、owner、结果及证据。输入/规则/模型/工具/授权范围/基线变化触发复查。不得把既有证明当新通过；不得以生成文档、exit=0 或口头承诺替代真实语义验收。

来源：AH；范围：公开报告开头/摘要片段；candidate_method_synthesis。参照 [研究证据](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/experiment-plan-r2.md)、[方法复用试点](../../../research/active/RSH-METHOD-001_method-reuse/brief.md)、[回到方法目录](README.md)。
