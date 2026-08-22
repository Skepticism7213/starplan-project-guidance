# QoderWork 应用内实际加载与 MCP 调用凭证

- 环境：QoderWork CN 桌面端（Windows 11，2026-08-05）。
- Skill：`~/.qoderwork/skills/starplan-loop/SKILL.md` 已安装（name=starplan-loop）。
- MCP：`~/.qoderworkcn/mcp.json` 已配置 `starplan` 服务；客户端系统提醒中可见 7 个工具：
  `starplan.run`、`starplan.run_loop`、`skill.target_resolve`、`skill.resolve_location`、
  `skill.observability_plan`、`skill.outreach_pack`、`skill.observation_review`。
- 调用路径：QoderWork 在每次调用前先执行 `qw_mcp_get` 获取工具 Schema，再执行
  `qw_mcp_call`；工具调用经用户授权后由本机 Python 运行 `scripts/starplan_mcp_server.py`。

## 实际会话摘录

| 时间（2026-08-05） | 用户任务 | QoderWork 实际调用 | 返回结果 |
|---|---|---|---|
| 17:02–17:07 | 为 2026-10-17 济南四门塔 M31 新手观测活动生成观测计划、三视图科普包与人工核对清单 | `skill.target_resolve`，随后 `starplan.run` | `run_id=m31_济南-四门塔_20261017_170745`，`validation_status=passed` |
| 17:22–17:23 | 2026-07-25 在济南四门塔用双筒看 M42 是否适合，若不适合给原因与备选 | `starplan.run` | `run_id=m42_济南-四门塔_20260725_172320`，`validation_status=passed`，`is_observable=false`，备选 M29/M57 |
| 18:43–18:45 | 根据 M31 实际活动日志复盘偏差并生成下一轮可执行输入 | `starplan.run`（含 `observation_log`） | `run_id=m31_济南-四门塔_20261017_184517_review`，`validation_status=passed`，生成复盘与下一轮输入 |
| 19:01–19:02 | 读取 next_activity_input.json 跑第二轮并给 before/after 摘要 | `starplan.run` | `run_id=m31_济南-四门塔_20261017_190214`，`validation_status=passed`，活动时段发生证据驱动变化 |

## 与证据包和源代码的对应关系

- 上述 `run_id` 与 `evidence/evidence_manifest.json` 中的三案例运行一一对应。
- 会话输出由 QoderWork 的 qodercli 日志记录，关键行形如：
  `tool.requested tool_name="mcp__qw-builtin__qw_mcp_call" ... toolName="mcp__starplan__starplan.run"`。
- 完整原始日志在本机 `C:\Users\<user>\.qoderworkcn\logs\runs\2026-08-05T*-p17956\qodercli.log`
  （包含会话号与工具参数；未包含任何 API Key）。
- 正式演示视频尚未录制；视频完成后将在 P20 中补充链接。
