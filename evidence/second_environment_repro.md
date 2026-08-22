# 第二环境复跑记录

> 目的：证明提交包在干净环境可安装、可运行、可复现。本记录由 QoderWork 在全新第二环境自动执行并填写。

## 1. 环境信息

- 复跑日期：2026-08-09
- 复跑人：QoderWork 自动化第二环境复跑（第二轮，验证 `87624af` 修复）
- 操作系统及版本：Windows 11 (10.0.26100)
- Python 版本：`python --version` → Python 3.13.9
- pip 版本：`pip --version` → pip 25.2
- 关键依赖版本：
  - astropy 8.0.1
  - astroplan 0.10.1
  - pydantic 2.13.4
  - dashscope 1.26.6
  - matplotlib 3.11.1
  - numpy 2.5.1
  - PyYAML 6.0.3
  - pytest 9.1.1
  - 完整 `pip freeze` 见 `StarPlan/second_venv_pip_freeze.txt`
- 是否全新环境（未复用本机缓存/venv）：是（全新 `.venv`，位于第二环境机器的 `<仓库根目录>\StarPlan\.venv`）

## 2. 安装复现

```text
git clone https://github.com/Skepticism7213/starplan-project-guidance.git
cd starplan-project-guidance/StarPlan
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

- 安装是否一次成功：是
- Windows 是否使用 `scripts/bootstrap_windows.ps1`：否（使用 `python -m venv` + `pip install -r requirements.txt`）
- 克隆基线提交：`8c331c04d7be82d0b4d8d8b13c8f159ace083cb6`
- 基线有效性说明：复跑基线 `8c331c0` 与当前 main（`0f94ec6`）之间的差异仅为日志与文档（7 个文件，无任何 `.py` 代码变更），代码等价，本复跑结论对当前 main 依然有效。
- 备注：本次克隆未遇到 TLS 错误，正常完成。

## 3. 离线回归

```text
.venv\Scripts\python -X utf8 -m compileall starplan_skills scripts tests -q
.venv\Scripts\python -X utf8 scripts/validate_examples.py
STARPLAN_MODEL_MODE=offline .venv\Scripts\python -X utf8 -m pytest tests/ -p no:capture --ignore=tests/test_qwen_integration.py -q --tb=short
```

- 测试结果：**242 passed / 0 failed / 0 skipped**（112.06s）
- 与复跑时仓库记录是否一致：是（基线 `8c331c0` 离线回归 242 条）
- 详细日志：`StarPlan/pytest_second_env.log`
- 注：`13f02d4` 重建证据包并新增对比脚本回归测试后，仓库离线基线为 **242 条**。v0.9.1 新增 6 项可靠性回归后，当前仓库离线基线为 **248 条**；Windows 第二环境在 v0.9.1 上复跑后应更新为 248 passed。

## 4. 三案例复跑

所有案例均在 `STARPLAN_MODEL_MODE=offline` 下执行，避免网络模型调用并保证确定性。

| 案例 | 命令 | validation_status | activity_slot | 与 evidence 哈希对比 |
|---|---|---|---|---|
| 案例一 | `run_case.py examples/case_01_m31_jinan.json` | passed | 2026-10-17T19:13:49.687500 ~ 2026-10-17T20:43:49.687500 | 通过（退出码 0） |
| 案例二 | `run_case.py examples/case_02_unfavorable_window.json` | passed | None（目标不可观测） | 通过（退出码 0） |
| 案例三 | `run_case.py examples/case_03_observation_review.json` | passed | 第一轮：2026-10-17T19:13:49.687500 ~ 2026-10-17T20:43:49.687500 | 通过（退出码 0） |

实际 run 目录：

- 案例一：`m31_济南-四门塔_20261017_105208`（24 个文件）
- 案例二：`m42_济南-四门塔_20260725_105217`（16 个文件）
- 案例三第一轮：`m31_济南-四门塔_20261017_105229_review`（29 个文件，识别 3 项偏差）
- 案例三第二轮：`m31_review_20261017_next`（24 个文件，validation_status: passed，activity_slot.start: 2026-10-17T19:30:00）

案例三第二轮目录由 `next_activity_input.json` 补跑生成：

```text
run_id: m31_review_20261017_next
validation_status: passed
activity_slot: 2026-10-17T19:30:00 ~ 2026-10-17T21:00:00
```

### 4.1 一键哈希对比（推荐）

仓库提供跨平台对比脚本，会自动区分“必须字节一致的文件”、
“按语义/关键字段一致的文件”和“允许预期差异的文件”：

```powershell
# 案例一 / 案例二（把 <new_run_dir> 换成新环境实际生成的目录）
StarPlan\.venv\Scripts\python.exe -X utf8 StarPlan\scripts\compare_evidence_hashes.py `
  --case case_01_m31_normal --run-dir "StarPlan\runs\<new_run_dir>"

StarPlan\.venv\Scripts\python.exe -X utf8 StarPlan\scripts\compare_evidence_hashes.py `
  --case case_02_m42_unfavorable --run-dir "StarPlan\runs\<new_run_dir>"

