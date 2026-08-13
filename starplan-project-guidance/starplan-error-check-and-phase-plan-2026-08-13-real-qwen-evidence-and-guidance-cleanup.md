# StarPlan Loop 错误检查与阶段计划 — 真实 Qwen 证据固化与文档清理（2026-08-13）

日期：2026-08-13
基线：main（174c0fd，与 origin/main 一致）
范围：① 13 份过期阶段报告移入 archive/；② 项目计划/README/kickoff prompt/diff log 文档漂移修复；③ 真实 Qwen 在线调用证据固化（evidence/online_qwen_evidence/）；④ 新增评委视角完善报告。本批无核心代码变更。
提交状态：按用户要求不 commit；git mv 的重命名已暂存，待用户确认后提交。

## 一、Error Check

### 1.1 静态 + 运行时扫描（本批实际执行）

| 检查 | 结果 |
|---|---|
| 离线全量回归（.venv，--ignore=test_qwen_integration.py） | **242 passed, 0 failed**（约 6.5 分钟，本轮审查时复跑） |
| 真实 Qwen 连通性 canary（经代理 127.0.0.1:7897） | 原生端点 qwen3.7-max 与兼容端点 qwen3.7-plus/qwen3.8-max/qwen3.7-max/qwen-plus 全部 ok=True（5/5） |
| 在线案例 1（live_case1_20260813，结构化入口） | validation=passed，**delivery=qwen_expression_plan**，model_called=true（1 次 type=model_call） |
| 在线案例 2（live_case2_20260813，不可观测分支） | validation=passed，delivery=template（不可观测分支按设计不调用模型） |
| 在线 Chat 演示（live_chat_20260813，自然语言） | 4 次工具调用（target_resolve/resolve_location/observability_plan/outreach_pack）、4 次模型调用；Qwen 原文 3 个不可溯源数值被幻觉核查阻断，最终输出为 Claim 渲染（hallucination_blocked=true） |
| 密钥泄漏扫描 | 新增运行目录与 evidence/online_qwen_evidence/ 全文 sk- 扫描 **0 命中** |
| 路径脱敏 | 在线证据包 JSON/Markdown 中本机绝对路径已替换为 StarPlan/runs/<run_id> |
| git diff --check | PASS（0 错误） |
| 归档引用完整性 | 全仓扫描（排除 archive 与自引用）：被归档文件名的外部引用 0 残留（kickoff prompt 中的 3 处已修正） |

### 1.2 发现的问题

| 编号 | 严重度 | 问题 | 状态 |
|---|---|---|---|
| I-1 | INFO | StarPlan/.ci_tmp/pytest-cache-codex-20260803 为无权限残留目录（本地 codex pytest 缓存），git 无法枚举 | 确认无害（未入库）；打包前删除或排除，已写入评委报告 §3.8 |
| I-2 | INFO | StarPlan/.env 含真实 Key（未入库、gitignore 覆盖） | 确认无害；打包必须用 git archive/逐项清单并做密钥扫描 |
| I-3 | INFO | 在线 Chat 演示每次运行的模型原文不同，hallucination_blocked 状态以当次运行为准 | 已在 online_qwen_evidence/README.md 明确标注 |

未发现 CRITICAL / WARNING 级问题。

## 二、Completion Status（对照项目计划）

| 阶段 | 本批前 | 本批后 | 剩余 |
|---|---|---|---|
| P2 智能体交付 | 代码/文档完成，缺加载录屏 | 不变（本批未涉录屏） | QoderWork 实际加载 + 三任务 + 6–8 分钟录屏 |
| P3 固定三案例与真实证据 | 证据包/哈希/第二环境/人工签名完成，缺外部复核；**真实 Qwen 调用证据未在包内** | **真实 Qwen 证据已固化（两层证据：离线基线 + online_qwen_evidence/）** | 外部科学复核、实地观测（或如实取消记录） |
| P4 提交材料 | 未开始 | 未开始 | 20 页 PDF、6–8 分钟视频 |
| 报名/截止 | 报名未记录、截止日期已核验 | **报名已确认并写入项目计划 §14；官方截止 2026-09-05 再确认** | 报名截图本地归档（建议） |

## 三、Phase Plan（8/14 起）

| 时间 | 工作 | 验收标准 | 阻塞/风险 |
|---|---|---|---|
| 8/14–8/17 | QoderWork 真实加载录屏（问题 4）+ 裸 Qwen vs Qwen+StarPlan 对照实验 | 录屏覆盖三任务与 Task Monitor；对照数值偏差成表 | 录屏机器环境、模型限流 |
| 8/14–8/22 | 预约并完成外部科学复核；安排一次实地观测（天气备选两晚，失败也如实记录） | external_science_review_<日期>.md 落笔；一页真实用户证据或取消记录 | 复核人时间、天气 |
| 8/14–8/18 | 定 PDF 大纲与证据映射表、视频脚本 | 每页证据索引、8 步主线脚本成文 | 素材（录屏）依赖 P2 收尾 |
| 8/18–8/27 | 20 页 PDF 初稿→定稿；视频剪辑 | 页数≤20；视频 6–8 分钟覆盖三案例主线 | 剪辑耗时 |
| 8/28–8/31 | 冻结：全量回归、隐私/密钥扫描、git archive 打包、命名（学校-姓名-作品名-联系电话）、网盘上传预演 | 提交包可打开、可安装、可运行 | 提交系统变化 |
| 9/1–9/5 | 只修提交包问题 | 09-05 前上传完成 | — |

## 四、Immediate Next Actions

1. 确认本轮变更（归档移动 + 文档修正 + 在线证据包）后按用户指示统一 commit（走代理 git 配置）。
2. 安排 QoderWork 录屏与裸 Qwen 对照实验（负责人拍板项）。
3. 预约外部科学复核人；确定实地观测日期。
4. 依据评委报告 §5 倒排启动 P4 大纲与视频脚本。

## 五、本批产物清单

- evidence/online_qwen_evidence/（README + online_evidence_manifest.json + case_01_live_expression_plan/ 18 文件 + chat_demo_live/ 7 文件）
- starplan-project-guidance/starplan-judge-perspective-improvement-report-2026-08-13.md（评委视角完善报告，已随本批更新）
- 文档修改：starplan-loop-project-plan.md、README.md、StarPlan/README.md、evidence/README.md、qwen-project-kickoff-prompt.md、starplan-transfer-log-diff.md
- 归档：starplan-project-guidance/archive/ 下新增 13 份历史阶段报告（git mv，历史保留）
