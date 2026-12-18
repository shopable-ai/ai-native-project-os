# Agentic Engineering 知识宇宙 R1
## Loop Engineering 专项知识树与最小可用循环
日期：2026-12-18  
状态：候选知识架构；可进入小规模实践验证，未宣称行业标准或实际工程验收完成。

## 1. 目标与层级
建立具备持续执行、反馈、验收、恢复、经验沉淀和受控演进的智能体工程体系。与既有 AI-Native Software Engineering 方法体系关联，而不假定其现有仓库目录或文件结构。
- L0：知识宇宙；L1：一级知识领域；L2：二级能力领域；L3：具体知识与技术；L4：可执行方法卡。
- 知识树用于主归属；图谱用于多对多关系；模式库用于能力组合；运行架构用于协同；方法卡用于应用和验收。
- 下述命名与层级是本次综合提案，不是行业标准。工程可靠性必须通过可重复测试验证，而非靠主观评分。

## 2. L1 一级领域（15个）
| ID | 英文名称 | 主归属 |
|---|---|---|
| AE-01 | Prompt Engineering | 意图表达 |
| AE-02 | Specification Engineering | 需求、目标、约束 |
| AE-03 | Context Engineering | 上下文与相关信息构建 |
| AE-04 | Memory Engineering | 知识与状态长期保存 |
| AE-05 | Graph Engineering | 任务、知识、依赖、证据关系 |
| AE-06 | Agent Architecture | 智能体内部结构及决策 |
| AE-07 | Harness Engineering | 执行环境、工具接口、上下文管理 |
| AE-08 | Loop Engineering | 持续执行、反馈、修正与收敛 |
| AE-09 | Orchestration Engineering | 多任务、多智能体协调 |
| AE-10 | Tool & Skill Engineering | 可复用工具与能力契约 |
| AE-11 | Evaluation Engineering | 独立判断结果及测量质量 |
| AE-12 | Reliability Engineering | 故障、回归与恢复 |
| AE-13 | Governance Engineering | 权限、责任、人工审批 |
| AE-14 | Observability & Cost Engineering | 运行观测、成本和预算 |
| AE-15 | AgentOps & Evolution | 部署运营、升级和演进 |

板块：意图与目标（01,02）；信息与知识（03,04,05）；运行与控制（06,07,08）；协作与能力（09,10）；质量与可靠性（11,12）；治理与演进（13,14,15）。

## 3. AE-08 Loop Engineering：L2 12域、L3 60节点
| L2 ID | 能力领域 | L3 01 | L3 02 | L3 03 | L3 04 | L3 05 |
|---|---|---|---|---|---|---|
| LE-A | 循环基础理论 | 反馈与闭环控制 | 状态机与状态转换 | 收敛与发散 | 确定性控制与概率性推理 | 最小充分循环 |
| LE-B | 目标与完成契约 | Goal 定义 | 可度量完成条件 | 不变约束 | 目标分解 | 停止与退出契约 |
| LE-C | 循环触发与调度 | 时间触发 | 事件触发 | 队列触发 | 优先级调度 | 依赖就绪触发 |
| LE-D | 规划与动态决策 | Plan-Execute | 动态重新规划 | 任务优先级决策 | 多方案决策 | 阻塞识别与任务切换 |
| LE-E | 循环执行机制 | ReAct | Tool Calling Loop | Skill 执行契约 | 增量任务执行 | 事务化与幂等执行 |
| LE-F | 反馈与迭代修正 | Self-Refine | Reflexion | Evaluator-Optimizer | 错误原因归类 | 基于反馈的策略切换 |
| LE-G | 验证与终止机制 | Maker-Checker 分离 | 独立证据采集 | 自动验收门禁 | 回归验证 | 收敛判定与终止 |
| LE-H | 状态持久化与成果继承 | 任务状态持久化 | Checkpoint | 跨会话恢复 | 经验与失败记录 | 证据与决策溯源 |
| LE-I | 失败处理与可靠性 | 有限重试 | 环境故障恢复 | 回滚与补偿 | 已验收成果保护 | 异常隔离与降级 |
| LE-J | 多智能体与多循环协作 | Worker-Evaluator 协作 | 并行循环 | 嵌套循环 | Worktree 与写入隔离 | 多任务同步与合并 |
| LE-K | 循环治理与资源管理 | 权限与操作边界 | Token 与费用预算 | Trace 追踪 | 运行指标与告警 | 人工升级与审批 |
| LE-L | 循环学习与持续演进 | 错题库及案例库 | 方法卡提炼 | Skill 能力增强 | 新模型与工具的对照评测 | 循环架构版本演进 |

