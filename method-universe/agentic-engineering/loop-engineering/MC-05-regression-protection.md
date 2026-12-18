# MC-05 回归保护

> 状态：2-candidate；owner: unassigned；非 active Skill；未通过正式全局评分。源自 [R2 研究快照](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/methods-r2.md)。适用低风险已授权研发任务；不代替现行验收、授权与评分规范。

## 什么时候使用

怎样保护已通过的 80%？ 存量修复；12/11/METHOD-001。

## 输入

既有验收 IDs/证据、新旧版本、影响范围。

## 做法

读取试点入口并分流；仅 verified 且 unaffected 且有证才能继承；影响未知定向/扩大复验。

## 输出与验收

继承/复验/修复及证据对账；不报旧通过为新通过；无新增失败才建议接受。

## 失败、证据、复查

回归失败禁止接受，定位/回退；试点已实际重放 72/8/20 fixture，未核实真实证据。

实际调用必须记录 task_id、scope/revision、输入输出、运行日志、owner、结果及证据。输入/规则/模型/工具/授权范围/基线变化触发复查。不得把既有证明当新通过；不得以生成文档、exit=0 或口头承诺替代真实语义验收。

来源：METHOD；范围：入口与试点代码/证据；candidate_method_synthesis。参照 [研究证据](https://github.com/shopable-ai/ai-native-project-os/blob/3e15b146a9e9316c9457eabe67f5e4c31f1edf45/research/active/RSH-AGENTIC-001_agentic-engineering-knowledge/experiment-plan-r2.md)、[方法复用试点](../../../research/active/RSH-METHOD-001_method-reuse/brief.md)、[回到方法目录](README.md)。
