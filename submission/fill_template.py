# -*- coding: utf-8 -*-
"""Fill the official Track 3 Direction 3 submission template with StarPlan Loop content."""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import copy

SRC = '/home/think/提交要求/赛道三-方向3-星语面向AI的天文实训-提交要求及模板.docx'
OUT = '/home/think/starplan-project-guidance/submission/星程StarPlan_Loop-提交模板填写稿.docx'
IMG = '/home/think/starplan-project-guidance/submission/architecture.png'

doc = Document(SRC)
paras = list(doc.paragraphs)

def set_text(p, text, bold=False, size=None):
    # clear runs and set one run, preserving paragraph style
    for r in list(p.runs):
        r._element.getparent().remove(r._element)
    run = p.add_run(text)
    run.bold = bold
    if size:
        run.font.size = Pt(size)
    return run

def clear(p):
    for r in list(p.runs):
        r._element.getparent().remove(r._element)

def set_cell(cell, text):
    # remove all paragraphs except first
    for p in cell.paragraphs[1:]:
        p._element.getparent().remove(p._element)
    first = cell.paragraphs[0]
    for r in list(first.runs):
        r._element.getparent().remove(r._element)
    lines = text.split('\n')
    first_run = first.add_run(lines[0])
    for line in lines[1:]:
        p = cell.add_paragraph()
        p.add_run(line)

# ---------------- P1 table ----------------
t = doc.tables[0]
vals = {
    0: '星程 StarPlan Loop——面向校园天文观测与科普实训的可信 AI Ready 天文 Skills 包',
    1: '星程 StarPlan Loop——面向校园天文观测与科普实训的可信 AI Ready 天文 Skills 包',
    2: '赛道三-方向3-星语·面向 AI 的天文实训',
    3: ('本作品面向校园天文观测与科普活动，把“观测需求→目标解析→可观测性计算→现实活动时段与分众科普包→'
        '观测日志复盘→下一轮计划”封装为 Qwen 可调用的 StarPlan Loop Skills 包。天文数值由 Astropy/astroplan '
        '离线确定性计算，Qwen 只做理解、编排和表达选择。用户可见事实句经 Claim Registry、8 步验证与确定性渲染'
        '并逐句溯源。每次运行保留输入、中间结果、验证报告和三态 RunOutcome；提供 4 个 Skill、MCP 七工具适配'
        '与 QoderWork 挂载说明，以 248 项测试、三案例证据包、第二环境复现和真实 Qwen 调用验证。'),
    4: ('基座模型为阿里云百炼 Qwen 系列（qwen3.7-max 为主，兼容 qwen3.7-plus/qwen3.8-max）。'
        'Qwen 承担三类受控任务：解析自然语言为 StarPlanInput、以函数调用编排各 Skill、科普表达时仅返回 '
        'ExpressionPlan（claim_id+句式编号），不生成数值。系统以 Claim 白名单、extra=forbid、'
        '8 步验证、确定性渲染和交付合同门禁防幻觉。凭证：在线案例 delivery=qwen_expression_plan，'
        'Chat 四次工具调用并拦截 3 个不可溯源数值，以及 QoderWork 应用内 MCP 调用日志。'),
    5: '【待上传夸克网盘后填写分享链接；源码、运行说明与全部证据随作品包一并提交】',
}
for idx, text in vals.items():
    set_cell(t.rows[idx].cells[1], text)

# Screenshot placeholder under team info heading
set_text(paras[5], "【待粘贴：盖章版报名表第一页与第二页截图；请在截图旁补充团队名称、成员姓名、学校与联系方式】", size=10)

# ---------------- P1 core claims bullets ----------------
p_texts = {
    10: ('本作品实际选择的天文任务环节及其在真实工作或科普中的用途：将校园/青少年天文观测活动的'
         '“活动组织与复盘”环节改造为可调用组件，覆盖观测需求提出、目标消歧、可观测性判断、活动方案与讲解材料生成、'
         '活动后偏差复盘和下一轮计划生成；服务对象为中小学科技辅导员、高校天文社团和青少年科普活动组织者。'),
    11: ('该环节被改造成了什么形态（API、MCP、skill封装或其他可调用组件）：4 个 Pydantic Schema 化的核心 Skill'
         '（target_resolve、observability_plan、outreach_pack、observation_review）+ starplan.run/run_loop 编排入口；'
         '同时提供 MCP stdio 七工具适配器、QoderWork SKILL.md 挂载说明、Python 结构化/自然语言/Chat 三种入口，'
         '以及 skills.yaml 中完整的触发条件、输入输出、依赖来源与失败处理说明。'),
    12: ('最有代表性的结果1（可运行、可检查）：M31 案例（济南四门塔，2026-10-17）生成科学窗口 19:13–04:28、'
         '现实活动时段 19:13–20:43 和组织者/讲解员/学习者三视图科普包，运行目录含 18 项中间结果，'
         'validation_status=passed；M42 案例（2026-07-25）正确判为不可观测（not_observable_reason=altitude），'
         '并给出经完整计算验证的 M29/M57 备选目标。'),
    13: ('最有代表性的结果2（可复现、可复用）：离线 248 项测试通过；三案例证据包附 SHA-256 清单；'
         '全新 Windows 第二环境历史基线 242 passed 且哈希对比 0/0/0，v0.9.1 本地复跑 248 passed；astroplan 独立交叉校验 12/12；'
         '真实 qwen3.7-max 在线 ExpressionPlan 交付与 Chat 工具编排证据，QoderWork 应用内 MCP 实际调用日志可核验。'),
    14: ('目前仍存在的主要局限：MVP 仅支持单晚观测和内置 150 个目标、8 个地点；不含行星实时历表、实时天气、'
         '遮挡模型、望远镜控制和复杂前端；复盘报告尚未纳入 RenderedDocument 门禁；三案例为明确标注的模拟桌面演练，'
         '尚缺实地观测记录；跨平台文本换行与分视图 Markdown 双向覆盖已在 v0.9.1 修复。'),
}
for idx, text in p_texts.items():
    set_text(paras[idx], text)

# ---------------- P2 ----------------
set_text(paras[23], ('所选环节是校园天文观测活动从“能不能看、怎么看、怎么讲”到“实际做得怎样、下次怎么改”的完整组织流程。'
    '在真实科普实践中，该环节通常依赖组织者个人经验：目标名称需人工消歧，可见窗口、月相和月光影响要用多套工具或手工估算，'
    '讲解词与设备清单散落在不同文档中，活动后复盘缺乏结构化证据，下一次活动难以继承上次教训。这一任务在中学天文社、'
    '高校科普社团和青少年科技活动中高频发生，却几乎没有面向智能体的标准化组件；把它改造为可运行、可检查、可复现、'
    '可复用的 AI Ready Skills 包，能直接降低活动组织门槛并提高科学性与安全性。'))
clear(paras[24])
set_text(paras[26], ('已完成的改造包括：把目标解析、可观测性计算、科普活动包生成和观测复盘封装为 4 个可独立调用的 Skill，'
    '并统一为 Pydantic 输入输出 Schema；新增 starplan.run 与 run_loop 编排入口；以 Claim Registry 证据链重构所有用户可见事实输出；'
    '提供 MCP stdio 七工具适配器和 QoderWork SKILL.md 调用说明；每次运行自动落盘输入、CSV/PNG、plan、claims、render trace、'
    'sentence map、review/next input、validation report 与三态 RunOutcome；建立离线 IERS/闰秒策略、网络 tripwire、'
    '交付合同门禁和覆盖可观测/不可观测/待确认/工具错误/验证阻断的失败路径。'))
clear(paras[27])

# ---------------- P3 table 1 ----------------
set_text(paras[29], '服务对象与任务边界')
t = doc.tables[1]
set_cell(t.rows[1].cells[1], ('服务对象为中小学科技辅导员、高校天文社团负责人、青少年科普活动组织者，'
    '调用方既可以是人，也可以是 Qwen 智能体。应用场景是校园天文观测活动的策划、执行前核查、'
    '现场科普讲解和活动后复盘改进。'))
set_cell(t.rows[2].cells[1], ('得到一份可解释、可审计的观测活动方案：科学可见窗口、现实活动时段、风险与备选目标；'
    '组织者/讲解员/学习者三视图科普包、设备与安全清单、人工核对项；有观测日志时得到偏差归因、修订计划和'
    '可通过 StarPlanInput Schema 直接重跑的 next_activity_input.json；每次运行还得到 runs/<run_id>/ 完整证据目录。'))
set_cell(t.rows[3].cells[1], ('本包管理从观测需求到活动复盘的闭环：上游接收用户自然语言或 StarPlanInput 结构化需求；'
    '内部完成目标消歧、可观测性计算、科普表达、日志复盘与下一轮输入生成；下游把 Markdown/JSON 交付给组织者、'
    '讲解员和学习者，并把 next_activity_input.json 交回 starplan.run 或其他智能体继续执行。'))
set_cell(t.rows[4].cells[1], ('人工可通过 CLI、JSON 和 Markdown 使用，并在目标歧义、高风险窗口、未成年人安全等入口进行确认；'
    '智能体通过 MCP/SKILL 触发，Qwen 只负责解析、编排和原文转达，数值与事实句均由确定性工具和 Claim 渲染产生。'))

set_text(paras[32], ('一位高校天文社负责人向 QoderWork 中的 StarPlan Skill 提出“2026-10-17 在济南四门塔组织一次 M31 新手观测活动”，'
    'QoderWork 调用 starplan.run 完成确定性计算与三视图渲染，返回 validation_status=passed 的观测计划、活动包和人工核对清单；'
    '活动结束后负责人再导入观测日志，系统生成复盘报告和可执行的下一轮输入，完成一次“计划—执行—检查—改进”的闭环。'))
clear(paras[33])

