# StarPlan Loop 错误检查与阶段计划 — 验收报告问题修正批次

日期：2026-08-09
基线：`fix/acceptance-doc-fixes` 分支（基于 `0f94ec6`）合并入 `main`
范围：2026-08-09 独立验收报告所列问题 1/2/3/5 的修正（问题 4 依赖真人操作，另行安排）
性质：文档/记录修正（无代码变更）

## 一、Error Check

### 1.1 修正内容

| 验收问题 | 修正 | 文件 |
|---|---|---|
| 问题 1：QoderWork 演示指南任务 3 仍为旧观测日志（19:45/22:00/clear/"迟到约30分钟"） | 任务 3 提示词与附带的结构化日志全部改为现行 `examples/case_03_observation_review.json` 口径（19:30/22:30/partly_cloudy/fair/延迟 16 分钟/success_rating 3），录屏口径与证据包统一 | `StarPlan/qoderwork-安装演示.md` |
| 问题 2：第二环境复跑基线 8c331c0 与当前 main 0f94ec6 不一致 | 复跑记录 §2 增加"基线有效性说明"：已核实区间差异仅 7 个日志/文档文件、无任何 `.py`，代码等价，复跑结论对当前 main 有效 | `evidence/second_environment_repro.md` |
| 问题 3：提交材料含个人本机路径 | ① 复跑记录 §1 venv 路径掩码为 `<仓库根目录>\StarPlan\.venv`；② `pytest_second_env.log` 批量脱敏 113 处（TEMP 路径 49 处、用户主目录 64 处），第二环境用户名零残留；③ 演示指南对话安装示例的绝对路径改为 `<仓库根目录>\...`；④ 全仓终扫另发现归档报告一处本机绝对路径，一并掩码 | `evidence/second_environment_repro.md`、`StarPlan/pytest_second_env.log`、`StarPlan/qoderwork-安装演示.md`、`starplan-project-guidance/archive/starplan-error-check-and-phase-plan-2026-07-20.md` |
| 问题 5：项目计划头部状态过时（停留在 2026-08-02） | "最近更新"改为 2026-08-09；状态行重写为当前实际进度（P0/P1/P2 代码与文档完成、P3 证据包与第二环境复跑完成、剩余人工签名/外部复核/加载证据录制、P4/P5 未开始） | `starplan-project-guidance/starplan-loop-project-plan.md` |

### 1.2 验证结果

| 检查项 | 结果 |
|---|---|
| 个人路径终扫（两轮第二环境用户名、本机盘符路径、下载目录模式） | 提交材料零残留（2026-08-12 补扫另修复 3 处内部文档，见补充小节） |
| 任务 3 数据与 `examples/case_03_observation_review.json` 逐字段比对 | 一致（含 observer_notes 全文与 success_rating） |
| 8c331c0..0f94ec6 差异复核 | 7 文件，无 `.py`，与注释表述一致 |
| 脱敏后日志可读性抽查 | 行结构完整，仅路径替换为占位符 |
| 离线全量门禁 `run_offline_ci.bat` | **242 passed, 0 failed**（本批无代码变更，属纪律性确认） |

未发现 CRITICAL / WARNING 级问题。问题 4（无 QoderWork 实际加载/调用/录屏证据）为真人操作项，不在本批范围。

## 二、Completion Status（对照项目计划）

- P2：代码与文档完整；**仅剩实际加载证据**——按 `qoderwork-安装演示.md` 安装 Skill、确认 7 个 MCP 工具、跑通三任务、展示 Task Monitor、录屏 6–8 分钟（问题 4）。
- P3：证据包、哈希对比、第二环境复跑完成；**剩余三份 `human_confirmation.md` 签名（负责人）与外部科学复核（`external_science_review_checklist.md`）**。填写口径已在 `human_confirmation_guide.md` 固化：三案例均勾"模拟/演示输入（桌面演练）"，不适用项标"不适用"，不得把模拟写成真实。
- P4 / P5：未开始。

## 三、Phase Plan

1. **问题 4（本周）**：由团队成员在 QoderWork 中完成真实安装与三任务录屏，产出调用凭证；录屏使用本批修正后的任务 3 口径。
2. **人工签名与外部复核（本周）**：负责人填写三份确认清单；邀请非团队成员按复核表独立验证三案例关键数值。
3. **P4（签名完成后立即启动）**：以 evidence/ 为素材制作 ≤20 页 PDF 与视频；防幻觉架构为核心章节；许可证清单（`source_license_inventory.md`）与第二环境记录直接引用。
4. 风险：外部复核人时间不可控，需提前预约；录屏机器需装好 Python 3.10+ 与项目依赖。

## 四、Immediate Next Actions

1. 安排 QoderWork 实际加载与录屏（问题 4）。
2. 负责人签署三份 `human_confirmation.md`。
3. 预约外部科学复核人。
4. P4 材料分工定稿（写作工具链、主笔、对照实验素材）。

---

## 五、2026-08-12 补充：脱敏补漏批次（纯文档）

对上一批"全仓零残留"结论做独立复核时，把扫描模式扩展到两轮第二环境的
用户名、用户主目录前缀、下载目录与盘符路径，发现并修复 3 处内部文档残留：

1. `StarPlan/数据验证日志/target_resolve_100x5_test_2026-07-23_final.log`
   （2 行）：第一次第二环境机器下载目录路径 → `<用户下载目录>`。
2. `starplan-error-check-and-phase-plan-2026-08-06-...md`：团队机器下载目录
   路径 → `<用户下载目录>`。
3. `starplan-skill-package-full-review-2026-08-03.md`：团队机器下载目录
   路径 → `<用户下载目录>`。

同时修正本报告"零残留"表述（避免把扫描模式字面量当作残留），并刷新
`starplan-loop-project-plan.md` 状态行（三份人工确认已签名，剩余外部复核）。

验证：全仓终扫（用户主目录前缀、两轮用户名、下载目录、盘符路径模式）无真实
个人路径命中；`git diff --check` 干净；本批无代码与测试改动。

## 六、2026-08-12 补充：QoderWork 录屏准备（Skill 已装 + 录屏脚本定稿）

推进 P2 问题 4（实际加载/调用/录屏证据）：

- 本机确认：QoderWork CN 已安装；StarPlan Skill 已复制到
  `~/.qoderwork/skills/starplan-loop/SKILL.md`；项目 venv 就绪
  （astropy 8.0.1 / astroplan 0.10.1）；MCP 服务尚未配置（需在应用内
  通过"粘贴 JSON 配置"添加，属录屏前准备）。
- 新增 `evidence/qoderwork_recording_script.md`：验收标准、MCP 配置模板、
  三组 canonical 任务 prompt（任务三为 19:30 版）、6–8 分钟分镜表、
  录屏后检查清单与常见问题。

本批为环境准备 + 纯文档，无代码与测试改动；`git diff --check` 干净。