L3 唯一键 = L2 ID + 两位序号，例如 LE-G.04。专项域中的验证、记忆等是针对循环的应用切面；其通用知识归属对应的 AE 一级领域，使用关联链接而不是复制一套知识。

## 4. 运行架构
以 LEAF 控制、执行、保障三个平面为依据，工程化扩展共享持久化层。
- 控制平面：目标契约、触发、调度、状态、预算、停止条件。
- 执行平面：上下文构建、规划、执行、工具、技能、协作。
- 保障平面：独立验证、证据、回归、恢复、审批、经验沉淀。
- 共享层：目标、任务、知识、证据、决策、历史版本。
- 独立验证不是另一个模型口头打分，而是依据受保护的验收标准和真实测试产物；独立性应由权限和证据控制保障。

## 5. 横向循环模式库（16个候选）
| ID | 模式 | 主要相关节点 |
|---|---|---|
| LP-01 | ReAct | LE-E.01, LE-F.05 |
| LP-02 | Plan-Execute-Verify | LE-D.01, LE-E.04, LE-G.03 |
| LP-03 | Ralph | LE-E.04, LE-H.03, LE-I.01 |
| LP-04 | Self-Refine | LE-F.01, LE-B.02 |
| LP-05 | Reflexion | LE-F.02, LE-H.04 |
| LP-06 | Evaluator-Optimizer | LE-F.03, LE-G.01 |
| LP-07 | Test-Driven | LE-G.03, LE-E.04 |
| LP-08 | Maker-Checker | LE-G.01, LE-G.02, LE-J.01 |
| LP-09 | Regression Protection | LE-G.04, LE-I.04 |
| LP-10 | Explore-Narrow | LE-D.02, LE-D.04 |
| LP-11 | Evidence-Driven Research | LE-G.02, LE-H.05 |
| LP-12 | Orchestrator-Workers | LE-J.01, LE-D.03 |
| LP-13 | Parallel Task | LE-J.02, LE-J.04, LE-J.05 |
| LP-14 | Human-in-the-Loop | LE-K.05, LE-K.01 |
| LP-15 | Continuous Maintenance | LE-C.01, LE-G.04, LE-I.01 |
| LP-16 | Controlled Evolution | LE-L.03, LE-L.04, LE-L.05 |

LP-09/11/13/15/16 等名称属于本次实务归纳，模式可以组合，不是互斥分类。Ralph 原型需要加上预算、验收与异常退出才适用于受控项目。

## 6. L4 首批执行方法卡（8张）
| ID | 方法 | 输入 | 做法 | 输出与验收 | 失败处理 |
|---|---|---|---|---|---|
| MC-01 | 完成契约 | 需求、范围、约束 | 固化可测条件、不可变约束与权限 | 有稳定任务ID、验收项、明确退出条件 | 缺关键条件则待澄清，不声明完成 |
| MC-02 | 状态恢复 | 仓库基线、任务、证据 | 恢复快照并核对提交与证据有效性 | 新会话能区分通过、未通过、阻塞、待复验 | 证据过期则重新归为待复验 |
| MC-03 | 增量执行 | 就绪任务、目标、基线 | 选定单一目标、最小变更、保存差异 | 可运行产物、测试结果、明确变更范围 | 未通过不覆盖历史稳定产物 |
| MC-04 | 独立验收 | 冻结的契约、产物、环境 | 优先使用确定性测试，记录证据，必要时人工判断 | 按验收项逐条判定，证据可复查 | 执行者不得自行放宽验收口径 |
| MC-05 | 回归保护 | 已通过项、改动范围、依赖 | 识别关联范围、运行回归与必要的全量检查 | 通过项无新增失败，证据更新 | 阻止合并、定位或回滚 |
| MC-06 | 预算与终止 | 轮次、时间、费用上限 | 每轮检查预算、进展、权限及阻塞 | 仅在完成契约满足时成功退出，否则明确状态 | 达上限、无进展或越界时暂停或升级 |
| MC-07 | 经验沉淀 | 失败轨迹、修复、复测证据 | 抽取条件、原因、有效办法和反例 | 可复测的案例或规则，并与来源任务相连 | 未证实经验标候选，不写成硬规则 |
| MC-08 | 受控能力演进 | 旧版本基线、新模型/工具 | 同一任务集、同一验收标准、比较成本与通过率 | 提升有实证、不破坏已有能力 | 不优于基线就保留原版或选择性采用 |

