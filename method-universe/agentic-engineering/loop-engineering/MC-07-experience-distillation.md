# MC-07 经验沉淀

> 状态：2-candidate；owner: unassigned；非 active Skill；未通过正式全局评分。源自 [R2 研究快照](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/methods-r2.md)。适用低风险已授权研发任务；不代替现行验收、授权与评分规范。

## 什么时候使用

修复结果如何成为可复用经验？ 失败修复后；15/MC-04。

## 输入

失败轨迹、根因候选、修复/反例/复测。

## 做法

查现有卡按问题机制和验收去重；明确适用/不适用与证据。

## 输出与验收

候选方法或回归样本、原任务链接、待复验条件；未证实不变正式规则。

## 失败、证据、复查

根因不明→unknown；避免重复/敏感数据；有复测才申请升格。

实际调用必须记录 task_id、scope/revision、输入输出、运行日志、owner、结果及证据。输入/规则/模型/工具/授权范围/基线变化触发复查。不得把既有证明当新通过；不得以生成文档、exit=0 或口头承诺替代真实语义验收。

来源：METHOD；范围：入口与试点代码/证据；candidate_method_synthesis。参照 [研究证据](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/experiment-plan-r2.md)、[方法复用试点](../../../research/active/RSH-METHOD-001_method-reuse/brief.md)、[回到方法目录](README.md)。