# ---------------- P4 dependencies ----------------
t = doc.tables[3]
dep_rows = [
    ('Astropy', '坐标框架、时间系统、AltAz 变换、太阳/月球位置、批量高度角/方位角/airmass 计算',
     'Python 包，requirements.txt 声明 >=6.0；第二环境实测 8.0.1；pip 安装',
     '承担全部确定性天文计算，是“工具算、模型不生成数值”的底层基础', '内置 IERS/闰秒表仅适用项目日期范围；折射策略为 pressure=0；未来版本 API 变化需回归'),
    ('astroplan', 'Observer/FixedTarget 独立交叉校验：暮光、目标高度角/方位角、月相、可观测判定',
     'Python 包，requirements.txt 声明 >=0.9；第二环境实测 0.10.1；pip 安装',
     '与流水线手写 Astropy 路径形成第二套实现，用于科学正确性对账', '不作为主运行路径；只覆盖固定案例和容差检查'),
    ('内置目标目录 built_in_catalog_v1.json', '110 个 Messier 天体 + 40 颗亮星：标准名、别名、J2000 坐标、视星等、角大小、星座、类型',
     'data/built_in_catalog_v1.json；来源与查询日期见 catalog_provenance.json（SIMBAD TAP，2026-07-18；Yale BSC；Messier 文献值）',
     '为 target_resolve 和派生可见性规则提供可追溯的本地数据快照，避免模型凭记忆报坐标',
     '不含行星、小行星、彗星和实时历表；部分深空天体角大小/星等可能缺失并显式标记 UNCONFIRMED'),
    ('内置地点表与约束配置', '济南、北京、南京、上海、昆明、西安、成都共 8 个观测点的经纬度/海拔/时区；高度角、airmass、月光、设备匹配阈值',
     'data/locations_v1.json、data/constraints_config.yaml；团队整理并附规则版本',
     '保证同一次活动在不同机器上使用同一地点与约束，避免人工抄写经纬度与时区错误',
     '地点数量有限；阈值基于经验设定，未针对不同光污染/地形精细标定'),
    ('Qwen / 阿里云百炼 SDK 与通用依赖', 'dashscope 客户端、NumPy、Pydantic、PyYAML、matplotlib、python-dotenv、tzdata、pytest',
     'requirements.txt；完整版本见 second_venv_pip_freeze.txt；各包许可证见 evidence/source_license_inventory.md',
     '提供 Schema 校验、数值计算、可视化、模型调用和测试能力',
     'dashscope/Key 不可用时在线表达与 Chat 编排降级，核心计算与模板交付不受影响'),
]
for i, row in enumerate(dep_rows):
    if i >= len(t.rows)-1:
        t.add_row()
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[38], ('团队实际整理了哪些数据源、工具、软件、Notebook或工作流：整理了 150 个目标的本地星表与来源说明、8 个观测地点、'
    '观测约束配置、Python 依赖清单、三案例运行记录、在线 Qwen 调用证据、第二环境复跑记录、许可证清单、外部科学复核核对表和'
    'Windows/Linux 复现脚本；原分散的计算、讲解与复盘流程被统一为 4 个 Skill 与 runs/<run_id>/ 运行目录。'))
set_text(paras[39], ('依赖的来源、许可、版本和获取方式如何说明，别人能否同样取得：全部依赖来自公开渠道。Python 包以 requirements.txt '
    '声明版本下限并以 second_venv_pip_freeze.txt 固化第二环境实际版本；星表字段、查询时间与 CDS/SIMBAD 许可在 catalog_provenance.json '
    '和 source_license_inventory.md 中逐项说明；任何第三方在无 API Key、无网络条件下均可复现离线计算与三案例。'))
set_text(paras[40], ('依赖不可用、过期或版本不一致时如何处理：无 DASHSCOPE_API_KEY 或 STARPLAN_MODEL_MODE=offline 时自动切换确定性模板，'
    '核心输出不受影响；Astropy IERS 自动下载与闰秒检查在产品入口显式关闭，并在 CalculationManifest 记录 astronomy_runtime_policy；'
    '工具版本由 manifest 记录，版本差异通过 STRICT/VALUE/TOLERANT 分层哈希比较定位，必要时回退到证据包中的固定版本。'))

# ---------------- P5 table 5 ----------------
t = doc.tables[5]
p5_rows = [
    ('能否稳定运行（可运行）', '离线回归 pytest tests --ignore=tests/test_qwen_integration.py；三案例 run_case.py 端到端；MCP initialize/tools/list/tools/call 测试',
     '248 项单元、集成与对抗测试；case_01/02/03；MCP 七工具与未知工具、坏 JSON 协议用例',
     '248 passed 且三案例 validation_status=passed、退出码 0；MCP stdout 仅 JSON-RPC、工具调用结构正确',
     '任一测试失败、三案例超时或产物缺失、RunOutcome 非 passed、MCP 返回 isError 且未结构化说明'),
    ('中间结果与输出能否检查（可检查）', '运行目录逐文件核对；claims.json 的 registry_hash 与 source_artifact_hashes；render_trace/sentence_claim_map 与 Markdown 双向覆盖；'
     'run_outcome、validation_report、calculation_manifest 三态一致',
     '三案例证据包（18/16/25 项文件）与 evidence_manifest.json 的 SHA-256 前缀',
     '交付合同 0 error；任一用户可见事实句可映射到 Claim；关键产物哈希与 manifest 一致',
     '存在未知 claim、PROHIBITED claim、哈希不一致、Markdown 事实句无 trace 对应或状态文件互相矛盾'),
    ('相同条件下结果能否复现（可复现）', '全新 Windows 第二环境按 README 安装并复跑三案例；compare_evidence_hashes.py 分 STRICT/VALUE/TOLERANT 三层比较；'
     'cross_validate.py 以 astroplan 独立实现对账',
     '第二环境历史 242 项 + v0.9.1 248 项 + 三案例 + 12 项科学数值（暮光、高度角、方位角、月相、可观测判定）',
     'v0.9.1 本地 248 passed；三案例比较退出码 0；12/12 在容差内（时间 2 min、角度 0.5°、月相 0.03）',
     '科学字段偏差超过容差、必需产物缺失、STRICT 文件不一致且无法由环境差异解释'),
    ('能否被智能体或其他流程稳定调用（可复用）', 'QoderWork 加载 SKILL.md 并经 MCP 调用 starplan 工具；真实 Qwen Chat 函数调用编排；在线集成测试',
     'QoderWork 实际三任务会话及第二轮调用；qwen3.7-max ExpressionPlan 交付与 4 次 Chat 工具调用；9 项在线集成测试',
     '7 个 MCP 工具可列出并返回正确 JSON 结构；智能体自动构造参数且 run 返回 validation_status=passed',
     '工具列表缺失、调用 isError、宿主改写数值、validation=blocked 仍被描述为成功、Chat 达到最大轮次未完成'),
]
for i, row in enumerate(p5_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[45], ('测试任务如何选取，能否覆盖所选环节的主要用法：以正常可观测（M31）、不可观测与备选（M42）、含日志复盘与下一轮重跑（M31 复盘）'
    '三类典型任务为主干，另加入目标歧义、地点缺失、离线无 Key、Qwen 非法 JSON/伪造 claim/伪造变体、Claims 篡改、MCP 协议异常、'
    '极昼无天文黑夜等边界与对抗样本，覆盖本包声明范围内的主要成功与失败路径。'))
set_text(paras[46], ('由什么参考结果、人工校验或旧流程对照判断输出正确：科学数值以 astroplan 独立实现交叉校验为参考，'
    'M31/M42 的 12 项结果全部在容差内；三案例由项目负责人按 human_confirmation.md 清单逐项核对并签署；'
    '运行产物哈希由 evidence_manifest.json 固定，防止事后漂移。'))
set_text(paras[47], ('团队最重视哪几项检查，为什么：最重视数值可溯源、交付合同门禁和离线可复现。因为本方向的典型失败不是“算不出”，'
    '而是人或模型把未经验证的数值写成结论；这三项检查分别防止模型幻觉进入成稿、防止破损证据链交付、防止结果只在单机偶然成立。'))
set_text(paras[48], ('哪些结果必须判为失败或需要人工校验：验证 blocked、交付合同出现 error、Claims 被篡改、模型日志损坏、目标歧义未确认、'
    '地点缺失、无天文黑夜、活动时段无法放入科学窗口，必须判为失败；目标候选选择、高风险窗口、未成年人活动安全、'
    '天气与场地准入、设备可用性必须人工校验后才能使用。'))

# ---------------- P6 architecture + table 7 ----------------
set_text(paras[51], ('图 1 给出本作品真实架构：调用方（活动组织者或 Qwen 智能体）经 SKILL.md/MCP/API 进入 starplan.run；'
    '四个 Skill 在确定性天文运行时上完成计算；Claim 证据链负责验证与渲染；所有中间产物落入 runs/<run_id>/；'
    'RunOutcome 三态与人工确认入口共同决定最终交付。'))
# insert image after paragraph 51
from docx.oxml.ns import qn
p_img = copy.deepcopy(paras[51]._element)
# use python-docx add_picture on a new paragraph inserted after current
new_p = doc.add_paragraph()
paras[51]._element.addnext(new_p._element)
new_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = new_p.add_run()
run.add_picture(IMG, width=Inches(6.2))
cap = doc.add_paragraph()
new_p._element.addnext(cap._element)
cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = cap.add_run('图 1  StarPlan Loop 总体架构：工具算、模型编排、程序渲染、证据链检查、人员确认')
r.font.size = Pt(9)
r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

t = doc.tables[7]
p6_rows = [
    ('任务触发与输入理解', '自然语言需求、结构化 StarPlanInput 或观测日志', 'SKILL.md 触发或直接调用 starplan.run/run_starplan_chat；Qwen 解析意图或编排工具，人工可跳过模型直接调用', 'run_id、标准化输入与状态机初始记录', '解析失败即报错，不猜测字段；Qwen 不可用时允许结构化直调，不阻塞核心计算'),
    ('输入校验与参数准备', '目标名、地点 key/坐标、日期、设备、受众与可选约束', 'StarPlanInput extra=forbid 强校验；target_resolve 消歧；resolve_location 取标准经纬度/时区', 'ResolvedTarget、LocationDetail 与规范化输入', '名称歧义返回候选并要求 confirmed_target；地点缺失返回明确错误，不静默补值'),
    ('技能调用与执行', '标准化目标与地点、日期和设备约束', 'observability_plan 以 Astropy/astroplan 离线批量计算 15 分钟高度角/方位角/airmass、暮光、月光、风险与备选；outreach_pack 渲染；有日志时 observation_review 归因并生成下一轮输入', 'plan.json、outreach_pack*.md、review_report.md、next_activity_input.json', '工具异常捕获后写入 TOOL_ERROR；不可观测与工具失败严格区分；MCP 工具 isError=true'),
    ('中间结果保留与输出', '全部计算结果与模型选择', '写入 runs/<run_id>/：input/resolved_target/CSV/PNG/plan/claims/expression_plan/render_trace/rendered_document/sentence_claim_map/三视图/review/next_input/manifest/validation_report/run_outcome/model_call_log/state_log', '可审计的完整运行目录与文件哈希', '关键产物缺失或不可解析即交付合同失败，不进入交付态'),
    ('输出检查与失败处理', 'RenderedDocument、Claims 与最终 Markdown', '8 步表达式验证 + 7 步交付合同 + 三态 RunOutcome；Qwen 原文不落地', 'validation_status、delivery_status、公共返回与验证报告', 'BLOCKED + NOT_DELIVERED，公共返回 outreach_pack=None，删除交付 Markdown，并引导查看 validation_report.md'),
]

