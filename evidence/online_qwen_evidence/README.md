# 真实 Qwen/百炼 在线调用证据补充包

本目录是“实际使用阿里云 Qwen 系列模型”的提交级证据。它与主证据包
（evidence/case_01_m31_normal 等）分工明确：

- **主证据包 = 离线确定性基线**：三案例在 STARPLAN_MODEL_MODE=offline 下运行，
  保证评委在无 Key、无网络环境下也能一键复现相同结果（第二环境复跑 242 passed、
  哈希对比 0/0/0 均针对该基线）。
- **本目录 = 真实模型调用证据**：同一套输入在在线模式下运行，展示 Qwen 的
  三种真实用法：结构化入口的 ExpressionPlan 交付、Chat 工具编排、幻觉拦截。

## 一、证据内容

| 目录 | 运行 | 展示内容 | 关键状态 |
|---|---|---|---|
| case_01_live_expression_plan/ | runs/live_case1_20260813 | 结构化输入案例 1：Qwen 选择 Claim 与句式（ExpressionPlan），程序确定性渲染活动包 | delivery=qwen_expression_plan、qwen_used=true、model_called=true、1 次 type=model_call |
| chat_demo_live/ | runs/live_chat_20260813 | 自然语言需求 → Qwen 工具编排（4 次工具调用：target_resolve → resolve_location → observability_plan → outreach_pack）→ 最终回答 | 4 次 type=model_call；Qwen 原文中 3 个不可溯源数值被幻觉核查阻断，最终输出改用 Claim 渲染（hallucination_blocked=true） |

模型：qwen3.7-max（百炼原生 DashScope 端点，DEFAULT_MODEL）。调用时间：2026-08-13。
网络：经本地代理访问 dashscope，未在任何产物中写入 API Key（本目录已做 sk- 全文扫描，0 命中）。

## 二、评委可复现方式

前提：StarPlan/.env 中配置有效 DASHSCOPE_API_KEY（不进仓库），依赖安装见 StarPlan/README.md。

结构化入口（案例 1，在线，Qwen ExpressionPlan 交付）：

```powershell
StarPlan\.venv\Scripts\python.exe -X utf8 -c "import json,sys; sys.path.insert(0,'StarPlan'); from starplan_skills.runner import run_starplan; data=json.load(open('StarPlan/examples/case_01_m31_jinan.json',encoding='utf-8')); r=run_starplan(data,run_id='live_case1_repro'); print(r['run_id'], r['validation_status'], r['delivery_status'])"
```

预期输出结尾：live_case1_repro passed qwen_expression_plan

Chat 工具编排演示（自然语言触发）：

```powershell
StarPlan\.venv\Scripts\python.exe -X utf8 -c "import sys; sys.path.insert(0,'StarPlan'); from starplan_skills.runner import run_starplan_chat; r=run_starplan_chat('我们天文社计划2026年10月17日晚上在济南四门塔组织一次M31观测活动，受众是社团新成员，用双筒望远镜，帮我安排一下。', run_id='live_chat_repro'); print(r['run_id'], r['public_output_validation'], r['tools_called'], 'model_calls=', r['model_call_count'])"
```

预期输出：passed + 4 个工具 + 4 次模型调用（不同轮次的原文数值可能不同，幻觉拦截状态以当次运行为准）。

说明：

- ExpressionPlan 的具体 claim/variant 选择每次运行可能不同（模型非确定），因此本目录
  文件哈希是“本次运行快照”性质；数值事实均来自确定性工具，与离线基线一致，可对照
  evidence/case_01_m31_normal/ 的同名文件核对。
- Chat 演示中 Qwen 自由文本永远不直接交付：chat_conversation.json 里的
  blocked_content 仅作审计用途保留，最终输出为 Claim 渲染文本。

## 三、文件清单

每个运行目录的产物含义与主证据包一致（input.json、claims.json、
expression_plan.json、render_trace.json、rendered_document.json、
sentence_claim_map.json、outreach_pack*.md、run_outcome.json、
calculation_manifest.json、model_call_log.jsonl、validation_report.md）；
Chat 额外含 chat_conversation.json（含工具调用链与幻觉核查记录，审计用）。
哈希与状态汇总见 online_evidence_manifest.json。
