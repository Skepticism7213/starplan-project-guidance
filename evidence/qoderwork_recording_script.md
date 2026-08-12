# QoderWork 实际加载与录屏脚本（P2 问题 4 定稿）

> 目的：产出官方要求的"调用凭证"——QoderWork 应用内实际加载 StarPlan Skill、
> 通过 MCP 调用确定性工具、完成三组典型任务并录屏。视频同时作为 P4 演示素材。

## 1. 验收标准

- [ ] QoderWork 中 Skill `starplan-loop` 可被自动/手动触发。
- [ ] MCP 服务 `starplan` 显示绿色连接，展开可见 7 个工具。
- [ ] 三组任务跑通，返回 `validation_status=passed`。
- [ ] 任务侧边栏/Task Monitor 显示"使用了 starplan-loop Skill 与 starplan MCP"。
- [ ] 录屏覆盖：Skill 已安装 → MCP 已连接 → 三任务 → 工具调用确认 →
      runs 产物核对；无 API Key 出现。
- [ ] 视频 6–8 分钟，任务三使用 canonical 口径（19:30/partly_cloudy/3 项偏差）。

## 2. 录屏前准备

### 2.1 本机清单（2026-08-12 已确认）

- [x] QoderWork CN 已安装。
- [x] StarPlan Skill 已复制到 `~/.qoderwork/skills/starplan-loop/SKILL.md`。
- [x] 项目 venv 就绪（astropy 8.0.1 / astroplan 0.10.1）。
- [ ] **MCP 服务未配置**（需在应用内添加，见 2.2）。

### 2.2 添加 MCP 服务（录屏前完成，不属于录屏内容）

QoderWork →「扩展」→「连接器」（或「设置」→「MCP 服务」）→ **+ 添加** →
选择"粘贴 JSON 配置"，粘贴（替换为实际路径）：

```json
{
  "mcpServers": {
    "starplan": {
      "command": "<仓库根目录>\\StarPlan\\.venv\\Scripts\\python.exe",
      "args": ["-X", "utf8", "<仓库根目录>\\StarPlan\\scripts\\starplan_mcp_server.py"],
      "env": {
        "STARPLAN_MODEL_MODE": "offline",
        "PYTHONIOENCODING": "utf-8"
      }
    }
  }
}
```

保存后：服务名左侧绿色圆点 = 成功；展开应见 7 个工具。若界面有
"Request Timeout"，调到 120 秒以上。

### 2.3 预演（不录屏）

把三组任务各跑一遍，确认输出稳定、无 Schema 报错，再正式录屏。

## 3. 三组任务（canonical 口径）

### 任务 1：M31 正常可观测

```text
我们天文社 2026-10-17 想在济南四门塔组织一次 M31 新手观测活动，
受众是高中天文社新成员，用双筒望远镜，时长 90 分钟。
请生成观测计划、三视图科普活动包，以及需要人工确认的清单。
```

预期：`starplan.run` → `is_observable=true`、科学窗口 19:13~次日 04:28、
活动时段 19:13~20:43、三视图齐全。

### 任务 2：M42 不适合观测及备选

```text
2026-07-25 在济南四门塔用双筒看 M42 猎户座大星云，适合吗？
如果不适合，给出原因和备选目标或时间。
```

预期：`is_observable=false`、原因码 `altitude`（M42 最高 -5.7°）、
备选 M29（75.2°，01:36–03:21）与 M57（56.3°，01:36–03:21）。

### 任务 3：M31 复盘闭环（canonical 19:30 版）

```text
上次 M31 活动实际 19:30 才开始（原计划 19:13，晚到约 16 分钟），22:30 结束，
期间有薄云、三脚架不太稳。请复盘偏差原因并生成下一轮可执行输入。
```

若 QoderWork 参数构造失败，附上结构化日志：

```json
{
  "actual_start_time": "2026-10-17T19:30:00+08:00",
  "actual_end_time": "2026-10-17T22:30:00+08:00",
  "targets_observed": ["M31"],
  "targets_missed": [],
  "equipment_used": "binoculars",
  "cloud_cover": "partly_cloudy",
  "seeing_conditions": "fair",
  "observer_notes": "晚到；20:50-21:10有薄云；三脚架不稳；新成员反馈M31不如预期清晰",
  "success_rating": 3
}
```

预期：3 项偏差（延迟 16 分钟/云量/三脚架）、`cause.team_late` 等归因、
修订 `preferred_start=19:30`、生成 `next_activity_input.json`；
让 QoderWork 读取该文件再跑第二轮，活动时段应为 19:30~21:00。

## 4. 录屏分镜（6–8 分钟）

| 时间 | 画面 | 操作与台词要点 |
|---|---|---|
| 0:00–0:40 | 开场 | 展示 `~/.qoderwork/skills/starplan-loop/SKILL.md` 存在；一句话："QoderWork 是 Qwen 语言层，StarPlan 工具层做确定性计算，不需要任何 API Key" |
| 0:40–1:30 | 连接器页面 | 展示 MCP 服务 `starplan` 绿色圆点 + 展开 7 个工具（starplan.run / run_loop / 4 个 Skill / resolve_location） |
| 1:30–3:10 | 任务 1 | 粘贴 prompt → 展示 Skill 自动触发 → 工具调用确认（`Ctrl+Enter`）→ 展示返回摘要（窗口/活动时段/三视图） |
| 3:10–4:40 | 任务 2 | 粘贴 prompt → 展示 `is_observable=false` + 原因码 + 备选 M29/M57 → 强调"模型没有编造，数值来自工具" |
| 4:40–6:40 | 任务 3 | 粘贴 prompt（必要时附日志 JSON）→ 展示 3 项偏差、归因、修订 → 让 QoderWork 用 `next_activity_input.json` 跑第二轮 → 展示 activity_slot 19:30~21:00 |
| 6:40–7:40 | 产物核对 | 打开任务侧边栏/Task Monitor 展示"使用了 starplan-loop + starplan MCP"；再打开 `StarPlan/runs/<最新 run_id>/` 展示 `plan.json`、`outreach_pack*.md`、`review_report.md`、`validation_report.md`、`run_outcome.json` |
| 7:40–8:00 | 收尾 | 强调：断网可跑、数值确定性、人工确认清单、产物哈希可复现（对应第二环境 0/0/0） |

## 5. 录屏后检查与归档

1. 视频文件名建议：`starplan-qoderwork-demo-2026-08-12.mp4`。
2. 记录三任务实际 run_id（从 Task Monitor 或 `runs/` 最新目录读取）。
3. 把 run_id 与 `evidence/` 三案例对齐（案例三应为 canonical 19:30 口径）。
4. 视频存到团队共享盘/仓库外的材料目录（视频一般不提交进 git）。
5. 在 `starplan-error-check-and-phase-plan-<日期>.md` 中登记"P2 问题 4 完成"。

## 6. 常见问题

| 现象 | 处理 |
|---|---|
| Skill 不自动触发 | 输入 `/` 选 `starplan-loop`，或说"使用 starplan-loop skill" |
| MCP 红点 | 检查 Python/脚本路径、依赖；先在终端手动启动一次服务验证 |
| 工具调用被跳过 | 明确要求"请调用 MCP 工具 starplan.run" |
| 参数 Schema 报错 | 粘贴任务 3 的日志 JSON 兜底 |
| 录屏中不想出现内部信息 | 提前关闭其它聊天/任务；产物核对只打开本项目窗口 |