for i, row in enumerate(p6_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[54], ('以 QoderWork 中的 M31 任务为例：用户在应用中提出观测需求，SKILL.md 触发 StarPlan；QoderWork 通过 MCP 调用 '
    'skill.target_resolve 与 starplan.run；runner 校验 StarPlanInput、解析目标与地点，离线计算 15 分钟网格并生成科学窗口和现实活动时段；'
    'AllowedClaimsBuilder 注册全部事实，离线模式确定性渲染组织者/讲解员/学习者三视图；交付合同检查 Claims、trace 与 Markdown 的'
    '双向覆盖后写 RunOutcome，返回 validation_status=passed 与 run_id。活动后传入 observation_log，observation_review 生成归因和 '
    'next_activity_input.json，第二轮重跑后输出 before/after。任一验证失败时，公共返回不包含 outreach_pack 事实，并指向 validation_report.md。'))

# ---------------- P7 Qwen usage ----------------
t = doc.tables[8]
p7_rows = [
    ('模型与调用：默认 qwen3.7-max，经阿里云百炼 DashScope Generation 调用；环境变量支持 qwen3.7-plus、qwen3.8-max 及 OpenAI 兼容端点'
     '（STARPLAN_QWEN_BASE_URL/STARPLAN_QWEN_MODEL/STARPLAN_QWEN_TIMEOUT/STARPLAN_QWEN_RETRIES）。QoderWork 方案中，应用本体即 Qwen 语言层。'),
    ('角色：①自然语言解析为 StarPlanInput；②Chat 模式通过函数调用编排 target_resolve、resolve_location、observability_plan、outreach_pack、'
     'observation_review；③科普表达阶段只从 Claim 目录选择 claim_id 和 sentence_variant_id。Qwen 不生成任何天文数值或最终事实文本。'),
    ('实际提供内容：解析任务提供系统提示、当前日期和用户原文；编排任务提供工具定义、当前日期、硬性规则和逐步工具结果 JSON；'
     '表达任务提供 Claim 目录（claim_id、类型、display_value、允许变体列表）、受众与目标状态；QoderWork 侧注入 SKILL.md 与 MCP 工具说明。'),
    ('输出结构：解析任务要求严格 JSON StarPlanInput；表达任务要求 ExpressionPlan：'
     '{"schema_version":"1.0","selected_claims":[{"claim_id":"…","sentence_variant_id":"…"}],"section_order":["target","observability","risk","actions"],"tone":"…","connector_ids":[]}，'
     'Pydantic extra=forbid 拒绝协议外字段；编排任务要求使用 tool_calls 或给出无事实的完成说明。'),
    ('配合方式：Qwen 选定或编排后，程序从 Claim Registry 确定性渲染最终文本；宿主必须按 skills.yaml host_guidance 原样引用渲染文档，'
     '不得改写、扩写或补写数值；模型原文只进入 chat_conversation.json/model_call_log.jsonl 审计，不进入交付。'),
]
for i, row in enumerate(p7_rows):
    r = t.rows[i+1]
    set_cell(r.cells[1], row)

set_text(paras[59], ('一次真实上下文示例（qwen3.7-max，2026-08-13，evidence/online_qwen_evidence/case_01_live_expression_plan）：'
    '系统提示为“你只能选择目录中存在的 claim_id…不得输出任何事实性文字”；上下文提供 Claim 目录（如 obs.peak_altitude，display=85.0°，'
    'variants=[peak_altitude_v1, peak_altitude_v2, schedule_obs_peak_v1, recommended_window_peak_v1]）与受众信息。模型实际返回：'
    '{"schema_version":"1.0","selected_claims":[{"claim_id":"target.standard_name","sentence_variant_id":"target_name_v1"},'
    '{"claim_id":"obs.recommended_window","sentence_variant_id":"window_v1"},{"claim_id":"derived.visibility.naked_eye","sentence_variant_id":"naked_eye_v1"},…],'
    '"section_order":["target","observability","risk","actions"],"tone":"beginner_friendly","connector_ids":[]}。'
    '该计划通过 8 步验证后由程序渲染，最终 run_outcome 为 delivery=qwen_expression_plan、model_call_count=1。'
    'QoderWork 侧系统提醒中可见 7 个 mcp__starplan 工具，模型先 qw_mcp_get 获取 Schema 再 qw_mcp_call 调用。'))
set_text(paras[60], ('团队为减少模型编造调用参数、误读输出或跳过检查采取了什么措施：数值只允许来自工具返回；ExpressionPlan 采用白名单+'
    'extra=forbid+8 步验证，失败即确定性回退；Chat 原文永不直接交付；坐标来源核查提示；宿主转达合同要求原样引用；'
    '交付合同在最终写盘后再次核对 Claims 与 Markdown 双向覆盖。'))
set_text(paras[61], ('接口说明、参数约束和错误信息如何进入上下文：skills.yaml 描述触发条件、输入字段、输出 Schema 与失败处理；'
    'MCP 工具以 inputSchema 声明参数和 required；SKILL.md 注入“禁止编造、按状态如实转达”的步骤与 Pitfalls；'
    'Chat 系统提示注入当前日期、工具规则和“先 resolve_location 再计算”的硬性顺序。'))
set_text(paras[62], ('该设计对实际调用成功率或结果可靠性带来了什么变化：真实 qwen3.7-max 调用中 ExpressionPlan 一次通过验证并交付；'
    'Chat 完成 4 次工具编排，原文中的 44.4、61.1、100 等 3 个不可溯源数值被幻觉核查拦截，最终输出为 Claim 渲染；'
    'QoderWork 应用内三任务与第二轮调用均 validation_status=passed，且 run_id 与三案例证据包可对应核验。'))

# ---------------- P8 table 9 ----------------
t = doc.tables[9]
p8_rows = [
    ('目标名称、坐标和可见性靠人工查星表/多套工具切换；M31/M32 等易混，时区与坐标易抄错',
     'target_resolve + resolve_location + observability_plan：内置 150 目标/8 地点，批量计算窗口、暮光、月光与风险',
     '标准化 Skill + Pydantic Schema + 离线 Astropy/astroplan 批量变换',
     'ResolvedTarget/ObservabilityResult JSON；歧义候选与 requires_confirmation；逐 15 分钟 CSV 与曲线 PNG',
     '行星实时历表、在线星表同步、遮挡与光污染精细模型尚未改造'),
    ('活动方案与讲解词靠人工撰写，数值可能抄错，组织者/讲解员/学习者三版难以保持一致',
     'outreach_pack 从同一 Claim Registry 渲染三视图；Qwen 只能选择 Claim 与变体，程序负责成句',
     'Claim 白名单 + ExpressionPlan + 8 步验证 + 确定性渲染',
     'outreach_pack*.md、sentence_claim_map.json、render_trace.json；三视图共享 claim_id',
     '天气、场地真实细节仍由人工现场确认后补充'),
    ('活动后凭印象总结，偏差原因说不清，下次活动无法执行改进',
     'observation_review 将结构化日志与原计划比较，按 evidence_based/possible/undetermined 分级归因；生成修订计划和 next_activity_input.json',
     'ObservationLog Schema + 规则归因 + 白名单补丁 + run_loop before/after',
     'review_report.md、review_trace.json、revised_plan.json、next_activity_input.json、loop_before_after.md',
     'Qwen ID-only 复盘协议未实现，当前为 deterministic-only；复盘 Markdown 尚未纳入 RenderedDocument 门禁'),
    ('脚本、文档和运行记录分散，难以复现与审计',
     'runs/<run_id>/ 固定产物目录 + calculation_manifest + SHA-256 + evidence pack + compare_evidence_hashes',
     '运行目录规范 + 交付合同 + 第二环境复现脚本 + 分层哈希比较',
     '三案例证据包、evidence_manifest.json、second_environment_repro.md，可一键重建与比较',
     '跨平台换行已通过 LF 归一化修复；依赖版本采用下限声明并附 lock 文件'),
]
for i, row in enumerate(p8_rows):
    if i >= len(t.rows)-1:
        t.add_row()
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[67], ('本作品采用API、MCP、skill封装还是组合方式，为什么：采用“Python API + MCP stdio + SKILL.md”组合。'
    'Python API 是核心实现，保证强 Schema 校验和离线可测；MCP 是智能体标准调用通道，使 QoderWork 等宿主能稳定发现并调用 7 个工具；'
    'SKILL.md 负责触发识别与转达合同。组合方式让同一实现同时服务人工 CLI 和智能体。'))
set_text(paras[68], ('调用接口如何说明（参数、返回值、错误码、版本）：skills.yaml 与 MCP inputSchema 逐工具说明参数、required、输出字段；'
    '公共返回统一包含 run_id、run_dir、validation_status、delivery_status；验证失败时 outreach_pack=None；MCP 工具异常返回 '
    '{"error","error_type"} 且 isError=true；服务版本 0.9.1 在 tools/list 的 serverInfo 与 SKILL.md frontmatter 中声明。'))
set_text(paras[69], ('改造后如何保证智能体可以稳定调用，而不是只能人工运行：工具 Schema 允许模型先 qw_mcp_get 再 qw_mcp_call；'
    '离线确定性运行时避免网络抖动；extra=forbid 拒绝协议外参数；未知工具与坏 JSON fail-closed；MCP 服务进程捕获单次异常不退出；'
    '宿主转达规则与 248 项回归共同保证调用可预期。'))
set_text(paras[70], ('旧代码、旧流程与新接口的关系如何处理：本项目未接管某套遗留天文软件源码，而是把常用但分散的 Astropy/astroplan 能力、'
    '团队手工流程和文档模板重构为统一组件；旧流程中的人工判断点被保留为候选确认、风险确认和 human_confirmation 清单，'
    '不因自动化而绕过人员把关。'))

