# StarPlan P4 提交材料大纲：20 页报告 + 演示视频脚本骨架（2026-08-13 初稿）

用途：P4 材料制作基线。主笔按此大纲填充内容；每页标注证据来源与图表清单，
证据全部指向 evidence/ 与 evidence/online_qwen_evidence/ 的现有产物，不新造数据。

## 0. 定位与写作原则

- **主叙事**：可信闭环实训系统——传统流程分散难查 → StarPlan 把“计划→执行→复盘→改进”做成 Qwen 可调用的可信闭环。防幻觉架构是支撑闭环可信的关键技术，不是单独卖点。
- **真实 Qwen 证据的权重**：不是与架构并列的创新点，而是架构章节的“实证小节”（第 9 页）+ 证据章引用。定位：赛题要求“实际使用 Qwen”，此证据同时证明防幻觉在真实模型下生效（ExpressionPlan 交付、Chat 编排、3 个不可溯源数值被拦截）。
- **诚实标注**：三案例为桌面演练输入（已签名确认）；实地观测位置预留半页（第 15 页），如 8/16–8/22 未能成行则删除并保留诚实声明。
- **每页可自证**：评委不一定会运行代码，每页标注“证据文件：<路径>”。
- **语言**：全中文，英文术语保留（Claim Registry、ExpressionPlan、airmass、cause_id 等），首现给中文括注。

## 1. 20 页大纲（页数预算：2 + 6 + 5 + 4 + 3）

### 第 1 页｜封面
- 作品名：星程 StarPlan Loop——面向学校与青少年科普活动的可信 AI Ready 天文实训闭环 Skills 包
- 赛道：挑战杯“揭榜挂帅”阿里云榜题·赛道三方向三“星语·面向 AI 的天文实训”
- 一句话：让一次校园观测活动能被计划、执行、检查、复现并持续改进。
- 落款（学校/团队/日期）留占位，提交前按官方命名规范填写。

### 第 2 页｜目录 + 一页速览
- 左侧：目录；右侧：三栏速览表（问题｜方案｜证据）。
- 速览行示例：数值不可信 → Claim 准入 + 程序渲染 → 242 回归 + 12/12 交叉校验；活动不可复现 → 完整运行目录 + 哈希 → 第二环境 0/0/0；复盘无据 → Evidence Claim 归因 → cause_id + before/after。

### 第 3 页｜问题与价值（预算第 1/2 页）
- 传统流程：星表/星历/计划软件/文档工具间切换；新手易漏时区、名称歧义、低高度、月光、设备；只剩截图无法追溯依据、无法总结失败原因。
- 服务对象：中小学教师、科技辅导员、高校天文社团、青少年科普组织者。
- 证据：项目计划 §1–§3；enhancements §1 叙事。

### 第 4 页｜方案总览与四个 Skill（预算第 2/2 页）
- 闭环流程图（新画图 1）：观测需求 → Qwen 结构化解析 → 确定性计算 → Allowed Claims → Qwen 选表达 → 程序渲染 → 执行/日志 → 证据复盘 → 下一轮输入。
- 四 Skill 表（职责/输入/输出/失败处理）——直接摘自 skills.yaml；总控 starplan.run。
- 四原则：工具算、Claim 准入、模型编排、程序渲染、报告验、人员确认。

### 第 5 页｜架构总览：三层职责（预算第 1/6 页）
- 新画图 2：确定性工具层（Astropy/astroplan，离线）／Claim 准入层（Registry + 验证 + 渲染）／Qwen 编排表达层（只选 claim_id + variant_id）／宿主转达合同。
- 核心不变量：Qwen 不生成任何天文数值；原始模型文本不直接成为用户输出。
- 证据：schemas.py（extra=forbid）、skills.yaml host_guidance。

### 第 6 页｜Claim Registry：事实的唯一入口（预算第 2/6 页）
- Claim 六类（observed/derived/procedural/human_confirmed/unconfirmed/prohibited）、validity_scope、display_tolerance、来源哈希；claims.json + registry_hash。
- 例子：obs.peak_altitude 85.0° ← observability_plan.hourly_data（引用 case_01 的 claims.json 片段截图）。
- 证据：evidence/case_01_m31_normal/claims.json。

