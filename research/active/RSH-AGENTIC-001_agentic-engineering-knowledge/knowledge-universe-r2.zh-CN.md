# Agentic Engineering 知识宇宙 R2 · 候选增量
任务 RSH-AGENTIC-001-R2 · 2026-12-18 · 基线 main 73abcd801b83f186b4cf679ba471cfd378db11d7 · 非正式资产 · not_evaluated

## 一、原始目标和七树
- [ ] G0 原目标：可检索、扩展、复用、执行、审计的 Agentic Engineering 知识体系；先使用可独立验证的部分，不等待宇宙完整。
  - [x] F1 基线已读：R1、AGENTS、README、project-os、评分、研究、方法试点、交接及架构契约；原文件不覆盖。
  - [x] F2 恢复历史候选：Library 的 12 域/240 张卡 R1（版本0）及七树、R3.4；非正式依赖，见 [历史对账](historical-mapping-r2.md)。
  - [~] P1 分类重叠：把领域与横向循环切面混淆；模式被误作原子知识；旧 ID 不可失联。
  - [~] P2 知识到实践：有方法不等于知道何时用、有证据不等于真实有效；目标/状态/权限/回归必须明确。
  - [~] P3 评分缺口：真实运行、异构、隔离、完整评分与独立审查最终版本尚未具备。
  - [x] S1 对照 A 单树消融、B 主归属树+关系索引、C 问题入口；参见 [对照](options-r2.md)。
  - [~] D1 候选建议 B 表达结构、C 调用视图，不是批准的选址、依赖或 ADR。
  - [x] E1 逐节点迁移、来源范围及方法卡候选已编写。
  - [x] E2 小型检索 fixture 与既有分流脚本重放；[实验](experiment-plan-r2.md)。
  - [ ] E3 真实低风险任务、断点恢复和双端验证接续本地 Codex。
  - [ ] V1 正式评分输入及独立最终 hash 审查未完成；不签全局 Claim。[Verdict](verdict-r2.md)。

## 二、分类、视图与粒度
知识以 KU-L0 宇宙→KU-L1 领域→KU-L2 能力→KU-L3 知识/技术为归属导航；KU-L4 是 R1 的执行卡视图，不是知识 is-a 的叶类。模式、实现、方法、案例证据各是独立实体；关系提供导航。知识层级与 repo L1/L2/L3 所有权、框架 edition、S0–S7 阶段及 proof_level 正交。业务事实和真实运行证据归 L2/可选 L3；本研究留 research/，不能设为运行依赖。七树是任务推理/交接视图，不是第二套知识或状态权威。

| ID（沿用） | 领域/主问题 | 候选二级能力 | 不拥有 |
|---|---|---|---|
| AE-01 | Prompt 工程：如何表达指令 | 指令结构、样例、参数化装配 | 需求批准、上下文检索 |
| AE-02 | Specification 工程：什么可被验收 | 意图、行为契约、约束、不变量、验收分母 | 验证执行 |
| AE-03 | Context 工程：当前决策看什么 | 检索、选择/压缩、信任与新鲜度、上下文版本 | 持久记忆生命周期 |
| AE-04 | Memory 工程：跨步、跨会话如何继承 | 状态/知识存储、检索与复查、checkpoint 数据 | 决定是否重试、执行壳 I/O |
| AE-05 | Graph 工程：怎样表达并查询关系 | DAG、知识/证据关系、身份链接、影响索引 | 调度及正式权威本身 |
| AE-06 | Agent Architecture：怎样选动作 | 推理/规划、决策策略、自治层次、模型路由 | 授权、工具实际执行 |
| AE-07 | Harness 工程：怎样安全运行 | 环境搭建、沙箱/适配器、上下文装配、checkpoint I/O、验证接口 | 目标、策略批准、质量裁决 |
| AE-08 | Loop 工程：怎样有界持续推进 | 控制状态、反馈、进展/停机、重规划；LE-A~L 是应用切面 | 通用测试、工具契约、存储协议 |
| AE-09 | Orchestration：如何协同多个任务 | 任务依赖、调度、并行合并、资源协调 | 单 Agent 内部决策 |
| AE-10 | Tool & Skill 工程：能力如何可调用 | I/O、身份与版本、发现/适配、失败语义 | 权限授予 |
| AE-11 | Evaluation：如何知道结果正确 | oracle、数据集、独立审查、回归测试、证据验证 | 修复实现、业务完成授权 |
| AE-12 | Reliability：如何处理故障 | retryability、幂等、补偿、恢复、退化防护 | 评价指标定义 |
| AE-13 | Governance：什么允许做 | 人机职责、权限、风险、隔离策略、隐私 | 执行壳的隔离实现 |
| AE-14 | Observability & Cost：发生了什么/消耗多少 | trace、指标、告警、成本/预算计量 | 目标或预算批准、终止裁决 |
| AE-15 | AgentOps & Evolution：如何持续维护 | 版本、部署、回退、反馈、能力演进、知识生命周期 | 单次验收或权限策略 |

15 个领域沿用 ID，名称是候选组织术语；未声称统一标准。边界测试：Agent 决定用何工具→AE-06；实际加载和隔离→07；技能输入输出→10；循环是否进入下一轮→08；多个任务如何合并→09。评价-回归测试主 AE-11，保护/修复政策 AE-12。Graph 的运行 DAG 与知识关系图不能共用同一依赖语义。