# 案例三（第一轮复盘目录 + 第二轮目录）
StarPlan\.venv\Scripts\python.exe -X utf8 StarPlan\scripts\compare_evidence_hashes.py `
  --case case_03_m31_review_loop `
  --run-dir "StarPlan\runs\<new_review_run_dir>" `
  --second-run-dir "StarPlan\runs\<new_second_run_dir>"
```

### 4.2 一键哈希对比结果（8c331c0 基线实测）

执行命令：

```powershell
StarPlan\.venv\Scripts\python.exe -X utf8 StarPlan\scripts\compare_evidence_hashes.py `
  --case case_01_m31_normal --run-dir "StarPlan\runs\m31_济南-四门塔_20261017_105208"

StarPlan\.venv\Scripts\python.exe -X utf8 StarPlan\scripts\compare_evidence_hashes.py `
  --case case_02_m42_unfavorable --run-dir "StarPlan\runs\m42_济南-四门塔_20260725_105217"

StarPlan\.venv\Scripts\python.exe -X utf8 StarPlan\scripts\compare_evidence_hashes.py `
  --case case_03_m31_review_loop `
  --run-dir "StarPlan\runs\m31_济南-四门塔_20261017_105229_review" `
  --second-run-dir "StarPlan\runs\m31_review_20261017_next"
```

结果读法（`13f02d4` 后的对比语义）：

- `[OK]`：该文件一致（或字节不同但关键字段一致）。
- `input.json` / `observation_log.json`：按规范化 JSON 语义比较，字段顺序和 `2`/`2.0` 不会造成误报。
- `claims.json`：比较 Claim 内容、稳定输入哈希和规则/模板哈希；运行中间产物哈希差异不直接判失败。
- `[DIFF]`：字节不同，属于预期内差异（时间戳/绝对路径/图表渲染等），不需处理。
- `[FAIL] 必需产物缺失` 或 `[FAIL] STRICT 不一致`：必须排查（输入、星表、代码版本或克隆不完整）。
- `[FAIL] 科学/状态字段不一致`：必须排查（窗口、活动时段、状态等数值不同）。

退出码：`0` 全部通过；`1` 必需产物缺失或 STRICT 不一致；`2` 数值字段不一致。

三层对比结果：

| 案例 | [OK] | [DIFF]（预期内） | [FAIL] STRICT | [FAIL] VALUE |
|---|---|---|---|---|
| 案例一 | resolved_target.json、plan.json（关键字段一致）、expression_plan.json、render_trace.json、rendered_document.json、sentence_claim_map.json、outreach_pack*.md、run_outcome.json（关键字段一致） | observability.csv、visibility_curve.png、validation_report.md、calculation_manifest.json、model_call_log.jsonl、state_log.json、claims.json（语义一致） | 无 | 无 |
| 案例二 | resolved_target.json、plan.json（关键字段一致）、observability.csv、visibility_curve.png、expression_plan.json、render_trace.json、rendered_document.json、sentence_claim_map.json、outreach_pack.md、run_outcome.json（关键字段一致） | validation_report.md、calculation_manifest.json、model_call_log.jsonl、state_log.json、claims.json（语义一致） | 无 | 无 |
| 案例三 | resolved_target.json、plan.json（关键字段一致）、expression_plan.json、render_trace.json、rendered_document.json、sentence_claim_map.json、outreach_pack*.md、review_trace.json（关键字段一致）、revised_plan.json、next_activity_input.json、run_outcome.json（关键字段一致）、second_plan.json（关键字段一致）、second_run_outcome.json（关键字段一致） | observability.csv、visibility_curve.png、review_report.md、validation_report.md、calculation_manifest.json、model_call_log.jsonl、state_log.json、claims.json（语义一致） | 无 | 无 |

退出码：案例一=0，案例二=0，案例三=0（全部通过）。

## 5. 差异与问题记录

本次复跑（基线 `8c331c0`）三案例哈希对比退出码全部为 0，无未说明差异。

所有 `[DIFF]` 标记均为预期内差异（时间戳、run_id、浮点格式、图表渲染等），不影响科学正确性。

历史差异记录（`b0ee771` 基线）见上一版复跑记录，已在 `13f02d4` 修复并重建证据包。

## 6. 结论

- [x] 复现成功：新环境可安装、可运行，三案例结果与提交包一致。
- [ ] 复现成功但存在已说明差异（见第 5 节）。
- [ ] 复现失败（阻塞项：____）。

全新环境（Python 3.13.9 + pip 25.2）在基线 `8c331c0` 上完成复跑：离线回归 242 passed，三案例哈希对比退出码 0/0/0，复现成功。

- 签名：袁骋宇