### 第 7 页｜ExpressionPlan 与 8 步验证 + fail-closed（预算第 3/6 页）
- Qwen 只返回 claim_id + sentence_variant_id + 顺序/语气；extra=forbid 拒绝夹带字段。
- 8 步验证表；任何失败 → 确定性回退，原文不落地。
- 证据：expression_validator.py、evidence/case_01_m31_normal/expression_plan.json。

### 第 8 页｜确定性渲染与交付合同门禁（预算第 4/6 页）
- RenderedDocument/RenderedBlock（text_hash）、sentence_claim_map 双向覆盖；7 步交付合同；RunOutcome 三轴正交状态（业务/验证/交付）；BLOCKED 公共返回 0 事实。
- 证据：render_trace.json、sentence_claim_map.json、run_outcome.json、validation_report.md。

### 第 9 页｜真实 Qwen 调用中的防幻觉（预算第 5/6 页）——实证小节
- online_qwen_evidence 三件套：① 案例 1 delivery=qwen_expression_plan（1 次真实调用）；② Chat 4 次工具编排；③ 原文 3 个不可溯源数值被幻觉核查拦截、最终输出为 Claim 渲染。
- 摆放：左侧工具链调用截图/表，右侧 model_call_log 条目摘录 + hallucination_blocked=true。
- 证据：evidence/online_qwen_evidence/（README、manifest、chat_conversation.json）。

### 第 10 页｜离线可复现策略（预算第 6/6 页）
- IERS/闰秒离线策略（astro_runtime.py）、STARPLAN_MODEL_MODE=offline 网络 tripwire、无 Key/无缓存/断网仍出结果；.env.example。
- 证据：astro_runtime.py、tests/test_runtime_offline_policy.py。

### 第 11 页｜案例一：M31 正常可观测（预算第 1/5 页）
- 输入 → 数值（坐标 RA 10.6847°/Dec 41.2688°、峰值 85.0°、窗口 19:13–04:28）→ 科学窗口 vs 现实活动时段（18:58 准备/19:13–20:43 观测/20:58 收尾）。
- 图：visibility_curve.png（case_01）。证据：evidence/case_01_m31_normal/ 全链。

### 第 12 页｜案例二：M42 不可观测与备选（预算第 2/5 页）
- 失败路径价值：not_observable_reason=altitude（最高 -5.7°）+ 已验证备选 M29（75.2°）/M57（56.3°）+ 改期/室内备选。
- 强调“不可观测是成功计算出的业务结论”，与工具失败严格区分。证据：case_02_m42_unfavorable/。

### 第 13 页｜案例三（上）：日志复盘与证据归因（预算第 3/5 页）
- 构造日志（19:30/22:30/partly_cloudy/晚到/三脚架不稳）→ 偏差分类 → cause_id 精确因果链（evidence_based/possible/undetermined 三档）。
- 证据：case_03_m31_review_loop/review_trace.json、review_report.md。

### 第 14 页｜案例三（下）：可执行下一轮与 before/after（预算第 4/5 页）
- next_activity_input.json 通过 StarPlanInput Schema 重进 runner；活动时段 19:13–20:43 → 19:30–21:00，每项变化引用 cause_id；删除证据后补丁消失。
- 图：loop_before_after.md 表格。证据：next_activity_input.json、second_plan.json。

### 第 15 页｜分众三视图、未成年人安全与真实边界（预算第 5/5 页）
- 同一 Claims → organizer/facilitator/learner 三视图（事实句同 claim_id）；youth_activity_policy_v1（监护人许可/成人陪同/点名，模型不自动确认）。
- 预留半页：实地观测记录（8/16–8/22 尝试；成行放一页用户证据，未成行放“如实取消记录”，均未发生则删并保留“桌面演练”诚实声明）。
- 证据：outreach_pack_facilitator.md / outreach_pack_learner.md、human_confirmation.md。

### 第 16 页｜评测（一）：测试体系与对抗测试（预算第 1/4 页）
- 242 离线回归（分层：单元/Layer1-3 E2E/对抗）+ 9 在线集成；对抗矩阵表（注入纯文本幻觉、伪造 claim/variant、提示注入、非法 JSON、空响应 → 全部 fail-closed）。
- 证据：tests/ 目录、run_offline_ci.bat。