## 三、唯一正文与关系定义（候选）
```mermaid
flowchart TD
  U[知识宇宙] --> D[唯一主领域]
  D --> C[能力/知识实体]
  L[Loop 切面 LE] -->|references| C
  P[模式 LP] -->|requires| C
  M[方法 MC] -->|realizes| P
  M -->|evidenced_by| E[试验/证据]
  Q[问题/任务入口] -->|selects| M
```
最小记录：id（不可复用）, kind(domain/capability/concept/technique/pattern/implementation/method/evidence), canonical_owner, label+aliases, definition_or_ref（唯一正文）, version, provenance, status(candidate 等遵循权威资产状态), review_condition。关联字段 from/to/type/version/reason/evidence_state；parent_of 仅领域层级、有且仅有一个主父、无环；references 指向规范实体、不继承权威；requires 仅表示知识前提，运行依赖另由 Task/Workflow；realizes 方法→模式；evidenced_by 对象→证据（只证明特定版本和范围）；supersedes 新→旧，不删除旧入口；alias_of 单向直达规范 ID、不得循环。图关系不是批准、权限或有效性的传播渠道。不先引入图 DB；JSON/Markdown 即可。
旧 LE-A~L 作为稳定循环切面，不强行让其60个节点有同类原子语义；节点表 [node-map](node-map-r2.json) 提供主领域、类型、来源、处置。ReAct/Reflexion/Self-Refine/Evaluator-Optimizer/Maker-Checker 的 LE 入口直接指向 LP 规范模式；事务化/幂等、指标/告警等复合节点保留聚合入口，真实消费者需要时拆分，不造无用新 ID。R1 旧 ID 不重用、不删，迁移回滚可直接读取 R1。来源 [审计](source-audit-r2.md)。

## 四、运行循环与控制
运行粒度独立于 KU 层级：
| 粒度 | 对象/反馈 | 边界与退出 |
|---|---|---|
| tool-call | 输入/返回与失败 | 一次调用的时限、权限、回执；结果未知先对账 |
| task-attempt | 一个任务/冻结验收和 diff | 尝试预算，失败保留，新 Run；通过或暂停/阻断 |
| workflow/project | 任务依赖、实际业务结果 | 父预算共享、依赖与合并门禁、整体证据 |
| evolution | 方法或模型版本/对照结果 | 同一评测集与留出反例、归档/回滚 |

控制平面管理已批准目标、触发、预算、停止；执行平面装配上下文、规划和工具调用；保障平面独立验证、权限、回归/恢复、证据；共享持久层是本次综合扩充而非 LEAF 原文的第四平面。R1 大写 PENDING/READY/RUNNING 等仅历史 UI 标签：READY=queued+就绪 predicate，VERIFYING=in_progress 的验证 step，ACCEPTED=验收裁决而非工作状态，REGRESSION/NEEDS_REVALIDATION 走证据 stale/invalidated 与撤声明/重开。禁止另建状态机权威；遵循现有 Run/Evidence/状态迁移契约。

最小循环（候选）：
1. 锁定任务、授权、验收、范围、版本、总/每轮预算；恢复先核对旧证据新鲜度、依赖影响、未决副作用。
2. 保护有证且未受影响的通过项；缩小工作包，只修改已授权目标；只读原基线、受限临时环境，不能以 Git 分支代替隔离。
3. 验证者读取受保护验收定义和独立原始结果。失败记录不可改写，只有 retryable 可以再试；耗时/成本/尝试都累计。
4. 每轮检测是否新增可复验进展。成功仅必需项 fresh Evidence + 合法 accepted Verdict；总预算、重复无进展、缺条件，则暂停/阻断，保存 checkpoint；外部回执未知先对账而非盲重放。有限预算保证退出，不保证目标可达。
5. 复验受影响通过项及回归；不得用测试 Exit 0 替代语义结果。只对已接受切片报告部分交付。
6. 新 Run 恢复绑定旧 checkpoint、输入/hash/授权有效性；父预算不重置。多任务并行须有无冲突依赖、锁/合并门禁；先单任务证实再扩张。

## 五、增量对账与范围
| 对象 | R1 | R2 处置 |
|---|---|---|
| 一级领域 | 15 | 保留15，细化边界和二级候选 |
| Loop 切面 | 12/60 | 保留所有旧入口，增加单主归属和类型及来源范围；不机械扩节点 |
| 模式 | 16 | 保留 LP-01~16，添加适用条件、反例和退出契约；与 LE 交叉引用 |
| 方法 | 8 | 全部保留并补 v2 操作/验收；复用 METHOD-001 及历史方法候选 |
| 研究与实践 | 文字 M0 | 小 fixture 结果仅说明匹配机制；真实任务待接续 |
| 评分 | 未评定 | 仍 not_evaluated，未覆盖门禁如实保存 |

新增缺口而非新 L1：安全/隐私（13 策略、07 隔离、12 恢复）、数据质量与知识生命周期（03/04/05/15）、人机交互与认知负担（01/13/15）、组织协作和学习（09/15）、评测偏差和能力漂移（11/15）。触发新领域须证明不可用现有主归属、存在独立消费者和稳定产出；本轮不作穷尽性承诺。
