# R2 预注册切片与实际结果
基线 73abcd801b83f186b4cf679ba471cfd378db11d7。真实业务/真实模型循环未执行。本轮只执行研究包允许的本地、无外部写入的合成检索和复跑已存在的分流代码。
- T1：在执行前冻结 [输入](evidence/retrieval-fixture.json)（作者自标注，8×3×3，Python 确定性匹配；不是盲测），命令 `python3 retrieval-check.py > retrieval-output.json` 从 evidence 目录运行。输出见 [raw](evidence/retrieval-output.json)。实际 exit0。指标及限制见 options-r2。
- T2：原 RSH-METHOD-001/recheck.py 和 test_recheck.py 从同一基线读取后放到临时目录，未修改原仓文件。命令 `python3 test_recheck.py`，7项输出在 [环境和重放记录](evidence/fixture-run.txt)。100项合成输入分流72/8/20及缺字段/重复/空输入测试成功；调用者提供 verified/affected 列，不验证文件证据、不推导影响闭包、不是接受裁决。
- T3/T4：待执行真实自持低风险本地任务，锁任务 ID、原验收定义/hash、真实未通过用例、实际版本、批准范围；先运行已有测试保留所有结果。按两轮预算（最多2次尝试、具体时间/token/cost 由本地任务事前预注册；无额外批准不扩张）完成一次实际最小修改；第1轮暂停，独立新 Run 验证 checkpoint、版本/权限/影响后恢复；不允许改验收阈值或原日志。若缺真实任务/授权/环境则 blocked。设置反例：测试结果未知、验收被改、版本变化、预算耗尽、无变化、回归失败；必须非成功退出。禁止外部真实写入、部署或读取 secret；工作区隔离不等于安全隔离；如仅 fixture 明示证据范围。
- T5：历史标题与240张卡已读取、8张 MC 初步对照；全量语义去重、JSON 对账、真实组织维护比较未执行。
- T6：三个独立上下文 AI 子任务给出分类、运行、反方审查，非人类专家/异构；输入 R1 与提案非最终 hash。意见收录 [评审](adversarial-review-r2.md)，修复待复审。
- 恢复点：先选择一个真实低风险现有任务（而非继续扩知识树），复制 [本地接续](next-prompt-local-r2.md)；同时可日常按8卡试用，但不能声明已验证真实效果或激活成正式资产。

证据边界：Python 本地执行是真实命令、样本是 synthetic；不符合仓库 formal local_runtime_proven/业务效果。当前 R2 仅研究候选+局部静态/合成证据，不签发整体 proof level。所有 raw 输出保留；Git blob 由远端内容地址绑定，本地 Python 版本、命令及输入哈希见日志。