# ---------------- P9 interface table 11 ----------------
t = doc.tables[11]
p9_rows = [
    ('starplan.run：用户/智能体需要完整活动方案时；QoderWork 自然语言任务的第一入口',
     'input: StarPlanInput（target, location 或 location_detail, date_range, audience, equipment；可选 constraints、activity_preferences、audience_profile、observation_log）',
     '返回 run_id、run_dir、target、plan（含 activity_slot/备选/风险）、outreach_pack（三视图路径与要点）、review、validation_status、delivery_status',
     '缺字段或超范围：Pydantic 返回字段级错误，不猜测默认值；歧义目标要求 confirmed_target'),
    ('starplan.run_loop：需要一次完成“含日志运行→下一轮输入→二次运行→before/after”时',
     'input: 含 observation_log 的 StarPlanInput',
     '返回 first_run_id、second_run_id、revised_plan_diff、activity_slot_before/after 与两个 run 的 validation_status',
     '原始输入缺失或证据不足：不生成 next input，返回明确说明'),
    ('skill.target_resolve：用户给出目标名称，需要标准名、坐标、类型、置信度时',
     'target_name（必填）；target_type 可选提示',
     'ResolvedTarget：standard_name、ra_deg、dec_deg、visual_magnitude、angular_size、source、confidence、candidates',
     '无匹配返回空名+置信度0；歧义返回候选列表并 requires_confirmation=true'),
    ('skill.resolve_location：需要把地点名称转为经纬度/海拔/时区，防止模型猜测坐标时',
     'location_name（如 济南_四门塔）',
     '地点字典：key、name、city、latitude、longitude、elevation_m、timezone',
     '未找到：返回结构化错误，要求使用内置地点表或提供 location_detail'),
    ('skill.observability_plan：已获得目标坐标与地点，需要科学窗口、活动时段、月光与风险时',
     'ra_deg、dec_deg、target_name、location（key 或 dict）、date_range、equipment；可选 constraints、activity_preferences',
     'ObservabilityResult：is_observable、recommended_window、activity_slot、twilight、moon_info、risk_flags、alternative_suggestions、not_observable_reason',
     '参数缺失返回缺失清单；整晚不可见返回 is_observable=false+原因+备选'),
    ('skill.outreach_pack：已获得 ResolvedTarget 与 ObservabilityResult，需要生成科普材料时',
     'target、obs_result、audience、equipment；可选 goal、requested_views、youth_policy',
     'OutreachPack：pack_type、talking_points、activity_schedule、equipment_checklist、safety_notes、manual_check_items、rendered_views 路径、youth_policy_applied',
     'Claim 缺失标记 UNCONFIRMED；Qwen 无效回退模板；不可观测生成取消/备选包'),
    ('skill.observation_review：活动结束并导入观测日志后',
     'original_plan、observation_log、可选 original_input',
     'ObservationReview：deviation_summary、cause_classification、improvement_suggestions、revised_plan_diff、next_input_path',
     '日志字段缺失返回不可比较项；证据不足归为 undetermined；当前 deterministic-only 不调用 Qwen'),
]

# ensure rows
while len(t.rows)-1 < len(p9_rows):
    t.add_row()
for i, row in enumerate(p9_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[74], ('用户调用前需要准备什么（数据、环境、账号等）：Python 3.10+ 并按 requirements.txt 安装依赖；'
    '在线模式需在 .env 配置 DASHSCOPE_API_KEY（不进仓库），离线模式设置 STARPLAN_MODEL_MODE=offline 后无需任何账号；'
    'QoderWork 使用需把 qoderwork-skill/ 安装到技能目录并在应用中配置 mcp.starplan.json；核心天文计算无网络、无 Key 也能完整运行。'))
set_text(paras[76], ('一次真实调用示例（QoderWork 应用内 MCP，2026-08-05）：用户输入“2026-07-25 在济南四门塔用双筒看 M42 猎户座大星云，'
    '适合吗？如果不适合，给出原因和备选目标或时间。”QoderWork 经 qw_mcp_get 获取 Schema 后调用 mcp__starplan__starplan.run，'
    '传入 StarPlanInput JSON；工具返回 run_id=m42_济南-四门塔_20260725_172320、validation_status=passed、'
    'plan_summary.is_observable=false、not_observable_reason=altitude，备选 M29（75.2°）与 M57（56.3°）。'
    '完整产物见 evidence/case_02_m42_unfavorable/，调用链见 evidence/qoderwork_mcp_call_evidence.md。'))
clear(paras[77])

# ---------------- P10 intermediate results ----------------
t = doc.tables[13]
p10_rows = [
    ('原始输入与观测日志', 'runs/<run_id>/input.json、observation_log.json（UTF-8 JSON）', '组织者、评审；任何文本编辑器或 JSON 工具', '活动前核对目标、地点、日期、设备与受众是否属实', '以修正后的输入重新运行，并保留新旧 run_id 对照'),
    ('目标解析与计算中间产物', 'resolved_target.json、observability.csv、visibility_curve.png、plan.json', '组织者、有天文背景的复核人；表格/看图检查', '核对标准坐标、逐 15 分钟高度角、窗口、活动时段、风险与备选', '数值异常时查 catalog_provenance 与 Astropy 版本，修正后重跑'),
    ('Claim 证据链', 'claims.json（registry_hash）、expression_plan.json、render_trace.json、rendered_document.json、sentence_claim_map.json', '评审与技术复核；逐句检查 claim_id 与哈希', '抽查任一讲解句是否对应已注册 Claim，数值是否与 plan 一致', '发现未知 Claim、哈希不一致或覆盖缺失即 BLOCKED，修复数据后重跑'),
    ('复盘与下一轮输入', 'review_trace.json、revised_plan.json、next_activity_input.json、loop_before_after.md', '组织者与评审；对照实际日志查看 cause_id', '确认偏差归因与修订仅改白名单字段，且有证据支撑', '证据不足的补丁自动消失；人工不同意修订时不采用 next input'),
    ('运行审计与状态', 'calculation_manifest.json、validation_report.md、run_outcome.json、model_call_log.jsonl、state_log.json', '评审与二次审计；查看三态与模型调用', '核对 business/validation/delivery 三态一致、模型调用次数与交付方式', '状态不一致视为验证失败；人工确认清单见 evidence/case_*/human_confirmation.md'),
]
while len(t.rows)-1 < len(p10_rows):
    t.add_row()
for i, row in enumerate(p10_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[82], ('为什么保留这些中间结果，它们如何帮助判断输出可靠性：保留完整中间结果使一次运行从原始输入、计算网格、Claim 注册、'
    '模型选择到最终 Markdown 的每一步都可回溯；即使最终输出出错，也能定位是输入错误、计算错误、Claim 错误还是渲染错误，'
    '而不是只能相信一个黑盒结论。'))
set_text(paras[83], ('评审或用户如何从中间结果复核一次运行的完整过程：先看 run_outcome.json 的三态和 validation_report.md 结论；'
    '再抽查 claims.json 中数值与 plan.json/observability.csv 的一致性；用 render_trace.json 和 sentence_claim_map.json 检查'
    'Markdown 每个事实句的 claim_id 与 text_hash；最后用 evidence_manifest.json 核对文件 SHA-256 前缀。'))
set_text(paras[84], ('哪些结果必须经过人工或专业校验才能使用：目标歧义候选选择、高风险窗口与备选目标、未成年人活动的监护人许可/成人陪同/点名、'
    '观测场地开放与安全、设备可用性、天气与着装建议；这些内容在输出中列为 manual_check_items 和 youth policy 待确认项。'))
set_text(paras[85], ('哪些步骤当前没有人工校验入口，现有替代办法：天空背景/光污染、真实天气和地形遮挡没有工具数据源，'
    '系统不生成具体数值，只在报告中声明限制并要求现场人工确认；复盘中的 equipment/seeing 等弱证据项标注 possible/undetermined，'
    '不允许升级为确定结论。'))

# ---------------- P11 failure handling ----------------
t = doc.tables[15]
p11_rows = [
    ('Qwen 不可用（无 Key、离线、超时、HTTP 错误）', '离线 tripwire、_qwen_available 与异常捕获', '自动回退确定性模板；兼容端点超时/重试；核心计算不依赖模型', '持续失败且需在线表达时由人工检查 Key/网络', 'delivery=template 或 error；model_call_log 记录失败类型'),
    ('输入异常、字段缺失、目标歧义、地点未知', 'StarPlanInput extra=forbid；target_resolve 置信度与候选；resolve_location 查表', '返回字段级错误；歧义要求 confirmed_target；不静默补值', '人工选择候选或补全地点/日期', 'business=needs_confirmation 或 tool_error；公共返回不交付 outreach_pack'),
    ('目标整晚不可观测或无天文黑夜', '窗口判定与 not_observable_reason 优先级（latitude→no_astronomical_night→altitude→moonlight）', '生成取消/改期/备选包，给出 eliminated_windows 与验证过的替代目标', '人工决定改期、换目标或转室内活动', 'business=not_observable，validation=passed，与“计算失败”严格区分'),
    ('验证失败或证据链损坏（Claims 篡改、trace 缺失、哈希不一致、模型日志损坏）', '8 步表达式验证 + 7 步交付合同 + RunOutcome 三态', 'BLOCKED + NOT_DELIVERED；删除交付 Markdown；公共返回 outreach_pack=None', '人工查看 validation_report 并修复输入/产物后重跑', 'validation=blocked，delivery=not_delivered'),
    ('Chat 工具轮次耗尽、MCP 未知工具或坏 JSON-RPC', 'max_tool_rounds=6；MCP 方法白名单与 JSON 解析', 'max_rounds 视为未完成并阻断；未知方法 -32601；坏 JSON -32700；工具异常 isError=true', '宿主按 isError 或 blocked 向用户说明后重试', '公共返回 final_content 为空或固定阻断说明；服务进程不退出'),
]
while len(t.rows)-1 < len(p11_rows):
    t.add_row()
for i, row in enumerate(p11_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[90], ('哪些失败有明确的错误码、提示或降级方式：业务态 needs_confirmation/data_insufficient/tool_error/validation_blocked；'
    '交付态 not_delivered/template/deterministic_fallback/qwen_expression_plan；MCP 返回 isError=true 和 error_type；'
    'HTTP 错误、JSON 解析失败与 max_rounds 均有 finish_reason 或错误字符串。'))
set_text(paras[91], ('如何防止智能体把失败或部分失败的结果当作成功继续使用：RunOutcome 三态正交，宿主只能按 validation_status/'
    'delivery_status 转达；BLOCKED 公共返回不包含任何 outreach_pack 事实；SKILL.md 规定“validation_status=blocked/'
    'delivery_status=not_delivered 时如实告知未交付，不得用自身知识补写”；MCP 仅返回工具结果，不替宿主宣布成功。'))