## 7. MVP：最小充分研发循环
先用一个真实低风险、可测试的现有仓库任务试运行；不等待60节点全部实施。
1. 固化目标、验收条件、禁止范围、预算。
2. 读取任务状态与最近通过的证据，识别过期证据。
3. 选择一个就绪且未验收的任务；保留已通过基线。
4. 在隔离分支开展最小变更，记录结果。
5. 依据独立验收与回归证据决定接受、重试、暂停或回滚。
6. 保存状态、提交与证据链接；执行下一项或停止。
7. 全部必需验收满足才标记完成；可交付子集单独标记部分交付，未完成项保留。

状态建议：PENDING, READY, RUNNING, VERIFYING, ACCEPTED, FAILED, BLOCKED, REGRESSION, NEEDS_REVALIDATION。ACCEPTED 必须绑定可检查的测试证据及版本，不是永久免复验。

首轮无需引入图数据库、多 Agent 平台或大型调度框架；Markdown/JSON、Git、已有测试工具和手工或简单驱动循环足够验证核心机制。新能力必须有失败信号与收益依据。

## 8. 与七树及方法宇宙的映射
| 七树 | 对应重点 |
|---|---|
| 目标树 | AE-02, LE-B |
| 事实树 | AE-03, AE-04, AE-05, LE-H |
| 问题树 | LE-D, LE-F |
| 方案树 | LE-D, LP 模式库 |
| 决策树 | LE-B, LE-D, LE-K |
| 执行树 | LE-C, LE-E, LE-J |
| 验收树 | AE-11, LE-G, LE-I |

一棵树可继续扩展为实体与关系图；并非所有知识都必须以知识图谱数据库存储。今后方法卡可增加 source, inputs, steps, outputs, acceptance, failure, preconditions, cost, evidence, status, owner, revision, related_nodes。

## 9. 来源与证据范围
- Partha Pratim Ray, LEAF（2026-10-07，综述）。https://doi.org/10.1111/exsy.70442 — 三平面与模式分类。
- Enrico Papalini, Loop Engineering for AI Agents。https://www.oreilly.com/library/view/loop-engineering-for/9781808766411/ — 完成契约、独立证据、最小充分循环、重试和预算；依据公开目录及简介，不声称通读正文。
- Anthropic, Effective harnesses for long-running agents。https://www.anthropic.com/research/effective-harnesses-for-long-running-agents — 跨会话初始化、增量进展、交接、测试。
- OpenAI, Harness engineering。https://openai.com/index/harness-engineering/ — 反馈闭环、仓库知识、工程约束。
- Addy Osmani, Practical Loop Engineering。https://www.oreilly.com/radar/practical-loop-engineering/ — 有界目标与停止条件。
- Anthropic, Demystifying evals for AI agents。https://www.anthropic.com/research/demystifying-evals-for-ai-agents — 真实结果、评估与测试。
- ReAct: https://arxiv.org/pdf/2210.03629
- Self-Refine: https://arxiv.org/pdf/2303.17651
- Reflexion: https://arxiv.org/pdf/2303.11366
- Graph Engineering: https://www.oreilly.com/library/view/graph-engineering/9781808812477/ — 公开目录与简介，非全书复读。
- Ralph: https://ghuntley.com/ralph/
- OpenAI Symphony: https://github.com/openai/symphony

## 10. 可验证后续验收
- 树层级：15 L1、12 L2、60 L3、16模式、8 L4 方法卡；节点主归属与交叉关联可读。
- 应用验证：选择一个已知包含通过和失败验收项的真实任务；执行两轮并模拟中断；验证通过项保护、恢复、预算终止、证据完整性。
- 知识验证：基于实际失败新增一张方法卡；关联原任务和证据；在同类型任务上复测有效性。
- 当前边界：尚未审阅用户现有方法宇宙文件、未做全库去重、未修改任何 Git 仓库、未执行真实业务测试；需以 R1 候选基线对待，不以主观高分代替工程实测。