### 第 17 页｜评测（二）：科学交叉校验与裸 Qwen 对照（预算第 2/4 页）
- cross_validate.py：astroplan 独立实现对账 12/12（时间 2min/角度 0.5°/月相 0.03 容差）。
- 裸 Qwen vs Qwen+StarPlan 对照表（8/14–8/17 待做：3–5 个诱导问题 + astropy 标准答案 + 数值偏差）。
- 证据：scripts/cross_validate.py、数据验证日志/catalog_validation_log_*。

### 第 18 页｜评测（三）：双环境复现与证据包（预算第 3/4 页）
- 第二环境全新 venv：242 passed、哈希对比 0/0/0（STRICT/TOLERANT/VALUE 三类口径）；证据包目录树图 + evidence_manifest 哈希；两层证据说明（离线基线 + 在线 Qwen）。
- 证据：evidence/second_environment_repro.md、evidence_manifest.json、online_qwen_evidence/README.md。

### 第 19 页｜复现指南与智能体加载（预算第 4/4 页）
- 三条命令：bootstrap_windows.ps1 → run_offline_ci.bat → run_case.py 三案例；MCP 配置（mcp.starplan.json）+ 7 工具清单；依赖与许可证摘要表（引用 source_license_inventory.md）。
- 证据：StarPlan/README.md、qoderwork/QODERWORK_MCP.md、evidence/source_license_inventory.md。

### 第 20 页｜附录索引与限制声明
- 交付物清单 + 证据文件索引表（每页证据路径汇总）；MVP 限制与未闭合项诚实声明（单晚、无行星/天气、review 未走 RenderedDocument 等，摘自 README“尚未完全闭合”）；联系方式留白。

## 2. 图表清单（新画 2–3 张，其余用现有产物）

| 图 | 类型 | 状态 |
|---|---|---|
| 图 1 闭环流程图 | 新画（第 4 页） | 待画 |
| 图 2 三层职责 + 数据流图 | 新画（第 5 页） | 待画 |
| 图 3 Claim 数据流（可选，第 6 页） | 新画 | 视篇幅 |
| visibility_curve.png ×2 | 现有（第 11/12 页） | 直接引用 case_01/case_02 |
| before/after 表 | 现有 loop_before_after.md（第 14 页） | 转表格 |
| 三视图对照截图 | 现有（第 15 页） | 截图 outreach_pack_*.md |
| 对抗测试矩阵表 | 现有测试用例整理（第 16 页） | 整理成表 |
| 裸 Qwen 对照表 | 待做（第 17 页） | 8/14–8/17 完成 |
| 证据包目录树 | 现有（第 18 页） | 截图或树状文本 |

## 3. 演示视频脚本骨架（6–8 分钟）

| 时间 | 内容 | 素材 |
|---|---|---|
| 0:00–0:30 | 痛点：传统流程分散、难查、难复现 | 字幕/旁白 + 图 1 |
| 0:30–1:10 | 自然语言输入观测需求（QoderWork 或 Chat 入口） | 录屏（待录） |
| 1:10–2:00 | 确定性计算 + 来源展示（坐标/窗口/峰值） | 录屏 runs 产物 |
| 2:00–2:40 | 科学窗口 vs 现实活动时段 | case_01 曲线 |
| 2:40–3:30 | 同一 Claims 三视图 | 三视图滚动 |
| 3:30–4:10 | 不可观测失败路径 + 备选（M42） | case_02 |
| 4:10–5:10 | 日志复盘 → 可执行下一轮 → before/after | case_03 + loop_before_after |
| 5:10–6:10 | 防幻觉：裸 Qwen 对照 + Chat 拦截实况 | 对照表 + live_chat 录屏 |
| 6:10–7:10 | 证据链：RunOutcome/哈希/双环境 | 证据包目录树 |
| 7:10–7:50 | QoderWork 加载链（Skill 触发 + 7 工具 + Task Monitor） | 待录屏（P2 问题 4） |
| 7:50–8:00 | 结束信息页 | — |

## 4. 制作分工建议

- 主笔（A）：第 1–4、11–15 页（叙事 + 案例）；技术口（B）：第 5–10、16–20 页（架构 + 评测 + 复现）。
- 我（审查方）可对每页草案按评委视角逐页反馈；排版用 Typora/Word 皆可，先定稿内容再排版。
- 冻结前检查：页数 ≤20、无个人路径/Key、每页证据文件存在且哈希与 manifest 一致。