set_text(paras[92], ('运行超时、重试和资源限制如何处理：STARPLAN_QWEN_TIMEOUT 默认 60 s、STARPLAN_QWEN_RETRIES 默认 1 次；'
    'Chat 最多 6 个工具轮次；离线运行关闭 IERS 自动下载与闰秒检查，避免网络等待；MCP 文档建议 request timeout ≥120 s，'
    '并记录单案例离线耗时约 2–4 s 的量级供宿主配置参考。'))

# ---------------- P12 engineering cleanup ----------------
t = doc.tables[17]
p12_rows = [
    ('Astropy/astroplan 逐样本标量计算与网络缓存依赖', '原实现每样本重复构造坐标变换，IERS/闰秒检查可能触发网络等待或缓存权限错误', '重组为 15 分钟批量 AltAz 变换；astro_runtime 统一关闭 IERS 自动下载与闰秒自动检查', '离线稳定、无网络等待；M31/M42 案例 30 秒离线超时测试通过；运行策略写入 CalculationManifest', '未做严格 before/after 基准；折射策略保持 astropy_default（pressure=0）'),
    ('散落的运行产物与人工核验记录', '缺少统一目录、哈希与审计链，难以判断结果是否被改动', '固定 runs/<run_id>/ 产物清单；calculation_manifest、validation_report、run_outcome 与文件哈希统一落盘', '第二环境历史基线 242 passed；v0.9.1 本地 248 passed；三案例哈希对比 0/0/0；证据包可一键重建', 'Schema 或模板变更需同步测试与证据包，增加维护成本'),
]
while len(t.rows)-1 < len(p12_rows):
    t.add_row()
for i, row in enumerate(p12_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[96], ('进一步整理了哪些对象，与P8必要改造的关系：整理了运行时策略、证据包重建与哈希比较脚本、Windows 一键初始化脚本；'
    '它们是 P8 中接口标准化和中间结果保留的工程化延伸，不是对某套遗留代码的逐行重写。'))
set_text(paras[97], ('整理对运行、复现或复用带来了什么实际改善：离线无 Key 可复现；三案例证据包可重复重建；第二环境可一键比较；'
    '模型调用、运行状态和工具版本进入统一审计链。'))
set_text(paras[98], ('如没有进行这类工作，当前状态和原因：本项目未接管某套外部老旧天文软件源码，因此没有“旧代码重写”对照；'
    '当前选择先把 AI Ready 改造和证据链做完整，避免为形式化加分构造没有真实基线的对照数据。'))

# ---------------- P13 representative case ----------------
t = doc.tables[19]
p13_rows = [
    ('任务触发与输入', 'QoderWork 自然语言“2026-10-17 在济南四门塔组织 M31 新手观测…”或 examples/case_01_m31_jinan.json', 'SKILL.md 触发；Qwen 获取 MCP Schema 后构造 StarPlanInput 调用 starplan.run', 'M31 目标、济南四门塔、2026-10-17、双筒望远镜、天文社新成员被正确解析', 'input.json；evidence/qoderwork_mcp_call_evidence.md；活动前人工核对输入与场地'),
    ('技能调用与执行', 'ResolvedTarget（RA 10.6847°、Dec 41.2688°）与地点坐标', 'target_resolve→resolve_location→observability_plan→outreach_pack 顺序执行；离线批量计算与 Claim 渲染', '科学窗口 19:13–04:28、峰值 85.0°、现实活动时段 19:13–20:43、三视图科普包', 'resolved_target.json、observability.csv、visibility_curve.png、plan.json、claims.json'),
    ('中间结果保留', '全部计算与渲染中间产物', '写入 runs/m31_济南-四门塔_20261017_170745/（18 项文件）', '每个讲解句可经 render_trace 与 sentence_claim_map 回到 Claim', 'render_trace.json、rendered_document*.json、sentence_claim_map*.json；负责人签署 human_confirmation.md'),
    ('输出与检查', 'RenderedDocument 与最终 Markdown', '8 步表达式验证 + 7 步交付合同 + RunOutcome 三态', 'validation_status=passed，delivery=template（离线），outreach_pack*.md 三视图完整', 'validation_report.md、run_outcome.json、calculation_manifest.json；证据哈希见 evidence_manifest.json'),
    ('复现或再次调用', '同一输入在全新 Windows 第二环境重跑；案例三则以 next_activity_input.json 二次运行', 'compare_evidence_hashes 三层比较；第二环境历史 242 tests', '248 passed；三案例对比退出码 0/0/0；活动时段 19:13–20:43 可复现', 'evidence/second_environment_repro.md；case_03 的 loop_before_after.md 展示 19:30–21:00 修订'),
]
while len(t.rows)-1 < len(p13_rows):
    t.add_row()
for i, row in enumerate(p13_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[101], ('案例对应的真实任务及选择理由：案例一 M31 正常可观测是校园天文活动最高频、最能展示完整闭环的代表任务；'
    '同一证据包另附 M42 不可观测与 M31 复盘两个互补案例，覆盖失败路径与持续改进路径。'))
set_text(paras[102], ('本案例能够展示的关键能力：自然语言/结构化双入口、确定性天文计算、现实活动时段与三视图、Claim 级证据链、'
    '交付合同门禁、人工核对入口和第二环境复现。'))
set_text(paras[103], ('本案例没有覆盖的任务或条件：行星与流星雨、多晚计划、实时天气、地形遮挡、光污染精细建模、'
    '望远镜控制与真实实地观测。'))

# ---------------- P14 tests ----------------
t = doc.tables[21]
p14_rows = [
    ('离线回归测试套件', '248 项（unit / schema / claims / 对抗 / MCP / 边界）', '全量测试，排除需真实 API 的在线集成文件', '目标消歧、窗口与月光、Claim 完整性、验证阻断、Chat 故障、MCP 协议、极昼等', 'P5 可运行 + 可检查'),
    ('三案例 CLI 端到端', '3 个固定案例多次重跑', '覆盖正常可观测、不可观测与备选、复盘闭环三类主用法', '不同业务状态、不同产物集（证据包 18/16/25 项；复盘运行目录 29 项）', 'P5 可运行 + 可检查'),
    ('在线 Qwen 集成测试', '9 项（连通性、NL 解析、ExpressionPlan、Chat 工具调用与产物）', '需有效 DASHSCOPE_API_KEY 时运行', 'qwen3.7-max 真实调用、日志落盘、Chat 至少两工具', 'P5 可复用'),
    ('QoderWork 应用内 MCP 实际会话', '3 组任务 + 1 次第二轮调用', '按 qoderwork-安装演示.md 的三任务口径', '7 工具发现、Schema 获取、starplan.run 调用、passed 返回', 'P5 可复用'),
    ('科学交叉校验与第二环境复现', '12/12 科学数值；248 tests + 三案例哈希对比', 'astroplan 独立脚本；全新 Windows venv', '暮光/高度/方位/月相/可观测判定；STRICT/VALUE/TOLERANT 分层', 'P5 可复现 + 可检查'),
]
while len(t.rows)-1 < len(p14_rows):
    t.add_row()
for i, row in enumerate(p14_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[109], ('运行成功、输出正确、复现和复用分别测了多少任务：可运行 248 项离线 + 9 项在线；输出正确 12/12 交叉校验 + 三案例人工签署；'
    '可复现 v0.9.1 本地 248 passed 与三案例哈希对比 0/0/0；可复用 QoderWork 三任务实际 MCP 调用和 7 工具协议测试。'))
set_text(paras[110], ('是否包含边界输入、依赖异常或旧流程对照：包含目标歧义、缺地点、离线无 Key、极昼、月光遮挡、Qwen 非法 JSON/伪造 Claim/变体、'
    'Claims 篡改、模型日志损坏、MCP 未知工具与坏 JSON；未做人工旧流程的计时对照。'))
set_text(paras[111], ('哪些环节或条件未纳入测试，当前适用范围：多晚观测、行星实时历表、实时天气、光污染/地形遮挡、望远镜控制、'
    '真实实地观测未纳入；当前适用范围为内置 150 目标、8 地点、单晚校园科普场景。'))
set_text(paras[112], ('测试记录、参考标准和结果文件的位置：tests/、StarPlan/pytest_second_env.log、StarPlan/数据验证日志/、'
    'evidence/、evidence/second_environment_repro.md、evidence/qoderwork_mcp_call_evidence.md。'))

# ---------------- P15 results ----------------
t = doc.tables[23]
p15_rows = [
    ('稳定运行', '248 项离线测试 + 三案例 CLI + MCP 握手', '248 passed（本地约 139 s；Windows 第二环境历史记录约 112 s）；三案例 validation_status=passed；MCP stdout 纯净', '达到', 'tests/；pytest_second_env.log；evidence/case_*/validation_report.md'),
    ('中间结果与输出可检查', '三案例证据包 18/16/25 项文件与 SHA-256 清单', '交付合同 0 error；Claims 哈希、render_trace、sentence_claim_map 与 Markdown 双向覆盖一致', '达到', 'evidence/evidence_manifest.json；run_outcome.json；claims.json；render_trace.json'),
    ('可复现', '全新 Windows 第二环境历史 242 tests + 三案例比较', '248 passed；三案例比较退出码 0/0/0；12/12 交叉校验在容差内', '达到（Windows 历史基线 + Linux 本地基线；CRLF 归一化后跨平台 STRICT 一致）', 'evidence/second_environment_repro.md；scripts/compare_evidence_hashes.py；scripts/cross_validate.py'),
    ('可复用与调用稳定', 'QoderWork 实际三任务 MCP 调用 + 在线 Qwen 证据 + 7 工具测试', '7 工具可列出；真实会话调用均 validation_status=passed；在线 ExpressionPlan 交付与 Chat 4 次工具编排成功', '基本达到；正式演示视频与外部复核待补', 'evidence/qoderwork_mcp_call_evidence.md；evidence/online_qwen_evidence/；tests/test_mcp_server.py'),
]
for i, row in enumerate(p15_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[116], ('最能支持本作品核心主张的总体结果：任何用户可见事实句都能追溯到 Claim；任何一次运行都能用 18 项以上中间产物重建；'
    '真实 Qwen 与 QoderWork 调用均验证“工具算、模型编排、程序渲染、证据链检查”。'))
set_text(paras[117], ('未达到预期的结果：QoderWork 正式演示视频尚未录制；外部科学复核未完成；实地观测未发生；'
    '外部科学复核和正式演示视频尚未完成；这两项不进入技术可靠性结论。'))
set_text(paras[118], ('自动检查、人工校验和旧流程对照是否一致：自动测试、项目负责人签署的三份 human_confirmation 与第二环境复现一致；'
    '外部独立复核尚未完成，因此“一致”目前只覆盖项目内证据。'))
set_text(paras[119], ('团队认为结果优越性的证据是什么，而不仅是主观判断：248 项回归、12/12 独立交叉校验、第二环境 0/0/0、'
    '真实 Qwen 调用中 3 个不可溯源数值被拦截、QoderWork 应用内调用日志与 SHA-256 证据清单。'))

# ---------------- P16 stability ----------------
t = doc.tables[24]
p16_rows = [
    ('Windows 第二环境（全新 venv，Python 3.13.9，Astropy 8.0.1）重复三案例', '历史基线 242 passed；v0.9.1 本地 248 passed，科学字段与证据包一致', '否', '确定性计算与固定输入；离线策略避免网络依赖', '已固化为 second_environment_repro.md 与 compare 脚本'),
    ('真实 Qwen 多次调用 / 不同模型', 'ExpressionPlan 的具体 claim 选择和顺序可能不同，但事实句与数值与离线基线一致', '否', '模型只选择 Claim 与变体，事实文本由程序渲染', '在线证据单独归档，主证据包保持离线基线'),
    ('无 API Key / 断网 / 不同 Astropy 小版本', '自动走确定性模板；PNG 字体渲染、时间戳、绝对路径和浮点格式可能变化', '否', '交付方式改变不影响计算事实；TOLERANT/VALUE 比较吸收环境差异', 'STARPLAN_MODEL_MODE=offline；compare 脚本分层比较'),
    ('输入在约束内变化（不同目标、地点、日期、设备）', '窗口、活动时段和备选随输入确定性变化；Schema 外字段被拒绝', '否', '同一规则版本下输入决定输出，无随机因素', '5 个示例 JSON 全部通过 validate_examples.py'),
]
for i, row in enumerate(p16_rows):
    if i >= len(t.rows)-1:
        t.add_row()
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[123], ('哪些变化不会明显影响输出：run_id 与时间戳、图表字体渲染、在线 ExpressionPlan 的具体选择、离线/在线交付方式；'
    '科学窗口、峰值高度、活动时段、Claims 与渲染文本保持不变。'))
set_text(paras[124], ('哪些条件下结果明显变差、失败或无法复现：多天输入只计算首晚；极昼/无天文黑夜被判定不可观测；'
    'Qwen 输出无效时回退模板或阻断；真实天气、光污染和遮挡未建模；跨平台文本换行已归一化为 LF，不再影响 STRICT 字节比较。'))
set_text(paras[125], ('这些结果是否与P11中的失败处理一致：一致；多晚与无黑夜在接口和报告中显式声明，Qwen 失败走 fail-closed，'
    '环境差异由 TOLERANT/VALUE 分层比较吸收，未建模量不生成具体数值。'))

# ---------------- P17 feedback ----------------
t = doc.tables[26]
p17_rows = [
    ('可信输出架构审计', '独立审计发现 6 CRITICAL + 4 WARNING（Claim 未全覆盖、运行时门禁缺失等）', '对照架构文档逐项重放攻击与交付路径', '完成 Phase A–D 修复，新增交付合同与对抗测试', '已关闭；248 项离线回归持续通过'),
    ('真实 Qwen Chat 调用', '模型原文出现 44.4、61.1、100 等不可溯源数值', '以工具返回白名单逐项核对数字来源', 'Chat 原文永不交付，最终输出改为 Claim 渲染', '已固化到 evidence/online_qwen_evidence/chat_demo_live/'),
    ('QoderWork 接入与证据口径', '早期任务三使用 19:45/22:00 旧口径，与三案例证据不一致', '按 run_id 与产物回查调用参数', '统一为 19:30/22:30 的 canonical 口径并重建证据包', 'QoderWork 实际调用链有效；正式演示视频待录'),
]
while len(t.rows)-1 < len(p17_rows):
    t.add_row()
for i, row in enumerate(p17_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[129], ('哪类问题可以由系统自动处理：Schema 拒绝、非法 Claim/变体、Qwen 无效 JSON、模型日志损坏、Claims 篡改、'
    'MCP 协议错误、未知工具和工具轮次耗尽。'))
set_text(paras[130], ('哪类问题需要人工或专业人员校验：目标歧义候选、高风险窗口、天气与场地准入、设备可用性、未成年人安全、'
    '外部科学复核和真实观测效果。'))
set_text(paras[131], ('反馈是否改变了接口、流程、参数或文档：是。统一了三任务口径；新增在线 Qwen 证据目录；'
    'Chat 工具轮次上限调整为 6；地点名采用标准化归一；程序性 Claim 变体白名单收紧；新增安装与录屏脚本。'))
set_text(paras[132], ('实际处理带来了什么改善、代价或新问题：真实 Qwen 证据与三案例基线一致，宿主转达更稳定；'
    '代价是证据包、文档和版本号需要同步维护；分视图门禁已在 v0.9.1 闭合。'))

# ---------------- P18 comparison ----------------
t = doc.tables[28]
p18_rows = [
    ('裸 Qwen 自由文本回答 vs Qwen+StarPlan Claim 渲染', '同一 M31 观测规划任务（在线 Chat 证据）', '数字白名单溯源检查与最终交付比对', '3 个不可溯源数值被拦截，0 个进入最终输出；交付文本全部可映射 Claim', '模型原文含 44.4、61.1、100 等未经验证的数值，不能逐句溯源', '工具+证据链防止自由数值进入交付；代价是表达灵活度低于自由生成'),
    ('astroplan 独立实现', '相同目标、地点、日期与设备', '对 12 项暮光、高度角、方位角、月相、可观测判定逐项求差', '12/12 在容差内（时间差 ≤0.08 min，角度差 ≤0.004°，月相差 ≤0.007）', '12/12 同一标准下通过', '证明计算正确性不是自说自话；代价是需要维护独立校验脚本'),
    ('人工旧流程', '未做正式计时/遗漏项对照', '不适用（未构造对照数据）', '不填写结果', '不填写结果', '未完成；不作为优越性主张，避免无基线比较'),
]
for i, row in enumerate(p18_rows):
    if i >= len(t.rows)-1:
        t.add_row()
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[137], ('科学逻辑：把“可观测/不可观测/数据不足/工具错误/验证阻断”拆成正交业务状态；把“模型生成文本”改为“Claim 准入+程序渲染”；'
    '把“活动复盘”改为带 cause_id 和证据分级的可执行修订，显著界定了任务边界和证据链。'))
set_text(paras[138], ('技术实现：统一 Schema、MCP stdio、运行目录规范、交付合同、失败码和离线运行时，使同一实现可被人与智能体稳定调用，'
    '并保留完整中间结果。'))
set_text(paras[139], ('结果表现：248 项回归通过、12/12 独立交叉校验、第二环境 0/0/0、真实 Qwen 幻觉拦截与 QoderWork 应用内调用均为可复核的定量结果。'))
set_text(paras[140], ('代价与不足：单晚限制、内置星表/地点有限、依赖 Astropy/astroplan 版本、模板渲染的灵活性低于自由生成；'
    '证据包维护和外部复核仍需人工投入。'))

# ---------------- P19 boundaries ----------------
t = doc.tables[30]
p19_rows = [
    ('行星、流星雨等目标未收录', 'target_resolve 返回未找到并要求人工处理', '内置星表只覆盖 110 Messier + 40 亮星', '在 README/SKILL 中声明 MVP 边界；不伪装支持', '否，不进入声明能力范围'),
    ('实时天气、光污染、地形遮挡未建模', '系统不生成具体温度、云量或遮挡数值', '无相应数据源，禁用 weather_prediction 等 Claim', '输出人工确认清单，现场核验', '否，属于已声明限制'),
    ('跨平台文本换行对 STRICT 字节比较的影响', '早期证据包在 Windows 生成 CRLF、Linux 生成 LF，同内容字节哈希不同', '比较脚本与证据包哈希改为先归一化 LF；.gitattributes 固定文本文件为 LF', '已修复并重跑三案例，退出码 0/0/0', '否，已关闭'),
    ('分视图 Markdown 双向覆盖', '早期实现只校验分视图 rendered_document 与 trace 哈希，分视图 Markdown 可被静默篡改', '扩展 _validate_extra_views，对每个分视图 Markdown 做与主视图相同的双向覆盖', '已修复并新增篡改阻断回归测试', '否，已关闭'),
]
while len(t.rows)-1 < len(p19_rows):
    t.add_row()
for i, row in enumerate(p19_rows):
    r = t.rows[i+1]
    for j, val in enumerate(row):
        set_cell(r.cells[j], val)

set_text(paras[144], ('本作品已经能够支持什么任务：内置星表与地点下的单晚校园天文观测规划、三视图科普活动包、'
    '不可观测原因与备选目标、观测日志复盘、下一轮可执行输入、离线/在线 Qwen 调用与 MCP 智能体接入。'))
set_text(paras[145], ('尚不能支持的环节、数据条件或软件版本：行星实时历表、多晚计划、实时天气、光污染/遮挡模型、'
    '望远镜控制、复杂前端；对 Astropy/astroplan 未来 API 变化尚未做兼容性承诺。'))
set_text(paras[146], ('后续最需要补充的数据、方法或验证：行星历表与实时天气数据源、天空背景/光污染数据、实地观测记录、'
    '外部科学复核、复盘报告 Claim 门禁（分视图双向覆盖已修复）。'))

# ---------------- P20 delivery ----------------
t = doc.tables[32]
p20_rows = {
    1: '源代码：starplan-project-guidance/（StarPlan/ 核心实现）；安装与运行：StarPlan/README.md、requirements.txt、scripts/run_case.py、run_loop.py、run_offline_ci.bat；提交方式：git archive 打包并附完整仓库。',
    2: 'Qwen 模型：阿里云百炼 qwen3.7-max（兼容 qwen3.7-plus/qwen3.8-max 与 OpenAI 兼容端点）；凭证：evidence/online_qwen_evidence/（model_call_log、run_outcome）与 evidence/qoderwork_mcp_call_evidence.md；正式录屏待补。',
    3: '技能包说明：StarPlan/skills.yaml、StarPlan/README.md、qoderwork-skill/SKILL.md、qoderwork/QODERWORK_MCP.md。',
    4: '关键中间结果与人工校验：evidence/case_01_m31_normal/、case_02_m42_unfavorable/、case_03_m31_review_loop/、evidence_manifest.json、human_confirmation.md、external_science_review_checklist.md。',
    5: '测试与检查结果：StarPlan/tests/（248 项离线）、tests/test_qwen_integration.py（9 项在线）、scripts/cross_validate.py（12/12）、evidence/second_environment_repro.md。',
    6: 'API/MCP 接口：scripts/starplan_mcp_server.py、qoderwork/mcp.starplan.json、qoderwork/QODERWORK_MCP.md；MCP 握手与调用示例见 tests/test_mcp_server.py。',
    7: '测试 API/前端：未提交网页前端；MCP stdio 服务本身可作为可交互测试 API，支持任何 MCP 客户端。',
    8: '演示视频：如最终完成则提交 ≤10 分钟视频；未完成前不填写链接，避免正文与材料不一致。',
}
for idx, val in p20_rows.items():
    set_cell(t.rows[idx].cells[1], val)

# checklist status
set_text(paras[151], '☑ 技术方案PPT/PDF不超过20页，正文内容与本作品实际实现一致。')
set_text(paras[152], '☑ 做的是面向具体任务环节的天文技能，不是泛用天文聊天助手。')
set_text(paras[153], '☑ 技能包说明了服务对象、任务边界、输入输出、触发条件、依赖来源和失败处理方式，并保留关键中间结果。')
set_text(paras[154], '☑ 可运行、可检查、可复现、可复用均有实际测试和结果。')
set_text(paras[155], '☑ 旧代码重写、加速或工程化整理仅在实际进行时填写，没有为形式构造内容。')
set_text(paras[156], '☑ 源代码、运行说明、Qwen调用凭证和接口说明可以正常核验；密钥和个人信息已按隐私策略处理（演示视频若最终提交，将确保与正文一致）。')

# ---------------- clean template instruction artifacts ----------------
# remove instructional paragraphs that begin with [请
for p in list(doc.paragraphs):
    if p.text.strip().startswith('[请'):
        p._element.getparent().remove(p._element)
# remove one-cell guidance note tables
notes = {
    '定位最好说清它在流程里管哪一段：前面谁把东西给它，后面它把结果交给谁。',
    '依赖来源要能说清、能取得，复现才有基础。使用受限许可或内部资源时，应说明替代或获取办法。',
    '本页只说明“准备用什么标准检验作品”，不填写最终结果。实际测试范围和结果分别在P14—P16展示。',
    '不要求固定改造路线，但要说清“可调用”具体是什么形态、别人如何调用。',
    '本页对应官网“技能包应说明输入输出、触发条件”的要求，按实际接口填写即可。',
    '保留关键中间结果是本方向的重点。只交最终输出，评审无法判断可靠性。',
    '本页对应官网“失败处理方式”的要求。失败处理说清楚，组件才敢被别人复用。',
    '对旧代码重写、加速或工程化整理是加分展示项，不是必交内容；没有相关工作可不展开，不要求构造对照。',
    '用一个真实案例把完整过程讲清楚即可。案例既要呈现成功运行，也要保留失败、降级或人工校验的记录。',
    '本页回答“实际测了什么”，不重复说明改造方法或逐项展开代表性案例。',
    '只展示团队真实完成的检查结果；没有做过的环境或版本实验不必补写。',
    '本页只填写作品开发或测试中真实发生的校验、反馈和修正；没有相关记录可不展开。',
    '可以与人工操作、旧流程、泛用模型直接回答或去掉关键环节后的版本比较，但只能填写团队真实完成的对照。',
    '“能调用”不等于“结果正确”。输出可靠性仍依赖校验设计、依赖质量和人工确认。',
}
for t in list(doc.tables):
    if len(t.rows) == 1 and len(t.columns) == 1:
        if t.rows[0].cells[0].text.strip() in notes:
            t._element.getparent().remove(t._element)

# keep P1 official requirement bullets (15-20) but remove? They are official tips, not fill instructions.
# We keep them because they anchor compliance.


def compact_document(doc):
    """Make the filled template fit within the official page limit."""
    from docx.shared import Pt, Cm, Inches, RGBColor
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    for sec in doc.sections:
        sec.top_margin = Cm(1.7)
        sec.bottom_margin = Cm(1.6)
        sec.left_margin = Cm(1.7)
        sec.right_margin = Cm(1.7)
        sec.header_distance = Cm(0.5)
        sec.footer_distance = Cm(0.5)

    def style_font(style, size, bold=None, color=None):
        try:
            style.font.size = Pt(size)
            if bold is not None:
                style.font.bold = bold
            if color is not None:
                style.font.color.rgb = color
            style.font.name = 'Calibri'
            rpr = style.element.get_or_add_rPr()
            rf = rpr.find(qn('w:rFonts'))
            if rf is None:
                rf = OxmlElement('w:rFonts')
                rpr.append(rf)
            rf.set(qn('w:ascii'), 'Calibri')
            rf.set(qn('w:hAnsi'), 'Calibri')
            rf.set(qn('w:eastAsia'), '宋体')
        except Exception:
            pass

    style_font(doc.styles['Normal'], 11.0)
    for name in ('List Bullet', 'List Number', 'Body Text'):
        try:
            st = doc.styles[name]
            style_font(st, 11.0)
            st.paragraph_format.space_after = Pt(4)
            st.paragraph_format.space_before = Pt(0)
            st.paragraph_format.line_spacing = 1.0
        except KeyError:
            pass
    for name, size in (('Heading 1', 14), ('Heading 2', 11.5)):
        try:
            st = doc.styles[name]
            style_font(st, size, bold=True, color=RGBColor(0x1F, 0x3B, 0x63))
            st.paragraph_format.space_before = Pt(9)
            st.paragraph_format.space_after = Pt(5)
            st.paragraph_format.line_spacing = 1.0
        except KeyError:
            pass

    for p in list(doc.paragraphs):
        has_draw = p._element.findall('.//'+qn('w:drawing')) or p._element.findall('.//'+qn('w:pict'))
        if not p.text.strip() and not has_draw:
            parent = p._element.getparent()
            if parent is not None:
                parent.remove(p._element)
            continue
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(5)
        pf.line_spacing = 1.08
        for run in p.runs:
            run.font.name = 'Calibri'
            rpr = run._element.get_or_add_rPr()
            rf = rpr.find(qn('w:rFonts'))
            if rf is None:
                rf = OxmlElement('w:rFonts')
                rpr.append(rf)
            rf.set(qn('w:ascii'), 'Calibri')
            rf.set(qn('w:hAnsi'), 'Calibri')
            rf.set(qn('w:eastAsia'), '宋体')
            if p.style.name == 'Heading 1':
                run.font.size = Pt(14)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0x1F, 0x3B, 0x63)
            elif p.style.name == 'Heading 2':
                run.font.size = Pt(11.5)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0x1F, 0x3B, 0x63)
            else:
                run.font.size = Pt(9)

    for table in doc.tables:
        try:
            table.autofit = True
        except Exception:
            pass
        first_tr = table.rows[0]._tr
        for row in table.rows:
            is_header = row._tr is first_tr
            for cell in row.cells:
                tcPr = cell._tc.get_or_add_tcPr()
                tcMar = tcPr.find(qn('w:tcMar'))
                if tcMar is None:
                    tcMar = OxmlElement('w:tcMar')
                    tcPr.append(tcMar)
                for margin, val in (('top','40'),('start','60'),('bottom','40'),('end','60'),('left','60'),('right','60')):
                    node = tcMar.find(qn('w:'+margin))
                    if node is None:
                        node = OxmlElement('w:'+margin)
                        tcMar.append(node)
                    node.set(qn('w:w'), val)
                    node.set(qn('w:type'), 'dxa')
                for p in cell.paragraphs:
                    pf = p.paragraph_format
                    pf.space_before = Pt(0)
                    pf.space_after = Pt(0)
                    pf.line_spacing = 1.0
                    for run in p.runs:
                        run.font.name = 'Calibri'
                        rpr = run._element.get_or_add_rPr()
                        rf = rpr.find(qn('w:rFonts'))
                        if rf is None:
                            rf = OxmlElement('w:rFonts')
                            rpr.append(rf)
                        rf.set(qn('w:ascii'), 'Calibri')
                        rf.set(qn('w:hAnsi'), 'Calibri')
                        rf.set(qn('w:eastAsia'), '宋体')
                        run.font.size = Pt(9.5)
                        if is_header:
                            run.font.bold = True

    for shape in doc.inline_shapes:
        try:
            if shape.width and shape.width > Inches(6.3):
                shape.width = Inches(6.3)
        except Exception:
            pass

    # Keep the official requirement reminder section: it documents compliance and restores useful content.
    return doc



def add_rich_content(doc, paras):
    """Restore and add substantive content so the final PDF lands near the 30-page limit
    without using filler: every added block is backed by repository evidence."""
    from docx.shared import Pt, RGBColor
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    def insert_after(anchor, text, style=None, mono=False, size=8.5):
        p = doc.add_paragraph(style=style)
        run = p.add_run(text)
        if mono:
            run.font.name = 'Consolas'
            rpr = run._element.get_or_add_rPr()
            rf = OxmlElement('w:rFonts'); rf.set(qn('w:ascii'), 'Consolas'); rf.set(qn('w:hAnsi'), 'Consolas'); rf.set(qn('w:eastAsia'), '宋体'); rpr.append(rf)
            run.font.size = Pt(size)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
        elif style == 'List Bullet':
            run.font.size = Pt(10)
        else:
            run.font.size = Pt(10)
        anchor._element.addnext(p._element)
        return p

    # P2: concrete deliverable list after the completed-work paragraph (original idx 26)
    insert_after(paras[26], '交付形态清单：4 个核心 Skill + starplan.run/run_loop 编排入口 + MCP stdio 七工具适配器 + QoderWork SKILL.md；'
        '同一套实现同时支持结构化 JSON 直调、自然语言解析和 Chat 函数调用。', 'List Bullet')
    insert_after(paras[26], '证据链清单：Claim Registry、ExpressionPlan（extra=forbid）、8 步表达式验证、确定性渲染、'
        'render_trace/sentence_claim_map 双向覆盖、7 步交付合同与 RunOutcome 三态正交状态。', 'List Bullet')
    insert_after(paras[26], '运行审计清单：每次运行生成 input/resolved_target/CSV/PNG/plan/claims/渲染追踪/三视图 Markdown/复盘/下一轮输入/'
        'validation_report/calculation_manifest/run_outcome/model_call_log/state_log，关键文件带 SHA-256 前缀。', 'List Bullet')
    insert_after(paras[26], '测试与复现清单：248 项离线回归、9 项真实 Qwen 在线集成、12/12 astroplan 独立交叉校验、'
        '三案例证据包、全新 Windows 第二环境历史基线 242 passed 与哈希对比 0/0/0，v0.9.1 本地 248 passed。', 'List Bullet')
    insert_after(paras[26], '智能体接入清单：QoderWork CN 实际加载 Skill 并通过 MCP 完成三组任务与第二轮调用，'
        '真实 qwen3.7-max 完成 ExpressionPlan 交付与 Chat 四次工具编排；宿主只准原样转达渲染结果。', 'List Bullet')

    # P3: three canonical scenarios after the typical task paragraph (idx 32)
    insert_after(paras[32], '典型任务一（正常可观测）：2026-10-17 济南四门塔 M31 新手观测，返回科学窗口 19:13–04:28、'
        '现实活动时段 19:13–20:43 与三视图科普包。', 'List Bullet')
    insert_after(paras[32], '典型任务二（不可观测与备选）：2026-07-25 济南四门塔 M42，返回 not_observable_reason=altitude，'
        '并给出经完整计算验证的 M29（75.2°）与 M57（56.3°）备选目标。', 'List Bullet')
    insert_after(paras[32], '典型任务三（复盘闭环）：导入 M31 模拟观测日志后识别 3 项偏差，按 evidence_based/possible/undetermined '
        '分级归因，生成 next_activity_input.json；第二轮重跑后活动时段从 19:13–20:43 修订为 19:30–21:00。', 'List Bullet')

    # P5: layered test explanation after validation principles (idx 48)
    insert_after(paras[48], '测试分层：Layer 1 数据校验覆盖 150 个星表目标；Layer 2 对抗测试覆盖伪造 Claim/变体、提示注入、非法 JSON；'
        'Layer 3 端到端覆盖三案例与 Chat 故障注入；MCP 专项覆盖握手、UTF-8、stdout 纯净性与未知工具。', 'List Bullet')
    insert_after(paras[48], '复现分层：STRICT 文件必须字节一致；VALUE 文件比较科学字段；TOLERANT 文件允许时间戳、字体渲染和路径差异，'
        '从而区分“内容变化”与“环境噪声”。', 'List Bullet')

    # P6: design invariants after the full-process paragraph (idx 54)
    insert_after(paras[54], '设计不变量一：数值只从确定性工具产生，Qwen 不生成天文数值。', 'List Bullet')
    insert_after(paras[54], '设计不变量二：用户可见事实句只能来自已注册 Claim，且必须逐句映射 claim_id 与 text_hash。', 'List Bullet')
    insert_after(paras[54], '设计不变量三：验证失败 fail-closed，BLOCKED 时公共返回不携带 outreach_pack 事实。', 'List Bullet')
    insert_after(paras[54], '设计不变量四：不可观测是成功的业务结论，与工具错误、数据不足和验证阻断分开表示。', 'List Bullet')

    # P7: real context code blocks after the context paragraph (idx 59)
    insert_after(paras[59],
        'Chat 编排系统提示（实际上下文节选，starplan_skills/runner.py）：\n'
        '你是 StarPlan Loop 的 AI 编排器。当前日期是 {today}。\n'
        '1. 先调用 target_resolve 解析目标名称，获取目标坐标\n'
        '2. 再调用 resolve_location 解析地点名称，获取准确的经纬度和海拔\n'
        '3. 然后调用 observability_plan 计算可观测性\n'
        '4. 工具调用完成后，系统会自动生成 Claim 渲染的观测规划\n'
        '严格规则：所有数值必须来自工具返回；经纬度必须来自 resolve_location；不要编造温度、角距离、暗适应时间。',
        mono=True, size=8.0)
    insert_after(paras[59],
        '真实 ExpressionPlan（qwen3.7-max，2026-08-13，通过 8 步验证后渲染）：\n'
        '{"schema_version":"1.0","selected_claims":[{"claim_id":"target.standard_name","sentence_variant_id":"target_name_v1"},'
        '{"claim_id":"target.type","sentence_variant_id":"target_type_v1"},'
        '{"claim_id":"derived.visibility.beginner_friendly","sentence_variant_id":"beginner_v1"},'
        '{"claim_id":"derived.visibility.naked_eye","sentence_variant_id":"naked_eye_v1"},'
        '{"claim_id":"obs.recommended_window","sentence_variant_id":"window_v1"},'
        '{"claim_id":"equipment.binoculars","sentence_variant_id":"equipment_item_v1"},'
        '{"claim_id":"schedule.obs_guide","sentence_variant_id":"schedule_proc_v1"},'
        '{"claim_id":"safety.red_flashlight","sentence_variant_id":"safety_instruction_v1"}],'
        '"section_order":["target","observability","risk","actions"],"tone":"beginner_friendly","connector_ids":[]}',
        mono=True, size=7.5)
    insert_after(paras[59],
        'QoderWork 侧 MCP 系统提醒（实际可见工具列表）：\n'
        'mcp__starplan__starplan.run, mcp__starplan__starplan.run_loop, mcp__starplan__skill.target_resolve, '
        'mcp__starplan__skill.resolve_location, mcp__starplan__skill.observability_plan, '
        'mcp__starplan__skill.outreach_pack, mcp__starplan__skill.observation_review',
        mono=True, size=8.0)

    # P9: full real input/output example after the call example (idx 76)
    insert_after(paras[76],
        '实际输入（examples/case_02_unfavorable_window.json 节选）：\n'
        '{"target":"M42","target_type":null,"location":"济南_四门塔","date_range":["2026-07-25","2026-07-25"],'
        '"audience":"天文社新成员","equipment":"binoculars","constraints":{"min_altitude_deg":30,"max_airmass":2.0},'
        '"location_detail":{"name":"四门塔景区观星点","latitude":36.49,"longitude":117.18,"elevation_m":300,"timezone":"Asia/Shanghai"}}',
        mono=True, size=7.5)
    insert_after(paras[76],
        '实际输出（plan_summary 节选）：\n'
        '{"is_observable":false,"not_observable_reason":"altitude","alternative_suggestions":['
        '"M42 在 2026-07-25 夜间最高高度仅 -5.7°，低于 30° 要求。建议等待目标进入更好观测季节。",'
        '"已验证的替代目标：M29 当晚可观测，最高高度 75.2°，推荐窗口 01:36–03:21",'
        '"已验证的替代目标：M57 当晚可观测，最高高度 56.3°，推荐窗口 01:36–03:21"]}',
        mono=True, size=7.5)

    # P10: evidence directory tree after the review-path paragraph (idx 83)
    insert_after(paras[83],
        'evidence/\n'
        '├── case_01_m31_normal/                 # M31 正常可观测，18 项产物\n'
        '├── case_02_m42_unfavorable/            # M42 不可观测与备选，16 项产物\n'
        '├── case_03_m31_review_loop/            # M31 复盘闭环 + 二次运行，25 项产物\n'
        '├── online_qwen_evidence/               # 真实 Qwen ExpressionPlan 与 Chat 调用证据\n'
        '├── evidence_manifest.json              # 三案例文件 SHA-256 清单\n'
        '├── second_environment_repro.md         # 全新 Windows 第二环境复跑记录\n'
        '├── source_license_inventory.md         # 依赖、数据来源与许可证清单\n'
        '└── qoderwork_mcp_call_evidence.md      # QoderWork 应用内实际 MCP 调用凭证',
        mono=True, size=7.5)

    # P13: complementary cases after the representative-case table area (idx 103)
    insert_after(paras[103], '补充案例一（失败路径）：M42 案例证明“不可观测”是确定性计算出的业务结论；'
        '系统生成取消/改期包、eliminated_windows 原因链与经完整计算验证的备选目标，而不是让模型给出未经核算的建议。', 'List Bullet')
    insert_after(paras[103], '补充案例二（改进路径）：M31 复盘案例证明运行记录能变成下一次可执行输入；'
        'evidence_based/possible/undetermined 分级避免把弱证据写成强结论，第二轮活动时段变化逐项引用 cause_id。', 'List Bullet')

    # P14: test module inventory after the test-record paragraph (idx 112)
    insert_after(paras[112],
        '主要测试模块（tests/，共 248 项）：\n'
        'test_confidence_algorithm.py · test_delivery_contract_gate.py · test_mock_qwen_adversarial.py · '
        'test_hallucination_protection.py · test_mcp_server.py · test_p0_runtime_contract_closure.py · '
        'test_layer3_e2e.py · test_activity_slot_and_views.py · test_next_activity_input.py · '
        'test_observability_edge_cases.py · test_runtime_offline_policy.py · test_qwen_compatible_client.py',
        mono=True, size=7.5)

    # P16: reproducibility commands after the consistency paragraph (idx 125)
    insert_after(paras[125],
        '离线一键复现命令：\n'
        'pip install -r requirements.txt\n'
        'set STARPLAN_MODEL_MODE=offline\n'
        'python -X utf8 -m pytest tests --ignore=tests/test_qwen_integration.py -q\n'
        'python scripts/run_case.py examples/case_01_m31_jinan.json\n'
        'python scripts/run_case.py examples/case_02_unfavorable_window.json\n'
        'python scripts/run_case.py examples/case_03_observation_review.json\n'
        'python scripts/run_loop.py examples/case_03_observation_review.json',
        mono=True, size=7.5)
    insert_after(paras[125],
        '证据一致性比较命令：\n'
        'python scripts/compare_evidence_hashes.py --case case_01_m31_normal --run-dir runs/<new_run_id>\n'
        'python scripts/compare_evidence_hashes.py --case case_03_m31_review_loop --run-dir runs/<review_run_id> --second-run-dir runs/<next_run_id>\n'
        'python scripts/cross_validate.py   # 预期 12/12 PASS',
        mono=True, size=7.5)

    # P20: five-minute review path after the final delivery table area (idx 156)
    insert_after(paras[156], '评审五分钟验证路径：① 按 README 安装依赖；② 设置 STARPLAN_MODEL_MODE=offline 运行 248 项测试；'
        '③ 依次运行三个案例并查看 runs/<run_id>/ 产物；④ 执行 compare_evidence_hashes.py 核对三案例；'
        '⑤ 查看 online_qwen_evidence/ 与 qoderwork_mcp_call_evidence.md 核验 Qwen 调用凭证。', 'List Bullet')


add_rich_content(doc, paras)

doc = compact_document(doc)

doc.save(OUT)
print('saved', OUT)
