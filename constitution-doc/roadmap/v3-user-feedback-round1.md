# v3 — 用户反馈第一轮

## Charter

落实 Sourcing 业务方对提交表单、待办与导出的反馈：9 条口头反馈（2026-09-24 收到）加反馈 PPT《Feedback Sourcing Committee Cockpit_10.09.2026》（文字版存 `~/backups/sourcing-cockpit/feedback-deck-2026-09-10.md`）：简化表单、欧元金额、多区域、议程/纪要 Excel、演示文件上传、待办录入权限、商务字段与门槛、登记截止时间、待办分类。2026-09-24 反馈人答复后，Phase-6 改走个人账号路径（公司邮箱自注册 + 角色），不再排除；不含 SSO（升级路径保留）；SupplyOn 集成（PPT 第 7、8、11 页，用户先去问 IT 有无接口再定）；统计报表与迟定点标记（PPT 第 9、10 页，反馈人自注"仍由 PFS / Sourcing 看板跟踪"）；待办关闭附件与 approve / reject 按钮（PPT 第 4、11 页）已排入 Phase-14。

## Acceptance

- 提交页 Project 可自由输入（如 MBEAL），并提示已用过的项目名；空项目名在前后端都被拒绝（422）。
- Family Case 选 Yes 且 Alignment 选 Yes 即可提交，不再出现证据链接字段；Alignment 选 No 仍被拒绝。
- 待办编辑与手动提醒只填收件邮箱、抄送、通道，不再有 "Reminder to (name)"；未填邮箱的未关闭待办不能保存；系统不再按姓名猜测邮箱。
- 提交时填写的 Case Comments 出现在案例详情、审批页、CSV 与议程导出中。
- 提交页填写 Pc Price CQA、Supplier Price (landed)、Tooling CQA、Supplier Tooling Cost 与 Tooling Payment 后才能提交；Lifetime Spend 折算超过 3 Mio EUR 而 BPG 不可用、或 Level 2 案例 FRA 不可用，前后端都拒绝（422）；可选字段留空可提交，填了就出现在审批页、案例详情与 CSV。
- 管理员设置登记截止（会前第几天、几点、时区；Phase-44 起在提交页的截止卡上点 Edit）后，提交页的可选会议日期随之变化；截止后提交本周日期被服务端拒绝，勾选例外并填理由则接受并在审批页标出。
- 待办编辑只提供八个固定分类（CQA / Volume / Technical / Timing / Supplier strategy / BPG / Saving / Further VAVE），Follow-ups 页可按分类筛选；旧任务上的自由标签仍显示。
- 汇率卡片按财务 OP 记法录入（1 EUR = X 外币），提交按除法折算；旧美元案例一次性换算成欧元并保留原美元金额。
- 页面、导出文件名与标题、案例周号统一为 ISO 周（KW）；2026-09-30 显示 2026-KW40。
- 提交时可上传 PPT / PDF / Excel / Word（单个 ≤ 100 MB）到 SharePoint 文档库；案例详情列出文件，所有人可下载。
- 用公司邮箱自注册账号；新账号默认普通用户，Sourcing 管理员在页面上提升为 NPI 经理或管理员；NPI 经理能审批、编辑、删除案例和发提醒，不能改系统设置和账号；共享管理员口令下线。
- 问题 4（2026-09-24 答复）：Excel 导出与驾驶舱在线查看同时保留——议程 / 纪要按 MM 模板导出（Phase-4），大家也可直接打开驾驶舱链接看登记与议程。
- 问题 7（2026-09-24 答复）：登记截止用默认值——会前周一 23:59、服务器时区；管理员仍可调整（Phase-8；Phase-44 起在提交页的截止卡上）。

- 领导反馈（2026-10-12）：新案例按"年份 + 周"从 1 号编起，删除或改走案例后该周补成连续号；截止后只有 Sourcing admin 能补登记进本周（普通用户与 Manager 看不到例外选项、服务端拒绝且不提例外）；编辑页一键从 Committee Discussion 列出编号任务（负责人、日期能识别的先填好），勾选后加入待办，邮箱由人填；详情页纪要保留换行。

- 同事反馈（2026-10-20）：提交页与编辑页的零件号按表格一行一个零件号录入，列顺序与委员会周会 Excel 一致；从委员会 Excel 连同表头复制多行粘贴进表格，零件行字段自动对上，其他列被跳过；价格格子里的单位与第二种货币被去掉，`0,0865` 解析为 0.0865，`39,157` 这类有歧义的值和 `tbd` 标红不入库，零件号的前导零保留；Tab / Enter 可以在格子之间移动；Project / Sourcing Type / Recommended Supplier 能一键填到所有行；缺项与重复零件号在对应格子上标红。

- 领导反馈（2026-09-29）：提交页 Peak Year Spend / Lifetime Spend 只在案例级各填一个 bundle 金额（必填、须大于 0），零件行不再填；Project / Sourcing Type / Recommended Supplier 按零件行填写，案例级显示去重汇总；议程 / 纪要 Excel 的 Type / Project / Supplier 列按零件行、Peak Year Spend / LT Spend 列按案例合并；上传的演示文件在系统里改名为 `YYYY.MM.DD 项目 零件描述 零件号, 供应商.ext`，原文件名保留可见；角色 "NPI manager" 页面上显示为 "Manager"。

- 领导反馈（2026-10-28～29）：纪要开头带 Excel 单引号（`'1.`）时编辑页仍能识别出编号任务；登记页 BPG 选 No 时只有换算后超过 3 Mio EUR 才出红字；案例编辑页能从规范清单改 Commodity，Cluster 跟着变，手改的以后词表更新不会被覆盖；案例详情显示登记时的 Family Case / CCB 答案（Excel 导入的显示 "—"）；Level 4 案例不放演示文稿也能记录 Approved。

- 领导反馈（2026-10-29，待办版式）：案例详情页的 Follow-up Tasks 一行一条（任务加粗、负责人、截止日、状态），按纪要编号顺序；收起时不显示邮箱，点一行才展开收件人、备注和反馈审批；7、8 条待办一屏看得完，手机上不用左右滑。
- 领导反馈（2026-10-29，Pending 案例的待办）：上过会但批准前还有待办的案例保持 Pending 也能保存待办；这些待办和其他待办一样进 Follow-ups、驾驶舱统计、提醒和纪要 Excel；Pending 案例的待办全关不算结案、不要求 Final PPT。
- Teams 评论（2026-11-02 收到截图）：Follow-ups 顶部的 "N overdue" / "N feedback to approve" 可点，Database 只列这些待办所在的案例（Follow-ups 的筛选一起带过去），点进案例对应待办自动展开；Follow-ups 页不再有 "Reminders sent automatically" 日志表，日志也不再下发给浏览器；Dashboard 不再有汇率与登记截止卡，Sourcing admin 在提交页这两张卡上点 Edit 修改，保存不丢正在填的登记。
- 用户 2026-11-03（BU Sourcing Meeting 门槛幻灯片）：Decision Level 按 bundle Lifetime Spend 换算成欧元自动定——≥ €1,500,000 为 Level 2、€750,000 至不到 €1,500,000 为 Level 3、不到 €750,000 为 Level 4；登记页不能手选，FRA 要求跟着算出的级别；编辑页改了金额级别跟着变，只有 Sourcing admin 能手选别的级别，级别与门槛对不上时页面提示；已有案例不动。
- 领导反馈（2026-11-20，截图转述）：Follow-ups 页能按地区（AP / EU / NA / CLS，按所属案例的 Region）和截止日（No due date / Past due date；按日历周 Due this week / Due next week；按从今天起的天数 Due in 7 days / Due in 8–14 days）筛选；Manager 在 Follow-ups 页与案例详情页的 Due 格子里直接改截止日；关最后一条待办（结案）时贴链接或上传文件（会议纪要、Outlook 邮件等）都行，被批准的反馈本身带附件也算。
- 用户 2026-11-11（Dashboard 截图）：Dashboard 的 Action Status 下面单独列出 Saving related / BPG related / CQA related 三个数字（所选年份或周里还没关闭的待办，按现有自动分类），有超期的标红并写出几条；点一个数字到 Follow-ups 页，只看该分类未关闭的待办。
- 领导反馈（2026-11-23，Teams 截图）：登记页有 "save" 按钮——填到一半要去开会，已填的内容不丢、不用从头再填。用户同日定：草稿只存在用户自己的浏览器里，不存服务器（"存储在服务器上一般是不允许的"）。
- 领导反馈（2026-11-23，同一组截图）：上过会的案例能一键重新登记（"Bring back to review"），不用重填全部登记信息、只改价格或供应商，待办不丢；一个多零件号案例能拆开——例如 8 个零件号里 EU 的 6 个先批并挂待办，NA 的 2 个留 Pending 等更新再决定。

## Phase-1: 表单简化（反馈第一批）

Status: `closed`

Description: 反馈 #3 项目名自由输入、#4 去掉 Family Alignment 证据、#6 Case Comments 进入导出、#8 提醒收件人字段简化并停止猜测邮箱。2026-09-24 验证：143 项 pytest（新增：项目必填、Alignment 完成即可登记且不存证据、不按姓名猜邮箱）、21 项前端回归（新增 1 项）、16 项滚动回归、Ruff 通过；隔离实例（临时库）端到端走通提交 → 审批 → 编辑待办（缺邮箱被拦、补填后保存）→ Follow-ups 显示与手动提醒面板 → 议程 .xls 与 CSV 含 Case Comments 列。旧记录里已有的证据链接仍在审批页显示。

Spec: non-spec

## Phase-2: 欧元金额与汇率折算

Status: `closed`

Description: 反馈 #1。采购员按本币（CNY / USD / EUR）填写，按管理员维护的汇率折算为欧元，保存原币、欧元与所用汇率。已完成机制：Dashboard 汇率卡片（管理员维护口径与 USD/CNY 汇率，Decimal 精确保存）；提交时逐行折算、整欧元四舍五入，记录保存原币金额与汇率快照；改汇率只影响新提交；编辑按原币填写、沿用提交时汇率；旧数据（无币种信息）保持美元显示。2026-09-24 反馈人答复：用财务 OP 汇率表，随时可改，旧美元案例统一换算成欧元 —— 已在 Phase-12 落地（OP 记法汇率 + `python -m app.migrations usd-to-eur` 换算命令）。2026-09-24 验证：新增 11 项 pytest（折算取整、汇率设置门禁与校验、EUR 默认、缺汇率拦截、USD 折算与汇率快照、改汇率不影响旧记录、编辑沿用原汇率、旧数据不折算）与 1 项前端回归；隔离实例端到端：设汇率 → USD 两零件提交（预览 $278,000 ≈ €255,760，存 €255,760）→ 确认 → 改汇率 0.95 后编辑仍按 0.92 → CSV 含 Spend Currency 列 → 旧案例仍显示美元。

Spec: non-spec

## Phase-3: 多区域

Status: `closed`

Description: 反馈 #2。区域可多选（如 EU + NA），筛选按包含匹配，Dashboard 各区域分别计数。区域存为固定顺序文本 "AP + EU + NA"：旧单区域数据无需迁移，SharePoint 单行文本列原样写入；提交至少选一个区域。2026-09-24 验证：新增 pytest（规范化、非法值、提交到案例全流程）与 1 项前端回归（筛选与计数）；隔离实例端到端：EU + NA 提交 → 确认 → 按 NA 筛选可见 → Dashboard NA/EU 各计一次并显示说明。2026-09-24 反馈人确认：各区域各算一次，保持现状。

Spec: non-spec

## Phase-4: 议程与会议纪要 Excel

Status: `closed`

Description: 反馈 #7。分别导出 Agenda 与 Meeting Minutes 两个真 .xlsx（反馈 PPT 第 9 页确认 MM = Meeting Minutes，并提出另一种做法："只发链接，大家在线看登记与议程"）。已完成底座：后端 `exports.py` 用 openpyxl 生成（新依赖，见 tech-stack），`GET /api/exports/{agenda|minutes}?week=N`；Agenda 一案例一行、含商务字段、不含决议；Minutes 两个工作表——"Minutes" 加决议 / 讨论 / 行动状态 / 待办计数，"Actions" 一待办一行（任务、分类、负责人、到期、状态、提醒邮箱）；Dashboard 周视图两个按钮；以 "=" 开头的文本强制按文本存，Excel 不会当公式。2026-09-24 傍晚反馈人的 MM 模板到了（`KW39 23.09.2026_SBS Sourcing Alignment Committee_MM.xlsx`），版式已按它重做：一个零件一行、案例级单元格跨行合并，列序 # / KW / Meeting Date / Region / Type / Project / Commodity / Parent PF Code / SWAT ID / Part Description / PN / Supplier / Presenter / Decision Level（L2 写法）/ Peak & LT Spend / Currency / Comment /（纪要多 Sourcing Decision、Notes-Task-Resp-Due）/ CQA PC Price / Rec. Supplier Landed / Average & LT Volume / 三个节省额 Excel 公式（沿用模板算法：(推荐价 − CQA) × 产量，负数 = 低于 CQA）/ CQA & Rec. Supplier Tooling / Tooling Payment / BPG / FRA / Late Registration /（纪要多 Action Status），金额写数字带欧元格式；议程蓝表头、纪要绿表头与标签色区分。随之数据模型改动：件价、模具费与新增的年均 / 生命周期产量按零件行填写（提交页与编辑页每行输入，单零件同时放顶层，多零件顶层置 None、详情页按行一张表；CSV 按行用 " | " 拼接）。Database 页新增 "Export Agenda / Export Meeting Minutes" 两个按钮按当前筛选结果导出（`POST /api/exports/{kind}` 传行 id），Export CSV 保留；Dashboard 周视图两个按钮同一版式。周号已在 Phase-13 改为 ISO 周（KW），议程 / 纪要的 KW 列、标题与文件名随之显示 "2026-KW40"。验证：pytest 252（导出 10 项：模板列序与合并、公式文本、迟登记列、按 id 导出与上限、空周；商务 3 项：每行必填、多零件按行存与提升）、前端回归 29（新增 Database 两按钮 POST 当前筛选 id；多零件详情表与编辑预填）、滚动回归 16、ruff；隔离实例真实提交两零件 USD 案例 → 详情按行显示折算价与原币 → 记录决议与待办 → 三种导出读回核对合并区、公式、Notes 列。LibreOffice 在本机启动超时，公式值由 Excel 打开时计算（公式字符串已由测试固定）。2026-09-28 用户对照反馈人原版模板复核后修正：金额列按案例币种带货币符号（`#,##0 [$€-407]`，旧美元案例 `[$$-409]`）、会议日期与到期日写成真日期单元格（yyyy-mm-dd）、Sourcing Decision 按模板文案（Approved / Approved with conditions / Rejected / Pending）、说明行改为 ISO 周；pytest 323。

Spec: non-spec

## Phase-5: Sourcing 演示文件上传

Status: `closed`

Description: 反馈 #5。提交时可选拖拽上传演示文件。2026-09-24 反馈人答复：存 SharePoint 文档库（与建单共用 Graph 凭据；按微软 Selected 权限文档，站点级 write 授权覆盖该站点的文档库，不用另外申请）；格式 PPT / PPTX、PDF、XLS / XLSX、DOC / DOCX；单个 ≤ 100 MB；所有能打开驾驶舱的人可下载。待办关闭附件（PPT 第 4 页）沿用同一存放，本 Phase 不做。实现：`app/files.py`（文件名清洗与类型白名单、流式接收边收边数超 100 MB 即 413、存放、下载、删除）+ `graph.py` 文档库函数（按站点取默认库或 `SC_SP_LIBRARY_NAME`，`SC_SP_FOLDER/<案例号>` 文件夹，createUploadSession 10 MiB 分块、块上不带 Authorization，同名自动改名；下载取 `@microsoft.graph.downloadUrl` 302 跳转，看的人不需要 SharePoint 权限）；SharePoint 未配置时存服务器本地 `data/uploads/`，每个文件记录自己的存放位置。接口：`POST /api/submissions/{subId}/files`（提交响应里的一次性 `uploadKey`，只存哈希、只在待确认期间有效，或管理员）、`POST /api/cases/{rowId}/files` 与 `DELETE /api/cases/{rowId}/files/{fileId}`（管理员；删除时原提交单上的同一条一起去掉）、`GET /api/files/{fileId}`（所有人）；确认登记时文件随提交单进案例；每条记录最多 10 个。前端：提交页 "Sourcing Presentation Files" 拖拽 / 选择区（浏览器先查类型与大小），提交成功后逐个上传并在横幅显示进度与结果（上传失败不影响已提交的登记）；审批页列出文件；案例页 "Sourcing Presentation Files" 卡片（所有人下载，管理员 Add files / Remove）。顺带修掉两处部署老问题（v2 Phase-10 起）：docker-compose 没把 `SC_GRAPH_*` / `SC_SP_*` / Teams ID 传进容器（容器读不到 .env 文件，填了不生效）；代码认的 Teams 配置名与文档的 `SC_TEAMS_TEAM_ID` / `SC_TEAMS_CHANNEL_ID` 不一致——新增测试保证 .env.example 的每一项都传进容器、都被程序读到。另：模具费与摊销总额改为显示 2 位小数（页面与导出，存储仍 4 位）。验证：pytest 299（文件 18 项：文件名清洗与拒绝、本地上传下载、uploadKey 必需且只存哈希、类型 / 空文件 / 超限 / 数量上限且不留临时文件、确认后进案例、确认后 key 失效、案例页加删、删除连提交单一起、编辑不清文件、SharePoint 三块分块的 Content-Range 与无授权头、文件夹已存在走 409、下载 302、上传会话 403 → 502 且不落记录；配置一致性 3 项）、前端回归 31（新增：排队时拒 .exe、提交后带 key 上传、横幅 "1 file attached"、案例页下载链接、管理员删除、非管理员只能下载）、滚动回归 16、ruff、`docker compose config` 通过；隔离实例（演示库副本、本地存放）真实浏览器：提交带 3 MB pptx + pdf → 横幅 "2 files attached" → 审批页列出 → 确认 → 案例页下载字节数一致、文件名正确 → 管理员加 docx、删掉；curl 101 MB 两种方式（声明长度 / 分块流式）都 413 且不留临时文件。SharePoint 真实联调等 IT 凭据。2026-09-28 用户决定：**先按本地存放上线**（方案 1，零 IT 依赖），SharePoint 建单与文档库作为后续可选项，凭据到位后填 .env 即切换。

Spec: non-spec

## Phase-6: 待办录入权限（个人账号）

Status: `closed`

Description: 反馈 #9。2026-09-24 反馈人答复：每人一个账号，用公司邮箱自注册（邮箱 + 自设密码，只允许公司域名）；新账号默认普通用户，由 Sourcing 管理员在页面上提升角色。角色：普通用户（提交、查看）；NPI 经理（另可审批登记、编辑与删除案例、记录决议与待办、发送提醒、管理案例文件；主要职责追踪进度）；Sourcing 管理员（另可改汇率、登记截止、提醒设置，管理账号）。共享管理员口令取消。用户 2026-09-24 决定：zf.com 与 zf-lifetec.com 都允许；首个管理员先用 demo 邮箱（`.env` 的 `SC_BOOTSTRAP_ADMIN_EMAIL` / `SC_BOOTSTRAP_ADMIN_PASSWORD`，启动时没有可用管理员才建）；SMTP 没到位前忘记密码由管理员在 Accounts 页重置为一次性临时密码，本人登录后必须先改。实现：`app/accounts.py`（scrypt 密码哈希、邮箱域名与密码规则 ≥ 10 位、角色 user < npi_manager < admin）；`users` 表；会话只存令牌 SHA-256、7 天过期，请求头 `X-Session-Token`；`/api/auth/register|login|logout|password`、`/api/users`（列表 / 改角色与停用、至少留一个可用管理员 / 重置密码）；登录失败锁定沿用，注册每来源每小时 10 个；提交必须登录且提交人取自账号；审批 / 编辑 / 删除 / 提醒 / 案例文件 = NPI 经理及以上，汇率 / 截止 / 提醒设置 / 账号 / legacy-upload = 管理员，全部服务端强制。前端：右上角账号面板（登录 / 注册 / 改密码 / 菜单，临时密码登录后强制改密码且不能关掉）；提交页未登录显示登录门槛、已登录时姓名 / 邮箱只读取自账号；Accounts 页（仅管理员：角色下拉、停用 / 启用、Reset password 一次性显示临时密码，自己的账号让别的管理员改）；提醒按钮对普通用户显示 "Send reminder: NPI manager"。DEPLOY.md 安全说明、README、.env.example、docker-compose 同步；`SC_ADMIN_PASSWORD` 废弃。验证（2026-09-28）：pytest 312（账号 13 项：哈希与盐、注册规则五种、两个域名与大小写与重复 409、注册限流、角色矩阵、至少留一个管理员、停用踢会话、重置密码强制改、bootstrap 管理员；会话持久化）、前端回归 34（新增：提交页登录门槛与注册后只读提交人、Accounts 页改角色 / 停用 / 重置密码只显示一次、临时密码强制改密码、登录失败 / 取消登录 / 令牌过期改到新接口、存储被禁时令牌留内存且改密码不擦草稿）、滚动回归 16、ruff；隔离实例（演示库副本）真实浏览器：gmail 注册被拒 → zf-lifetec 注册即登录 → 只读提交人提交 SUB → 普通用户审批页无按钮 → 管理员 Accounts 提升 NPI 经理并重置密码（自降级被拒）→ 旧密码失效、临时密码登录被要求改密码且服务端 403 → 改完成为 NPI 经理确认登记、看不到 Accounts 与汇率保存。8062 演示服务已重启到本代码（bootstrap 管理员 admin@zf.com）。

Spec: non-spec

## Phase-14: 待办反馈与关闭审批

Status: `closed`

Description: 反馈 PPT 第 4、11 页。待办关闭现在靠邮件跟进：负责人汇报进展、附上邮件凭证，由 Sourcing admin 或采购经理确认。用户 2026-09-28 批准范围：任何登录用户可对开放待办提交反馈（文字 + 可选附件，附件沿用 Phase-5 存放与 100 MB 限制，类型另加 Outlook 邮件 .msg / .eml）；NPI 经理及以上 approve（待办置 Closed，记录谁、何时、凭哪条反馈；若是最后一条开放待办，须同时给出最终文件链接，与编辑页规则一致）或 reject（必须填进一步要求，待办保持开放）；反馈提交时邮件通知全部 NPI 经理与管理员，approve / reject 结果邮件给待办提醒收件人并抄送反馈人（复用 SMTP / Graph 通道，未配置记 skipped）；案例详情与 Follow-ups 页显示反馈与审批历史。SupplyOn 集成仍等 IT 答复。实现：`app/feedback.py`（反馈记录、approve / reject 规则、两封通知信、收件人）；数据挂在待办上 `feedback[]`（{id, when, by, byEmail, text, files, status pending|approved|rejected, notify, decision{when, by, remark, notify}}），approve 后待办带 `closure{when, by, feedbackId}`；接口 `POST /api/tasks/{id}/feedback`（登录）、`POST …/feedback/{fbId}/files`（反馈人本人或 NPI 经理、待审期间）、`POST …/feedback/{fbId}/decision`（NPI 经理及以上，body decision / remark / finalDocLink）；编辑页保存不会擦掉服务端维护的 feedback / closure；附件白名单 `files.FEEDBACK_EXTENSIONS`，`/api/files/{id}` 同样能下载；通知与审批邮件一样先落库、锁外外发、短事务回填结果。前端：待办下的 "Feedback & closure approval" 区块（案例详情常显；Follow-ups 页每行 "Feedback (n to approve)" 按钮展开），汇报表单（文字 + 文件选择，前端先查类型与大小）、经理的 Approve / Reject 面板（最后一条开放待办时多出最终文件链接栏），Follow-ups 计数行显示 "n feedback to approve"，登出清掉打开的面板。验证（2026-09-28）：pytest 322（新增 10 项：登录 / 空文本 / 未知待办、已关闭待办拒收与通知全部审批人、无审批人记 skipped、附件类型 / 权限 / 待审后禁加 / 下载 / 不留临时文件、approve 关闭待办并邮件负责人抄送反馈人、reject 须备注且待办保持开放、最后一条开放待办要最终链接且被拒的审批不落库、已有最终链接直接关闭、编辑页保存保留反馈与关闭记录、信件文案与收件人）、前端回归 36（新增 2 项：用户汇报 + .exe 拒收 + .msg 上传带令牌 + 待审条目与计数 + 未登录只读；经理拒绝须备注、批准最后一条待办带最终链接、关闭后无汇报入口）、滚动回归 16、ruff；隔离实例（演示库副本）真实浏览器：注册用户在 Follow-ups 页汇报并附 4 KB .msg → 下载字节一致、审批人通知 skipped（无 SMTP）→ 管理员看到 "1 feedback to approve"，不填备注被拦、填后 reject → 再汇报一条 → 批准最后一条开放待办被服务端要求最终链接 → 填链接批准 → 待办 Closed、tracker 消失、案例页显示完整历史与关闭记录，刷新后仍在。截图 `~/backups/sourcing-cockpit/e2e-screenshots-2026-09-28-phase14/`。

Spec: non-spec

## Phase-7: 商务字段与登记门槛

Status: `closed`

Description: 反馈 PPT 第 2、3 页。提交表单新增必填商务字段（Pc Price CQA、Supplier Price landed、Tooling CQA、Supplier Tooling Cost、Tooling Payment Lumpsum / MPC）与两条门槛（Lifetime Spend > 3 Mio EUR 须有 BPG；Level 2 须有 FRA），以及 8 项可选字段（低于 CQA 否则填理由、战略/认可供应商、LTA、FOT / PPAP 交期、摊销总额与件数、USMCA、年产能 / 生命周期产能）。金额沿用 Phase-2 机制：按提交币种填写、按当时汇率折算欧元并保存原币。2026-09-24 用户确认：不单独加 Bundle ID，导出的 "SWAT ID / Bundle ID" 列只写 SWAT ID；导出的 Commodity 列填 Cluster；节省额正负号照模板（正 = 高于 CQA）。仍待定：新字段是否也要写入 SharePoint 列（目前不写）。2026-09-24 验证：新增 15 项 pytest（十进制解析与空值、4 位小数折算、四个必填价格与 Tooling Payment、BPG 按折算后欧元判定且 3 Mio 整不触发、FRA 仅 Level 2、低于 CQA 答 No 须填理由、原币与汇率快照、确认带入案例、编辑按案例汇率重算且不带字段时原值不动）与 1 项前端回归（必填拦截、BPG 提示变红与 No 拦截、FRA、理由栏显隐、载荷字段、详情显示与编辑预填、旧案例说明）；隔离实例端到端：USD 提交 → 审批页显示 €9.66 ($10.50 entered) 与摊销 €0.23/pc → 确认 → 详情 → 编辑件价 20 USD 存 €18.40。

Spec: non-spec

## Phase-8: 登记截止时间与例外登记

Status: `closed`

Description: 反馈 PPT 第 2 页。截止规则改为管理员可配置（会前第几天、几点、时区，默认沿用模板的周一 23:59 服务器时区），服务端强制：截止后提交本周会议日期被拒；提交人可勾选"申请例外"并填理由，登记进入审批队列时带"Late registration"标记，由 Sourcing 管理员确认登记即视为批准例外。截止的星期与时间：2026-09-24 反馈人答复用默认值（周一 23:59、服务器时区）。2026-09-24 验证：新增 12 项 pytest（默认周一 23:59 服务器时区、自定义时区、截止那一分钟仍开放、跨时区比较、截止后 422 且文案带规则、下周仍开放、例外无理由拦截、例外带理由接受并存 deadline、开放期间例外标记忽略、确认带入案例、管理员设置生效并下发、非法值 422）与 1 项前端回归（默认无例外入口、规则文案、勾选后出现已截止的周三、无理由拦截、载荷、审批页标记、Dashboard 卡片保存）；测试时钟冻结在 2026-09-24（conftest），用例不随日历失效。隔离实例端到端：设"会前 6 天 00:01 Asia/Shanghai" → 提交页最早只给 10/07 → 勾例外选 09/30 填理由 → 审批页黄色标记 → 确认后案例详情记录例外。

Spec: non-spec

## Phase-9: 待办固定分类

Status: `closed`

Description: 反馈 PPT 第 4 页。待办的标签改为八个固定分类（CQA / Volume / Technical / Timing / Supplier strategy / BPG / Saving / Further VAVE），编辑页用多选框，Follow-ups 页按分类筛选；旧任务上的自由标签保留显示。服务端不改（tags 仍是文本列表，旧数据无需迁移），`logic.ACTION_CATEGORIES` 只作常量记录。2026-09-24 验证：1 项前端回归（八个多选框 + 旧标签 "Cost (legacy)" 预勾、保存载荷、Follow-ups 筛选列出全部分类并按分类过滤）；隔离实例端到端：记录决议 → 加待办勾 Supplier strategy + Saving → 保存 → Follow-ups 按 Saving 筛出。

Spec: non-spec

## Phase-10: 输入加固与提醒权限

Status: `closed`

Description: 2026-09-23 全方位扫描发现、用户 2026-09-24 说"继续"后落实的两处隐患：手动提醒接口 `POST /api/reminders/manual` 改为管理员专用（真实外发不能匿名调用；Follow-ups 页非管理员只看到 "Send reminder: Admin mode"），请求字段加长度上限（短字段 500、长文本 5000、零件行 50、待办 100、分类 20）。顺带删除前端无人调用的 `kpi()`。2026-09-24 验证：新增 10 项 pytest（各上限的临界值、超限 422 文案可读、匿名提醒 401）与 1 项前端回归；滚动回归里的提醒面板用例改为管理员态。

Spec: non-spec

## Phase-11: 复测修复与 Database 汇报人列

Status: `closed`

Description: 2026-09-24 傍晚全量复测（237 pytest、28 前端回归、16 滚动回归、隔离实例 45 个 API 探针、49 项浏览器端到端）发现的 6 处服务端漏洞，用户批准后修复：提交必须带会议日期且为周三（空日期可绕过登记截止）；未关闭待办无收件邮箱服务端拒绝；案例编辑区域不能为空；案例编辑对明确答 No 的 BPG / FRA / Below CQA 门槛拒绝（留空放行，旧案例仍可编辑）；cc / alwaysCc 加 500 上限；Follow-ups 提醒面板 "simulated" 过期文案改正。顺带：Database 表增加 Presenter 列（用户 2026-09-24 提出；CSV 已有该列）。验证：新增 9 项 pytest（三处抄送上限、会议日期留空与非周三 422、编辑空区域与无邮箱待办 422 且已关闭待办不需邮箱、编辑 BPG / FRA / Below CQA 明确答 No 被拒且留空放行、被拒的编辑不落库、旧案例仍可编辑），pytest 246、ruff、前端回归 28、滚动回归 16 全过。

Spec: non-spec

## Phase-12: OP 记法汇率与旧美元案例换算

Status: `closed`

Description: 反馈人答复问题 1 的落地。汇率卡片改按财务 OP 表的记法录入（1 EUR = X 外币，OP 2025 plan rates 2026：USD 1.17、CNY 8.30），系统内部按除法折算，避免倒数取 6 位小数的误差；一次性迁移脚本把没有 `spendCurrency` 的旧案例（含零件行与提交单）按 USD 汇率换算成欧元，保留原美元金额为 `*Entered` 并记录汇率快照；DEPLOY.md 的 SharePoint 金额列契约同步。实现：汇率表存 `perEur`（接口 `PUT /api/fx-settings` 的请求体同名；没刷新的旧页面仍发 `rates` 时 422 提示刷新，不会把汇率清空；库里早期存的倒数读出时换成 OP 记法取 4 位小数）；折算规则 `logic.Fx`（新记录快照 `fx.perEur` 做除法，v3 早期记录的 `fx.rate` 仍按乘法读）；换算命令 `python -m app.migrations usd-to-eur`（默认只预览，`--apply` 写库，汇率与口径默认取 Dashboard，可用 `--per-eur` / `--basis` 覆盖；放在 `app/` 里以便容器内运行），换算过的记录带 `fx.convertedAt`，编辑页说明汇率来自换算；DEPLOY.md 新增换算步骤。验证：pytest 264（新增：除法折算与取整、两种快照记法、早期汇率表读出换算、旧记法请求被拒且不清表、单零件 / 多零件 / 件价与摊销 / 无 partNumbers 的提交单换算、已是欧元不动、预览不写库、缺汇率退出码 2、按 Dashboard 汇率换算后重跑为零且编辑仍按美元折算）、前端回归 30（新增汇率卡片 OP 记法录入保存与提交页除法预览；换算案例的汇率说明；早期快照照旧显示）、滚动回归 16、ruff；隔离实例（演示库副本）：旧记法 PUT 422 → 录入 1.17 / 8.30 → 预览 59 条案例行 + 3 条提交单 → 换算 → 重跑 0 条 → 详情 "€3,589,744 ($4,200,000 entered)"、编辑页按美元预填 → 提交页 $1,170,000 ≈ €1,000,000 → 议程导出 Currency 列为 EUR。演示服务 8062 的库尚未换算，等用户决定。

Spec: non-spec

## Phase-13: 周号改 ISO 周（KW）

Status: `closed`

Description: 反馈人答复问题 3 的落地。前端 `dateToWeekNum` / `weekDate` / `wk` 改 ISO 周算法，标签改 "2026-KW40"；schemas 里的 `meetingWeekNum` 同步；导出文件名与标题随之；一次性迁移把已存案例与提交单的 `weekNum` 按其会议日期重算（没有日期的旧演示数据按 2026 年整体 +1）；跨年周按 ISO 规则归属。实现：前端新增 `isoWeekYear`（会议日期选项按 ISO 周年份标注，如 2025-12-31 → 2026-KW01），`weekDate` 返回该 ISO 周的周三；服务端 `logic.iso_week_of_record`（优先 meetingDateISO，其次 meetingDateLabel，都没有则 +1、上限 53）；迁移在服务启动时自动做一次（`service._migrate_iso_weeks`，kv 标记 `week_numbering`，索引列 week_num 一起改；新库装载演示数据后同样换算），不需要手动命令。已知边界不变：周号不带年份，标签年份跟随当前年（跨年周标签歧义，v2 已评估不做）；"legacy upload" 模拟注入仍落在第 34 周。验证：pytest 278（新增 14 项：五个日期的 ISO 周含 53 周与跨年、KW 标签、记录换算规则、新库演示数据 +1 且重启不再加、旧库启动换算含索引列与提交单、确认登记落在 KW40 且导出文件名 2026-KW40）、前端回归 30（三个时区下会议日期 KW 标签、2026-KW53 / 2027-KW01、`weekDate(40)` = Sep 30）、滚动回归 16、ruff；隔离实例（演示库副本）重启：59 条案例行全部 +1（有日期的 SWAT-9900 按 10/07 算为 KW41），再重启不变；提交单按日期重算；首页 / Database / 周筛选 / Dashboard 周选择 / 提交页 / 详情与时间线均显示 KW；纪要导出文件名 2026-KW41。

Spec: non-spec

## Phase-15: bundle 金额、零件行字段与文件重命名

Status: `closed`

Description: 领导（RB sourcing admin）2026-09-29 看演示后的四条要求，用户同日逐条确认。(1) Peak Year Spend 与 Lifetime Spend 从零件行上移到案例级，各填一个 bundle 金额并改为必填（buyer 不用按单个零件号拆分）；(2) Project、Sourcing Type、Recommended Supplier 下到零件行（一个 bundle 可混不同项目、GCS / New、不同供应商），案例级自动去重汇总，同一零件号按区域定给不同供应商时在供应商栏自由文本写明；(3) 上传的演示文件按领导例子改名 `2026.09.30 MBEAL Spool PNxxx, XLX`（日期 项目 零件描述 零件号, 供应商），bundle 案例项目 / 供应商去重用 "+" 连接、零件取第一个并标 "+N"，原文件名保留可查；(4) 角色 "NPI manager" 显示名改为 "Manager"（内部代号不变，账号无需迁移），采购经理 carrie.wang 用该角色、领导本人用 Sourcing admin，四位区域联系人只是建账号名单，不做按区域指派，CLS 不加区域；FRA 旁批注 "case" 指按案例填，现状已是。旧案例不迁移：案例级金额本来就是各行之和，零件行上的旧金额不再显示；旧多零件案例的 Excel 行级三列回退到案例级值。实现：`SubmissionIn` / `CaseEditIn` 带案例级 `peakYearSpend` / `lifetimeSpend`（编辑不带时原值不动），`PartNumberIn` 带 `project` / `sourcingType` / `recommendedSupplier`（行上留空沿用请求的案例级值，`logic.bundle_rows`），案例级三字段由 `logic.bundle_summary` 去重汇总；`logic.convert_spend` 改为折算 bundle 金额、零件行只折算件价（旧记录换算走 `_convert_legacy_rows`）；`exports.columns` 的 Type / Project / Supplier 改行级（行上没有回退案例级）、Peak Year / LT Spend 改案例级合并；`files.bundle_file_name` 生成文件名（日期取服务器时区 `SC_TIMEZONE` 的当天，上线前把它设成 Europe/Berlin 或 Asia/Shanghai），记录新增 `originalName`，案例页显示 "uploaded as …"，待办反馈附件不改名；`accounts.ROLE_LABELS` 的 npi_manager 显示 "Manager"。前端：提交页零件行带 Project（datalist）/ Sourcing Type / Recommended Supplier，案例级三个字段移除，Aggregate 行改成两个 bundle 金额输入（欧元预览与 BPG 提示跟随），审批页 / 详情页零件表改列，编辑页同样按行 + bundle 金额，CSV 的零件明细列改写项目 / 类型 / 供应商。验证（2026-09-29）：pytest 326（新增 4 项：金额非法值在提交与编辑两处都拒、旧客户端行级金额被忽略不 422、bundle 金额必填且行不带金额、三字段按行 + 汇总 + 留空回退 + 两边都空 422 + 编辑改行汇总跟着变 + 单零件顶层；Excel 三列按行不合并、两金额列合并；文件改名与 originalName、SharePoint 路径用新名；BPG 门槛改读 bundle 金额）、前端回归 37（新增 1 项：两行零件不同项目 / 类型 / 供应商 + 缺 bundle 金额拦截 + 预览与 BPG 提示 + 载荷；详情表与 "uploaded as"；编辑页按行改供应商 / 类型与 bundle 金额的 PUT 载荷）、滚动回归 16、ruff；隔离实例（演示库副本，8063）真实流程：缺金额 422 → 行缺供应商 422 → 美元提交两行 bundle（578,000 / 3,373,000 USD → €494,017 / €2,882,906，行无金额，汇总 "MBEAL, ACR8" / "New, GCS"）→ 上传 `Präsentation1 (final)(2).pptx` 存为 `2026.09.28 MBEAL+ACR8 ECU Housing, WMS R003B136A+1, Ningbo Deke+Kimball (EU) _ Deke (AP).pptx` → 确认 → 案例页再传 PDF 同规则 → 只改决议金额不动、改行供应商汇总变 "Ningbo Deke"、改 bundle 金额按 1.17 重算 → 议程导出行级 Type / Project / Supplier、金额合并只在首行。截图 `~/backups/sourcing-cockpit/e2e-screenshots-2026-09-29-phase15/`，代码包 `after-phase15-20260929.tar.gz`。8062 已重启到 Phase-15 代码。补充（2026-09-29 部署后领导反馈导出币种列是 USD）：演示种子 `seed.json` 一次性换算成欧元（OP 1.17，带 fx 快照），Legacy Excel Upload 生成的演示批次直接标 EUR，新装的库导出不再出现 USD；整库换算的测试改为自己放旧记录。同日部署收尾：仓库新增 `windows-portable/`（免安装 Python 3.12.10 + 同版本 wheel）与 `start.bat`，`SC_PORT` 同时决定 start.bat 端口与 docker-compose 宿主机端口。

Spec: non-spec

## Phase-16: 邮箱免密登录

Status: `closed`

Description: 领导 2026-09-29 试用后不想要密码；用户同日定：只有 Sourcing admin 用密码登录，其他人用公司邮箱注册（只填姓名 + 邮箱）、凭邮箱直接登录，权限仍由管理员在 Accounts 页按人设置。风险已向用户说明（内网里任何人可冒用他人邮箱，Manager 也免密），用户拍板按此做。实现：注册不收密码、账号不存哈希；登录只看邮箱，账号角色为 admin 时要求密码（未带时 401 "Password required."，前端据此展开密码框）；改密码与重置密码只对 admin 账号；提升为 admin 时服务端生成临时密码随响应返回一次并置 mustChangePassword，降级时清除该标记；`public_user` 增加 `hasPassword`。前端：登录面板只有邮箱，密码框按需展开；注册面板去掉密码；账号菜单只有 admin 有 "Change password"；Accounts 页 Reset password 只在 admin 行，提升为 admin 时显示临时密码提示。验证（2026-09-29）：pytest 328（账号用例重写：注册规则、邮箱登录 / 未注册 401、管理员密码规则与登录、提升发临时密码且立即要密码、重置只对 admin、降级回邮箱登录）、前端回归 37（登录面板按需展开密码框、邮箱直登、注册无密码、提升 admin 显示临时密码）、滚动回归 16、ruff。

Spec: non-spec

## Phase-17: 周会 Excel 导入（历史数据）

Status: `closed`

Description: 领导 2026-09-30 试用后反馈首页 "Legacy Excel Upload" 不好用（它只灌随机演示数据），要求做成能导入以往每周会议 Excel、把示例数据全部换成真实历史。用户同日登录 SharePoint 文档库（SBS BU Sourcing Alignment）让我拉取了 2025-09 至 2026-09 的 64 份周文件（本机备份 `~/backups/sourcing-cockpit/sharepoint-weekly-2026-09-30/`），模板一年多来列结构一致。实现：`app/excel_import.py`（表头按去空格标点后的前缀匹配；合并单元格展开并区分"自己的值 / 合并填充"，'#' 有自己值的行是案例起点；零件按行，行上有自己的项目 / 类型 / 供应商就用行的；金额文本 "439K Euro"、"2,5Mio Euro⏎2.7 Mio USD"、"60,000 Euro" 解析成欧元，只有 USD / RMB 时按 Dashboard 汇率折算并记警告；决议文案按关键词归类到四种决议、原文存 `decisionText`；Type / Level / Region 归一；SWAT 格子里 bundle 号做案例号、SWAT 数字号存零件行 `sourcingId`；会议日期与 KW 从文件名取，KW 与日期不一致时取那周的周三；案例带 `source{kind:excel,file,row,importedAt,importedBy}`）；接口 `POST /api/import/excel?name=&commit=&meetingDate=&sourceUrl=`（管理员；请求体为文件字节；commit=false 只预览，commit=true 先删同一年同一周之前导入的再插入）；命令行 `python -m app.migrations import-excel <文件或文件夹>… [--apply] [--source-url]`（文件名猜不出日期时用所在文件夹名）；`/api/legacy-upload` 与 `logic.generate_batch` 随机演示生成器删除；从 Excel 导入的案例编辑时不强求演示文稿链接（`validate_case_edit(imported=True)`）。前端：首页卡片改为导入队列（只有 Sourcing admin 可见）：多选或拖入 .xlsx → 每份先预览（周、案例数、零件行数、警告、会替换几条）→ 缺日期的文件出现日期框 → 勾选后 "Import N selected files" 顺序导入 → 结果条；可选填该周的 SharePoint 文件夹链接作为已决议案例的演示文稿链接；用户 2026-09-30 补充要求"历史文件直接存在系统里、下拉框选"：36 份周文件随程序放在 `app/history/<年>/<KWnn, dd.mm.yyyy>/`，`GET /api/import/library` 列出（含该周是否已导入），`POST /api/import/library {path, commit, sourceUrl}` 按相对路径导入（日期取文件夹名，防目录穿越），首页卡片多了 "Stored weekly files" 下拉框 + Add / "Add all not yet imported"；案例详情显示 "Excel: 决议原文" 与 "Imported from 文件 (row n)"。验证（2026-09-30）：pytest 384（新增 tests/test_excel_import.py 12 组：文件名日期、18 种金额写法、外币折算与读不懂的警告、件价逗号、决议归类、类型 / 级别 / 区域 / ID / 多零件号拆分、样本工作簿 4 个案例 7 行的完整映射、表头变体、接口权限 / 预览不写库 / 提交 / 同周替换 / 手填日期、错误输入 422、导入案例免链接可编辑、命令行按文件夹名取日期与重跑替换）、前端回归 36（去掉 2 条假上传用例，新增 1 条导入队列用例）、滚动回归 16、ruff；真实文件：51 份文件名带日期的全部解析通过，13 份无日期的靠文件夹名。本机 8062 已换成从这批文件导入的真实历史库（每周取一份，优先 MM）。已知边界：Notes 列整段存进 committeeDiscussion，不拆成待办；Commodity 原文存 cluster（领导的代码体系，未映射到三个 Cluster）；"4 < 750k" 这类不是金额的文本记 0 并在预览警告里列出。

Spec: non-spec

## Phase-18: 领导第三轮反馈（年份、术语、文件库、排序、待办分类与职能、行动统计）

Status: `closed`

Description: 领导 2026-10-01 前后在 Teams 里的 13 条反馈（截图 2026-10-08 交我整理），用户同日答复：演示文件也要一个服务器端下拉框、待办分类按领导意思回到自由文本标签、任务负责人加 Function 字段；Open 与 Overdue 的口径保持互斥（待办状态三选一，到期自动 Open → Overdue，三格相加等于总数），由用户转告领导。实现：(1) 周标签 / 周筛选 / 驾驶舱按案例自己的年份（`logic.case_year` / `week_label`，前端 `caseYear` / `caseWeekLabel` / `weekKey`；Database 加 Year 筛选，From / To week 选项带年份；导出与提醒的周标签同样带年）；(2) 术语归一：新模块 `app/commodities.py` 把 Excel 的 Commodity 原文映射到三个固定 Cluster + 规范 Commodity 名（代码族 CH / CH01 / FP / SC / FF / CA / EL / EA + 关键词；Textiles 按模板 CLUSTER_OF 归 Chemical），导入时写 `cluster` / `commodity` / `commodityRaw`，认不出的保留原文并进预览警告；服务启动按 `commodities.VERSION` 自动重算导入案例（kv `commodity_vocabulary`），`python -m app.migrations normalize-clusters [--apply]` 可先看映射表；编辑页 Cluster 放宽为文本（之前 Literal 让导入案例一编辑就 422，正是 2026-10-06 反馈 Excel 里的 "cluster: Input should be …"）；Database 加 Commodity 筛选、Cluster 单元格带 Commodity 副标题，详情页显示 "Commodity … (Excel: 原文)"，驾驶舱多一张 Cases by Commodity；本机 8062 的 142 条历史案例归一后 Chemical 44 / Metal 69 / Electronics 24，剩 MI01（3）、SO02（1）、"Yajun Zhao"（1，Commodity 列里写了人名）待领导定；(3) 服务器演示文件库：`SC_PRESENTATION_LIBRARY_DIR`（默认 `data/presentations/`，可分子文件夹），`GET /api/presentation-library`（Manager 及以上）、`POST /api/cases/{id}/files/from-library {path}`（复制进 uploads / SharePoint 并按案例改名，原件不动，防目录穿越、类型白名单、每案 10 个上限），案例页 "Attach from server" 下拉框按文件夹分组；(4) 首页搜索示例标签删除；(5) Database 13 列表头可点排序（`state.dbSort`，数字 / 文本 / 周键，再点反向，默认仍按周倒序）；(6) 文件列表改 grid 版式：文件名一行、元信息下一行、Remove 靠右（之前 meta 的 nowrap 把文件名挤成一字一行）；(7) 驾驶舱 YTD 改为年份下拉 + Whole year / By Week，周选项只列所选年份，Agenda / Minutes 导出带 `year`，Cluster / Region / Commodity 分布按所选年份；(8) 行动状态三格改数真实待办（已决议案例的 followUps 按各自状态计数，没有待办 = 0），点格子进 Follow-ups 页并带状态 + 年份筛选（Follow-ups 页新增 Status / Year / Function 筛选，默认 Open + Overdue）；(9)(10) 驾驶舱新增 Open / Overdue actions by function 与 by owner 四张图；(12) 待办分类改回自由文本 Tags，分类由 `logic.categorize_task` 按关键词（`CATEGORY_KEYWORDS`，短词整词、长词前缀）与标签同义词（`TAG_SYNONYMS`，含模板旧标签 Cost / Quality / Capacity）判定，保存时写 `categories`，规则随 bootstrap `taskRules` 下发、编辑页实时预览与服务端一致；(13) 待办 `ownerFunction`（编辑页 datalist 建议 `logic.FUNCTIONS`，可自由输入），Follow-ups 页 Owner / Function 列，纪要 Actions 表加 Tags / Function 列。验证（2026-10-08）：pytest 439（新增 tests/test_phase18.py 51 项：词表 19 种写法 + 3 种未知、归一只碰导入 / 非固定 Cluster 的案例且幂等、启动迁移按版本、CLI 预览 / 写回、编辑保留未知 Cluster、关键词分类 9 例、旧记录现算、保存写 categories 与 ownerFunction、周标签按年、Actions 表列、按年导出文件名、文件库列表权限 / 排序 / 缺目录、挂接改名 + 原件不动 + 可挂多案、`..` / 绝对路径 / 非白名单 / 空文件 / 上限、导入接口的归一与警告）、前端回归 39（重写分类用例，新增 3 条：年份标签与筛选与排序与 Commodity；驾驶舱按年 / 真实待办 / 四张图 / 周导出带年 / 点格子进 Follow-ups；案例页文件一行显示 + 文件库挂接 + 普通用户看不到）、滚动回归 16、ruff；本机 8062 真实历史库走查截图 `~/backups/sourcing-cockpit/e2e-screenshots-2026-10-08-phase18/`，演示库换代码前备份 `demo-db-before-phase18-20261008-1045.db`。已知边界：按年视图里同一案例跨年出现时各年各算一次（取该年最后一次登场）；词表改了只重算从 Excel 导入的案例，手工改过 Cluster 的导入案例会被按原文重算；未识别的 Commodity 保持原文显示在 Cluster 里。2026-10-06 反馈 Excel 与 2026-10-08 转来的同事反馈里尚未做的项（见 Charter 之外的待定清单）：提交 / 编辑页一次列出全部缺项、管理员把案例改到当前或过去的周、Tooling payment 加 "No tooling involved"、已上传演示文件即满足 "演示链接" 规则且编辑时也能加文件。

Spec: non-spec

## Phase-19: 同事试用反馈（缺项一次列全、管理员改周、无模具选项、演示文件即满足）

Status: `closed`

Description: 2026-10-06 反馈 Excel 与 2026-10-08 同事邮件，用户同日批准全部四条。(1) 缺项一次列全：服务端 `main._submission_problems`、`logic.commercial_problems`、`logic.case_edit_problems` 收集全部问题，422 的 detail 用换行分隔（只有一条时与原文案完全一致，旧断言不变）；前端提交页与编辑页同样先收集再显示，`problemListHtml` 多条时列成清单（"Please fix these N points…"），服务端返回的多条也拆成清单。(2) 管理员改周：`CaseEditIn.meetingDate`（任意一天，按所在 ISO 周的周三存），`logic.move_case_to_week` 同步 weekNum / meetingYear / 会议日期与标签，换周时案例号排到目标周最后，同周换日只对齐周三；只有 Sourcing admin 能换周（Manager 带同一周日期照常保存，换周 403）；编辑页标题下 "Committee week" 日期框，实时预览 "→ 2026-KW40 · Wed, Sep 30, 2026"，保存后时间线跟着这条记录走。(3) Tooling payment 加 "No tooling involved"（schema、提交页、编辑页、提示文案）。(4) 演示文件即满足：案例上已有上传 / 挂接的演示文件时，"非 Pending 决议须有演示文稿"规则视为满足（服务端 `has_files`，前端同规则，前端也补上了导入案例豁免——之前前端没豁免，正是反馈截图里导入案例存不了的原因）；编辑状态下文件卡片照常显示 Add files / Attach from server / Remove，上传前先把未保存的编辑收进 editBuffer，加文件与改待办、改周一次保存；查看页演示文稿格在只有文件时显示 "📎 n file(s) under Sourcing Presentation Files"。验证（2026-10-08）：pytest 448（新增 tests/test_phase19.py 9 项：提交 7 类缺项同时返回、单条原文案、编辑 4 类问题同时返回、商务问题收集与汇率缺失跳过 BPG、管理员改到 KW41 与 2025-KW51 及同周不动案例号、Manager 换周 403 / 同周 200 / 非法日期 422、改周辅助函数跨年不混、No tooling involved 可提交且非法值 422、上传文件后不填链接即可记录决议并带待办）、前端回归 42（新增 3 条：提交页缺项清单 + 单条原文 + 无模具选项载荷；服务端多条拆清单；编辑页两条问题同列、编辑中上传不丢待办与改周、有文件免链接、改周载荷与页面周标签、Manager 无改周框且载荷不带 meetingDate）、滚动回归 16、ruff；本机 8062 已重启到本代码，截图 `~/backups/sourcing-cockpit/e2e-screenshots-2026-10-08-phase19/`。已知边界：改周只改这条登场记录，同一案例其它周的登场不动；编辑中途上传 / 删除的文件立即生效，取消编辑不会撤回文件。

Spec: non-spec

## Phase-20: 上传区分 Meeting minutes 与 Presentation（演示文件自动对案例）

Status: `closed`

Description: 领导 2026-10-08 要求上传数据时用两个类别的下拉框区分会议文件与演示文件；用户同日给出 SharePoint 周文件夹截图说明：周文件夹（如 "KW15, 08.04.2026"）里 `…MM.xlsx` 是 meeting minutes，`1. 110000034978 SPR8 Tube_34235239A_ NA_CO_L2_Iron Force Huzhou_Tube_Haojie.pdf` 这类是 presentation（开头是该周案例序号、SWAT 号、零件号）。实现：新模块 `app/presentation_match.py`，按 SWAT 数字号 / bundle 号（文件名里 `B_2025_00234`、`B-2025-234` 都认，bundle 零件行上的 SWAT 号也算）/ 案例号原样出现 → 零件号 → 周文件夹 + 文件名开头的案例序号依次匹配，知道周时先在那一周里找，同号多次上会取最近一次；`GET /api/presentation-library` 每份文件带 `match {rowId, swatId, label, by, attached}`；`POST /api/presentation-library/files`（Sourcing admin，从本机上传进库：缺省放进匹配案例所在周文件夹 `KWnn, dd.mm.yyyy`，对不上放 `Unsorted`，同名加 (2)，文件夹名清洗不能跳出库目录）；`POST /api/presentation-library/attach {paths}`（Manager 及以上，批量按匹配挂接，已挂过 / 对不上 / 案例文件已满 / 路径不在库里的跳过并说明原因）。前端：首页卡片改名 "Upload weekly committee data"，分 "1 · Meeting minutes"（原周会 Excel 拖放与 Stored weekly files 下拉框）与 "2 · Presentations"（按周文件夹分组的下拉框，每项显示 "→ 匹配案例" / "✓ attached to …" / "no matching case"；Attach to matched case、Attach all matched not yet attached (n)、Upload presentations…、结果清单）。顺带修了 Phase-18 漏掉的一处年份问题：首页 Recent Committee Activity 只按周号排序，2025-KW51 排在 2026 前面，改为按年 + 周。验证（2026-10-08）：pytest 461（新增 tests/test_phase20.py 13 项：7 种命名的匹配依据、3 种对不上、标签与周文件夹、上传进库的权限 / 按周归档 / Unsorted / 同名不覆盖 / 批量挂接与跳过原因 / 已挂提示 / 文件夹名清洗 / 类型白名单 / 不留临时文件）、前端回归 43（新增 1 条：两类分区、下拉框分组与匹配文字、单个与批量挂接、上传拦 .exe 与提示）、滚动回归 16、ruff；本机 8062 真实历史库：截图里那份 PDF 放进 `data/presentations/KW15, 08.04.2026/` 后自动对到 2026-KW15 Case #1 并批量挂接成功，截图 `~/backups/sourcing-cockpit/e2e-screenshots-2026-10-08-phase20/`。用户 2026-10-08 决定：挂接后的系统文件名日期沿用 Phase-15 规则取上传当天（不改成会议日期）；历史演示 PDF 暂不批量补，之后手动上传；演示文件库只收 PDF / PowerPoint（`files.LIBRARY_EXTENSIONS`，上传进库与下拉框都按它，SharePoint 周文件夹整个复制进来时 MM Excel 与 .msg 不会混进 Presentations），pytest 462、前端回归 43。用户 2026-10-08 验收通过 Phase-15~20。已知边界：文件名里既没有号码也不在周文件夹里的只能在案例页手工挂。

Spec: non-spec

## Phase-21: 案例编号按年份、删除后补号

Status: `awaiting-acceptance`

Description: 领导 2026-10-12 反馈：按 KW42 导出的议程 case 号是 4、5 而不是 1、2，别人会以为漏了案例。原因是确认登记时编号只看周号不看年份（2025-KW42 历史已有 1~3 号，`logic.confirm_submission`）。实现：确认登记按"年份 + 周"编号；`logic.renumber_weeks` 把指定周按原顺序重排成连续号（同号的几行仍同号），删除案例与 Sourcing admin 改周后对原周调用；服务启动一次性迁移 `service._migrate_case_numbers`（kv `case_numbering`），只整理含系统内登记案例的周——全部从 Excel 导入的周保持原件编号（2026-KW39 的周会 Excel 本身没有 6 号），改动逐条以 warning 写进 docker logs。同日修复带斜杠的 SWAT / Bundle ID（如 "B/2026/00198"）删除报 405 Method Not Allowed：前端编码的 %2F 被服务端解码回斜杠，路由匹配不上落到静态文件挂载；删除路由改用 `{swat_id:path}` 并注册在删除附件路由之后。验证（2026-10-13）：pytest 490（新增 tests/test_phase21.py 6 项：按年编号、补号与同号、删除补号并落库、改周补号、启动迁移只跑一次且不动纯导入周；test_excel_import 新增斜杠 ID 删除）、前端回归 44、滚动回归 16、ruff；本机真实库快照起临时实例 8063：admin 补登记 2026-KW42 得 1 号，删除 B/2025/00361 后 KW39 补成 1~5。

Spec: non-spec

## Phase-22: 截止后只有 Sourcing admin 能补登记

Status: `awaiting-acceptance`

Description: 领导 2026-10-12 要求：对外说周一晚上截止，但个别急项目可由 admin 周二补进本周会议；用户同日选定"只有 admin 能补登记"。截止后的 "Request an exception" 选项只对 Sourcing admin 显示（文案注明只有 admin 看得到），普通用户与 Manager 看不到、最早只能选下周三；服务端 `_late_registration` 按角色判断，非 admin 带了例外标记也 422，文案只说已截止、不提例外；admin 补登记仍进审批队列并带 Late registration 标记，presenter 先记成 admin、之后在编辑页改。验证（2026-10-13）：tests/test_registration_cutoff.py 改写 2 项（普通用户 / Manager 带例外被拒且文案不提例外、admin 不勾提示可勾 / 无理由拦截 / 有理由接受）、前端回归新增断言（截止后普通用户与 Manager 无例外入口）；临时实例 8063 实测。

Spec: non-spec

## Phase-23: 从会议纪要自动列出 Action Item

Status: `awaiting-acceptance`

Description: 领导 2026-10-12 要求：Committee Discussion（Excel Notes/Task/Resp./Due Date 列）里的编号任务自动列出来，负责人与日期能识别的先填好，她只补邮箱和具体日期。实现：新模块 `app/action_items.py`（主编号 "1." 按行或挤在一行里都认，只认按顺序出现的编号；子任务行首 a. b. 或行内 1) 2)，至少两条才算，编号记成 6a / 2.1；不带编号的行进上一条备注；负责人取最后一个 "--"，没有就取最后一个 " - "，末尾括号里的说明进备注；截止日期先在负责人段找、再在任务文字里找：dd.mm.yyyy / dd/mm/yy / ISO 照填，KW / CW 取那周周五、月份取月底并在备注提示核对，没写年份的 KW 按案例会议年份推算、跨年往后推）；接口 `POST /api/action-items/extract {text, meetingDateISO}`（Manager 及以上，只出草稿不写库）。前端：详情页纪要 `white-space: pre-wrap` 保留换行（之前挤成一段）；编辑页 Follow-up Tasks 区 "Extract action items from discussion" 用编辑框里的纪要识别 → 勾选面板（已在列表里的默认不勾）→ "Add N selected as follow-up tasks" 加进待办（任务文字带纪要编号，邮箱留空，保存时照常校验）。不按姓名猜邮箱、不猜负责人职能。验证（2026-10-13）：pytest 新增 tests/test_phase23.py 19 项（领导截图两段真实纪要逐条比对、历史纪要的 " - " 写法、无编号、句中数字不拆、8 种日期写法、接口权限与非法日期），前端回归新增 1 条（纪要换行、无编号提示、识别请求带编辑中的文字与会议日期、去重默认不勾、勾选计数、加入后未保存的输入不丢）；36 份历史周会 Excel 的 142 个案例中 71 个识别出 177 条任务，132 条带负责人、21 条带日期（其余是纪要原文没写）；临时实例 8063 截图 `.playwright-mcp/phase23-drafts*.png`。已知边界：一条编号里写了两个 "--负责人" 时只取最后一个，前面的留在任务文字里。

Spec: non-spec

## Phase-24: 邮件与 Teams 通知经 SharePoint 列表 + Power Automate 流发出

Status: `closed`

Description: 2026-10-13 用户要求测试 Teams 与邮件提醒。发现 IT 给的 Entra 应用只有 Sites.Selected（令牌 roles 实测只有这一项），没有 Mail.Send、也没有发 Teams 的权限，SMTP 中继仍等 IT；用户选择用 Power Automate 流代发。公司数据策略在 passivesafety (default) 与 PP-Dev-PU-GR-Amber 都禁用 "When a Teams webhook request is received"（`restricts use of these apis: TeamsWebhookRequestReceived`），改为 SharePoint 列表中转：系统把每条通知写成站点 SCC_PROC_SOURCINGCOMMITTEE 里 `Cockpit Notifications` 列表的一行（列 channel / to / cc / subject / html，内部名与流里的 `triggerBody()?['…']` 对应），流 **Sourcing Cockpit - Notifications**（passivesafety 默认环境，SharePoint "When an item is created" 触发）按 channel 用所有者的 Office 365 Outlook "Send an email (V2)" 或 Teams "Post message in a chat or channel"（Flow bot 私聊收件人）发出。实现：`SC_NOTIFY_LIST_NAME`（docker-compose 同步透传）；`delivery.send_email` 顺序 SMTP → Graph 发信 → 通知列表，`deliver_teams` 顺序 Graph 直发 → 通知列表 → 旧 webhook，5 种邮件通知都覆盖；`graph.queue_notification` / `ensure_notify_list`；命令 `python -m app.migrations notify-list-setup`（应用 write 角色建不了列表，实测 403，列表由有 ManageLists 权限的用户账号建，命令只读核对 / 补列）；说明 `docs/notify-flow-setup.md`。验证（2026-10-13）：pytest 500（新增 tests/test_notify_list.py 10 项：邮件 / Teams 行字段与分号收件人和 HTML 转义、列表 id 缓存、SMTP / Graph 优先级不变、未配置 skipped、400 / 403 / 列表不存在的可读失败、无收件人不发请求、建列表与补列与权限不足）；本机假 SMTP + 假 Teams 端点跑通 6 种通知与接收端宕机场景；真实链路：写入列表后流两次运行均 Succeeded（<1 分钟），用户收到测试邮件与 Teams 消息。安全复核（越权代理：站点里任何有编辑权限的人都能往列表加行，借所有者邮箱发信）后，给触发器加了 Trigger condition，只处理创建者为 SharePoint App（系统应用身份）的行；实测个人账号写的行被跳过、系统写的行正常发出。已知边界：发件人是流的连接所有者（目前 xin.chen.external），交接 xiangwei.chen 用户决定暂缓（加共同所有者会借出用户自己的 Outlook / SharePoint 连接，备选 Send a copy）；Teams 以 Flow bot 发每连接每 5 分钟 25 条；列表行不自动清理；本机 `.env` 故意不开（本机库有真实待办），服务器加 `SC_NOTIFY_LIST_NAME` 即开始以所有者邮箱真实发送。 验收（2026-10-14）：用户在隔离实例（空库、用户为唯一管理员、admin@zf.com 停用）实测示例案例 110000099990 的 4 种通知——登记确认、待办手动提醒（Email + Teams）、新反馈待审批、反馈审批结果——收到 4 封邮件 + 1 条 Teams，用户确认验收通过。仍只留本地、不上 GitHub。

Spec: non-spec

## Phase-25: 只看单周的周筛选与 Agenda 里 L4 排最后

Status: `awaiting-acceptance`

Description: 领导 2026-10-14 反馈：Database 页 From week 选了 2026-KW42、To week 留空时，KW43 的 5 个案例也出现，导出的 Agenda 也带上了它们（原因：To week 留空就是没有上限）；导出 Agenda 时 Level 4 案例只是 for info、不需要会上 review，要一直排在最后。用户同日确认：只改 Agenda（Meeting Minutes 不动）、多周导出时每周各自把 L4 放到该周最后、Database 列表也一样排。实现：Database 页选了 From week 而 To week 为空或更早时，To 自动设成同一周（下拉框里看得见，想看范围再选更晚的 To）；`exports._sorted` 改按"年份 + 周"排（原来只看周号，跨年导出会把 2025-KW42 与 2026-KW42 混在一起），Agenda 传 `l4_last`，每周内 Level 4 排到最后，A2 说明行注明这一点；Meeting Minutes 与 Actions 表顺序不变；Database 表按周排序（默认）时，每周内 L4 不论升降序都在该周最后，其他列排序不受影响。验证（2026-10-14）：pytest 501（test_exports 新增 1 项：多周 + 跨年 L4 排后、纪要顺序不变）、前端回归 45（周筛选只选 From 只看单周、L4 升降序都排后）、滚动回归 16、ruff check；本机库快照起临时实例 8063 实测：只选 From 2026-KW25 时 To 自动为 KW25、只列 KW25 两条；选 KW24~KW30 导出的 Agenda 按周升序、A2 带 L4 说明。本机库没有领导截图里的 2026-KW42 / KW43 数据（在服务器上），部署后请在服务器上按截图再看一遍。

Spec: non-spec

## Phase-26: 导航分组（Case Workflow / Data）与侧边栏

Status: `awaiting-acceptance`

Description: 用户 2026-10-14 提出：Submit Case、Approval、Follow-ups 是同一条流程，归成一个大功能，点进去在侧边显示三个子功能。用户同日选定：左侧侧边栏（窄屏改成内容上方的横向标签）、流程组叫 **Case Workflow**、Database 与 Dashboard 也归成一组（**Insights**）。顶部导航变成 Home / Case Workflow / Insights / Accounts（仅系统管理员）；待审数量同时显示在 Case Workflow 与侧边栏的 Approval 上。与 mission "页面 UI 与模板一比一一致" 的目标有偏离，已向用户说明，mission 是否改写待用户决定。用户同日追加：板块说明要精简，或者收起来、鼠标移上去再显示。实现：`NAV_GROUPS` / `navGroupOf` / `groupLanding`，组按钮 `data-nav-group`、侧边栏条目沿用 `data-nav`；回到某组打开上次看的页，管理员有待审登记时点 Case Workflow 直接到 Approval；案例详情不显示侧边栏、顶部高亮 Insights；侧边栏宽 168px，≤900px 改横向标签，Database 页窗口不到 1440px 也改横向标签（管理员表格多一列 Delete，1280px 带侧边栏会多出 73px 横向滚动，领导要求正常屏幕不出横向滚动条）。说明收进 ⓘ（`infoTip`）：7 个页面标题下的说明（首页标语保留）、首页上传卡片两段说明、Dashboard 导出说明、自动提醒说明，悬停或 Tab 聚焦显示，aria-label 带全文，靠窗口边缘时自动左右平移（`placeInfoPop`）；侧边栏条目说明改为悬停提示（title）。验证（2026-10-14）：前端回归 46（新增导航分组、待审数量、组默认页与记忆、ⓘ 悬停、Database 1280/1500 布局、详情页无侧边栏；其余用例改走 goTo 先点组名）、滚动回归 16（导航拖动 / 滑动 / 取消 3 项改为压窄导航条制造溢出再测，键盘 Tab 改按新顶部按钮）、pytest 501、ruff；本机库快照起临时实例 8063 以管理员在 1440 / 1366 / 1280 / 390 宽截图核对，Database 表格在 1280 起无横向滚动。过程中修了两处布局问题：纵向排列时 `.page` 的 margin:auto 让页面被内容撑宽（加 width:100%）、隐藏的弹框仍占排版宽度（改 display:none）。 用户同日追加：按钮与侧边栏视觉要好看些。实现：按钮统一圆角 7px、细阴影、悬停 / 按下 / 禁用 / 键盘焦点样式，主次 / 危险按钮并排同高（36px）；导出按钮去掉内联样式与 emoji，改 `.btn-tool` + 线条图标（`ICONS`）；顶部导航当前项加短橙线、待审数量改橙色徽章（`.count-badge`，侧边栏共用）；侧边栏 Case Workflow 画成编号节点 + 竖线的流程轨道（提交 → 审批 → 跟进本来就有先后），Insights 节点放图标、不连线；手机横向标签收紧到 390px 放得下三步。复验：前端回归 46、滚动回归 16、pytest 501、ruff，8063 截图核对 1440 / 1500 / 390。 用户同日再追加：字段说明也一样精简、收进 ⓘ。实现：`fieldTip`（小号 ⓘ，放在 <label> 字段名后），提交页、案例编辑页、待办反馈、首页上传、Dashboard、自动提醒、汇率与截止卡片的固定说明共 40 余处收进 ⓘ；长字段名里的括号说明改到 ⓘ（如 "FRA available? (required for Level 2)"、"Parent PF (optional — definition to be clarified)"、证据文件类型）；BPG 提示平时不显示、超 3 Mio EUR 才出现红字；提交按钮上方的蓝框路由说明改成按钮旁一行小字。保留可见：会随状态变化或需要立刻注意的信息（漏填红字、加载中、导入警告、投递结果、当前汇率、案例号提示、权限提示、Last updated、换算案例的 "Enter amounts in …"）。自动提醒说明原文写 "SMTP relay / webhook" 已不符现状，改为不点名渠道。测试：截止规则、地区多计说明的 5 处断言改查 ⓘ 的 aria-label，一处改用缩短后的文字；前端回归 46、滚动回归 16、pytest 501、ruff。 用户同日再追加：不规范的 e.g. 示例会误导，不规范就不要举例。按随系统附带的 36 份周会 Excel（119 个案例）核对真实格式后：Part Number `12345678` → `R004A930`、SWAT Case # `SWAT-10482` → `110000035042` / bundle `B/2026/00132`、Parent PF `PF-1182` → `CH01016`、Part Description 改为 `Anchor Bracket`、快速搜索示例同步；Part Family Code 历史数据里一条都没有、定义待澄清，去掉示例；Recommended Supplier 去掉虚构供应商与自造的多区域写法，只留填写说明；提醒收件邮箱示例用允许的公司域名。保留：Project `MBEAL`（历史数据最常见）、Owner's function（取自固定职能清单）、数字示例与自由文本示例。案例号下方未输入时的长说明收进 ⓘ，输入后的"已在库 / 新案例"状态照常显示。模板演示数据（HAND_CASES）里的 SWAT-10482 等不在界面示例范围内，未改。复验同上。 用户同日再追加：侧边栏再优化。实现：每项下面一行实时状态（`navMeta`：Submit Case 显示最近可登记的会议周与截止时间、Approval 待审数、Follow-ups 进行中 / 逾期数（逾期红字、为 0 的部分不显示）、Database 案例总数、Dashboard 默认年份）；底部收起按钮，收起成 64px 窄条只留编号 / 图标，待审数缩成节点右上角小圆点，悬停提示带名称与状态，偏好存本机浏览器（`sc_nav_collapsed`，读不到默认展开）；横向标签模式不显示状态行与收起按钮；流程连线只连流程项。前端回归 46（导航用例新增状态行、收起 / 展开与记忆）、滚动回归 16、pytest 501、ruff。 用户同日要求把 Insights 改名：组名改为 **Data**（代码里组键 `insights` 一并改为 `data`），复验同上。 用户同日要求删掉顶部快速搜索框（首页与 Database 已有搜索）：去掉输入框、样式与回车跳 Database 的处理，账号按钮靠右；顶栏换两行的门槛从 1100px 降到 980px（管理员在 981px 一行放得下），复验同上。 部署前演练（2026-10-14，用户要求"都测试一遍再部署"）：部署候选 = origin/main + Phase-26（不含 Phase-24），pytest 491、ruff、前端回归 46、滚动回归 16；`graph-check --write-test` 全过；空库实例（SharePoint 文件存储开、无通知）浏览器走完：提交带附件 → 审批 → 单周筛选与 CSV / Agenda / Minutes 导出（L4、欧元、Actions 表）→ 编辑决议 + 待办 + 编辑页上传 / 删除文件 → 反馈带证据 → 审批反馈、案例关闭 → 导入周会 Excel 与重复导入替换 → 演示文件库上传按 SWAT 号匹配并挂到案例 → 注册 / 非公司邮箱拒绝 / 提升 Manager / 停用；三种角色 × 两种宽度逐页无报错、权限正确；重启后数据与 SharePoint 文件下载不变；每个文件都直接向 SharePoint 核对存在 / 删除与字节一致；服务日志无错误。发现（待用户决定，非阻塞）：删除案例不删附件文件（SharePoint 或本地都一样，登记记录仍引用它们）。测试文件夹已从 SharePoint 删除。

Spec: non-spec

## Phase-27: 删除案例时一并删除附件文件

Status: `awaiting-acceptance`

Description: 2026-10-14 部署前演练发现：删除案例只删数据库记录，附件文件（SharePoint 或本地）一直保留。用户同日认为这是问题，要求一起删除。范围：该 SWAT 全部登场行的附件、待办反馈证据、级联置 Deleted 的登记单上的同一批文件记录；仍被其他记录引用的文件不删（如同号新登记还在等审批）；SharePoint 上案例文件夹删空后一并删除。 实现：`logic.iter_attachments` / `case_attachments`（`_find_file` 改用同一个遍历），`delete_case_by_swat` 清空级联登记单的 files；删除接口在提交后、锁外调 `files.remove_case_files`（逐个 `files.remove`，SharePoint 删不掉只记日志；有 SharePoint 文件时再调 `graph.delete_folder_if_empty`），返回 `filesRemoved`；前端删除确认写明 "and its N attached files"（`caseAttachmentCount`，与服务端同口径），删完提示实际删了几个。SharePoint 删除进站点回收站可找回；本地文件直接删除。验证（2026-10-14）：pytest 508（新增 tests/test_phase27.py 7 项：本地三类附件全删与登记单清空、同号待审登记的文件保留、SharePoint 逐个删与空文件夹清理、无附件不碰 SharePoint、空 / 非空 / 不存在文件夹三种情况）、前端回归 46（删除用例加确认文案与提示）、滚动回归 16、ruff；隔离实例连真实 SharePoint：普通删除 3 个文件与文件夹都没了；同号新登记待审时只删旧案例 3 个、新登记的文件与文件夹保留；测试文件夹已删。上线前已删除的案例留下的旧附件不会被自动清理。

Spec: non-spec

## Phase-28: Presenter 可填可改、Agenda / MM 按级别与地区排序、导出按会议命名

Status: `awaiting-acceptance`

Description: 领导 2026-10-15 反馈三件事。一、5 条 L4 案例 Presenter 显示 "EXTERNAL_HU"，应为 Lingqing Hu（Tracy），目前靠手工改导出的 Excel：网上提交的 Presenter 取提交账号注册时填的名字，那个账号名字填成了 EXTERNAL_HU（推测，数据在服务器上未核实）。二、Agenda 和 MM 自动把 L2、L3 排前面（"L2-L3-L4"），不同地区按 AP / EU / NA 排。三、导出文件自动命名成 `KWXX DD.MM.YYYY_SBS Sourcing Alignment Committee_Agenda`（MM 同理），与委员会历史文件一致。用户同日决定：Presenter 三条都做（管理员在案例编辑页改已有案例、Accounts 页可改账号名、提交页加可改的 Presenter 字段，默认本人）；排序推翻 Phase-25 "MM 不动"——Agenda、MM（含 Actions 表）与 Database 按周排序时都按每周内 级别 L2 → L3 → L4 → 未填、地区 AP → EU → NA、案例号排，多区域案例按勾选里最靠前的地区归组；文件名用格式 KWXX DD.MM.YYYY，跨多周导出用 `KW42-KW43 2026_…`。 实现：提交页 Your Email 下加 Presenter（默认本人、可改，ⓘ 说明），`SubmissionIn.presenter`，留空回退到账号名字；审批页上会人不是提交人时显示 "Presenter: …"；Accounts 页名字改成输入框，失焦保存（后端 `UserUpdateIn.name` 原已支持），清空不发请求并恢复原名，改了自己的名字立即生效；`exports._sorted` 改为 年份 + 周 → 级别 → 地区 → 案例号（`LEVEL_ORDER` / `REGION_ORDER` / `_region_rank`），Agenda、MM 与 Actions 表共用，A2 说明行写明顺序；Database 表按周排序同口径（`levelRank` / `regionRank`）；`exports.filename(kind, cases, week=, today=)`：单周 `KW42 14.10.2026_SBS Sourcing Alignment Committee_Agenda.xlsx`（纪要 `_MM`，日期取周内一致的会议日期，否则那周周三）、多周 `KW42-KW45 2026_…`、跨年 `KW52 2025-KW01 2026_…`、按周导出空周按那周命名、Database 空选择用当天日期；`logic._meeting_date` 改为公开的 `meeting_date`。已有的 5 条 L4 案例需管理员在服务器上用案例编辑页的 Presenter 字段手工改正，并在 Accounts 页改正那个账号的名字。验证（2026-10-15）：pytest 518（新增 tests/test_phase28.py 11 项：两种文件的级别 + 地区排序、Actions 表顺序、单周 / 无日期 / 日期不一致 / 多周 / 跨年 / 空选择文件名、导入功能能从文件名认回 KW 与日期、两个导出接口的文件名、Presenter 默认与改名、管理员改账号名后新提交用新名字；Phase-25 的 L4 排序用例由此取代，3 处旧文件名断言改为新格式）、前端回归 46（Database 按周排序改测级别 + 地区、提交 payload 带 Presenter、注册后 Presenter 默认本人、审批页显示 Presenter、Accounts 改名与清空恢复）、滚动回归 16、ruff；空库临时实例 8063（SharePoint / 通知全关）实测：注册 EXTERNAL_HU → 管理员改名 Lingqing Hu → 提交 4 个 KW43 案例 → 确认，导出文件名为 `KW43 21.10.2026_SBS Sourcing Alignment Committee_Agenda.xlsx` / `_MM.xlsx`，两份顺序都是 L2 AP+EU、L2 NA、L3 AP、L4 EU，Presenter 全为 Lingqing Hu；提交页与 Accounts 页截图核对，Accounts 表在 1294px 宽无横向滚动（平板宽度约 820px 时表格卡片内横向滚动，与改前同样处理）。用户同日决定：导出文件的 "#" 列保持案例登记号（排序后同一周可能显示 3、2、1），不按显示顺序重编。上推前全盘实测（2026-10-15，种子库实例 8063，SharePoint 文件真实上传、通知关）：提交带 Presenter → 确认 → 导出顺序与文件名（单周、多周、空周）、Accounts 改名与清空恢复、案例页附件上传与删除、删整个案例连文件与案例文件夹一起从 SharePoint 清掉（Phase-27）、待办 / 手动提醒 / 反馈审批及其门槛，全部符合预期。

Spec: non-spec

## Phase-29: 待办负责人统一显示全名、职能跟着人走、Follow-ups 页直接编辑

Status: `awaiting-acceptance`

Description: 领导 2026-10-16 反馈四件事。一、"Can we add the function for owner?"——用户定：职能跟着人走，同一个负责人填过一次职能，他的其他待办自动带出，改一处全部跟着改。二、"We show email or we show full name. Don't mix"——Dashboard "Open actions by owner" 里人名与邮箱混排；用户定统一显示全名：负责人填的是邮箱时，先用注册账号的名字，没有账号就从邮箱推出名字（`andreas.huber1@…` → Andreas Huber），本来写的是人名照旧；提醒收件邮箱不变。三、Follow-ups 页状态筛选 "All statuses" 与同排 "Year: All" 等写法不一致，看起来像错字，改成 "Status: All"。四、"Can we add the edit functional for all the follow-ups"——Follow-ups 页每条待办可直接编辑，不必进案例编辑页。 实现：新模块 `app/owners.py`——`display_name`（邮箱 → 账号名字，没有账号按邮箱推名字，去掉 `.external` 和尾部数字；占位名 "Sourcing admin" 不用；几个邮箱逐个换；人名照旧）算出的全名存在待办的 `ownerName`，案例保存、单条编辑、注册、改账号名、每次启动时重算（幂等，只写改了的案例）；职能按全名（忽略大小写）归并：保存时职能新填或改过的推到这个人的全部待办（`spread_function`），只换了负责人、职能框没动的换成新负责人已知的职能，一个人只有一种职能时空着的待办自动补上，几条职能互相矛盾的旧数据不猜。页面（Follow-ups 列表与负责人筛选、案例页、Dashboard by owner 两图）、Database CSV、MM 的 Actions 表与纪要合并文字、提醒与反馈邮件里的 "Owner:" 都用全名；提醒收件邮箱不变。新接口 `PUT /api/tasks/{id}`（Manager 及以上，`TaskEditIn`）：门槛与案例编辑页的待办规则一致（开放待办要收件邮箱；关掉最后一条开放待办要案例已有最终文件链接，否则提示去案例页填），合并后按截止日重判 Open / Overdue、重算分类、保留提醒 / 反馈 / 关闭记录，重算案例 actionStatus（`logic._settle_task` 与案例保存共用）。Follow-ups 页每行加 Edit（行下展开与编辑页同样的字段，保存只改这一条，出错时提示在表单里、已填内容不丢；编辑中暂停自动刷新），"Reminders sent automatically" 每条旁也有 Edit（清掉筛选后打开那条；新日志带 `taskId`，旧日志按案例号 + 任务原文找）；编辑表单里改了负责人，职能框自动换成那个人的职能，职能旁 ⓘ 说明"一个人一种职能"；状态筛选 "All statuses" 改为 "Status: All"。`docs/manager-quick-start.md` 补了全名显示与行内编辑。验证（2026-10-16）：pytest 535（新增 tests/test_phase29.py 17 项：邮箱推名字 5 例、账号名优先与占位名、保存后带 ownerName 且收件邮箱不变、注册与改名后更新、导出与提醒文字用全名、补职能只在唯一时、改职能推到全部待办与冲突统一、换负责人取新职能、案例保存跨案例推职能、单条编辑字段 / 重判 Overdue / 保留提醒记录 / 推职能、权限 403 / 404 / 缺邮箱 422 / 无最终链接 422、带最终链接关掉最后一条则案例 Closed、日志带 taskId）、前端回归 47（新增：Status: All、全名显示与筛选、行内编辑发送的请求体、从日志打开被筛掉的待办、改负责人带出职能、缺邮箱前端拦截不丢输入、Dashboard 按全名）、滚动回归 16、ruff；种子库临时实例 8064（通知、SharePoint 全关）实测：接口改 3 条待办后全名与职能按预期推开、缺邮箱 422，页面截图核对 Follow-ups 行内编辑、日志 Edit、Dashboard "Overdue actions by owner" 为 Andreas Huber / Robert Nieczyporuk，1440px 宽无横向滚动。

Spec: non-spec

## Phase-30: 零件号改成表格行录入（像 Excel）

Status: `awaiting-acceptance`

Description: 两位同事反馈（截图 2026-10-20 交我整理）：提交页零件号多的时候不好用，例如 bundle B/2026/00135，原话是 "self registration 的 format 做成表格的模式" 和 "a row input theme (like Excel) can help (also timing wise), when you input that many numbers you can get lost in all the boxes"。现状：每个零件号一张卡片，11 个输入框分两列排，20 个零件号就是 220 个框。用户 2026-10-20 定：列顺序按委员会周会 Excel，编辑页这次一起改，下面 (1)～(6) 都做。列顺序（取自 KW20～KW39 Agenda / MM 表头，只留零件行字段、保持原相对顺序）：Type → Sourcing Type、Project/ Product → Project、Part Description、PN → Part Number、Recommended Supplier (s)、CQA PC PRICE → Pc Price CQA、Rec. Supplier Landed → Supplier Price (landed)、Average Volume、LT volume → Lifetime Volume、CQA Tooling → Tooling CQA、Rec. Supplier Tooling → Supplier Tooling Cost。范围：(1) 提交页零件号部分改成表格，一行一个零件号，列按上面的顺序；表头固定，行号列固定，每行有行尾删除按钮，显示零件号总数；(2) 从 Excel 复制多行多列后粘贴进表格，自动填满对应的行和列，行数不够时自动加行。复制内容带表头行时按表头名对列，委员会 Excel 中间夹着的其他列（Commodity、SWAT ID、Presenter、Spend、Comment、Saving 等）自动跳过；不带表头时按表格列顺序从光标所在格往右填。Type 原文按导入器同一规则归成 New / C/O / GCS（如 "New part"、"Carry over"）；(3) 键盘操作：Tab 往右，Enter 往下，在最后一行按 Enter 加新行；(4) Project / Sourcing Type / Recommended Supplier 列可以一键把一个值填到所有行；(5) 缺项在对应格子上标红并说明是哪一行，零件号重复录入时提示；(6) 案例编辑页的零件号部分同样改成表格，(2)～(5) 在编辑页也能用。注意事项（来自历史 Excel 的真实写法）：价格格子常带单位和第二种货币（`0,0865 Euro/pc` 换行 `0,0952 USD/pc`），粘贴时取与表单币种一致的那一行，认不出的保留原文并标红，不猜；小数点逗号和点号混用（`0,0865`、`0.6709`、`110.273 EUR`、`39,157 Euro`），像 `39,157` 这种既可能是 39.157 也可能是 39157 的值标红请人确认，不自动换算；`tbd` 之类非数字标红；零件号按文本保存（保留前导零）；一个格子里写了多个零件号（KW20 的 `R004H119A, R004H128A, …`）时标红，请人拆成多行（实现时定：拆行会让一行的价格被复制给几个零件号）；不引入表格库，手写表格加粘贴处理（Handsontable 商用收费）。实现（2026-10-20）：前端 `PN_GRID_COLUMNS` 定列与表头别名，`pnGridHtml` / `wirePnGrid` 提交页与编辑页共用，输入框 id 沿用旧卡片命名；`parseGridNumber` / `readNumberText` 读数字：取与表单币种一致的那个值，只有一种分隔符且后面正好三位（`39,157`）时给出两种读法让人点选，产量列只收整数所以 `378.979` 读成 378979，K / Mio、负数、超过 4 位小数（服务端上限）、别的币种都标红；小数位照原样保留（10.50 仍是 10.50）。实现时另定的三点：粘贴时 Type / Project / Supplier 为空的格子沿用上一行（委员会 Excel 里同一 bundle 这几列是合并格，复制出来下面几行是空的）；新加的行先带上一行的这三列；重复零件号只标黄提示、不拦（KW37 里同一零件号按地区分两行是正常写法）。编辑页的零件号卡片编辑时移到两栏上方占满整行；进入编辑时原有数字记为已确认写法，没改过的 1.125 不会被当成歧义拦下。浏览器草稿没有做（提交页本来就不会因后台刷新重绘而丢内容，见回归用例 "Keep this"）。测试：`backend/tests/frontend-regression.mjs` 新增一条（数字读法、委员会表带表头粘贴、点选读法、Enter / Shift+Enter、删行、Fill all、重复提示、缺项标红、编辑页），前端回归 48 条、滚动回归 16 条、pytest 541 条、ruff 全过。另用真实 KW39 文件在隔离的临时服务上走通了粘贴 → 提交 → 审批 → 编辑保存，存库值与表格一致。已知问题（2026-10-20 用户试用时发现，用户定"暂时先这样"）：Excel 里本来是数字、只是格式设了千分位的格子，复制出来是 `277,000`，也被当成两种读法标红要点选——KW39 六行里 8 个红格有 7 个是这种。改进方向：从剪贴板附带的 HTML 副本里取数字格子的原始值（待用用户电脑上的真实 Excel 剪贴板核实格式），只对人手写的文字格子（`39,157 Euro`）继续问；另加"同类歧义一键全部按千分位读"的按钮。

Spec: non-spec

## Phase-31: Case Comments（背景说明）单独一块、登记后可改

Status: `awaiting-acceptance`

Description: 同事 2026-10-22 反馈（聊天截图）："case 的 comment，比如 background info 好像没有找到地方可以 input"，"就是 decision 以外的 background comment，例如 No tooling budget available. CO current supplier Getac. 能不能找个 area"。现状：背景说明存在 `submitterComments`（页面叫 Case Comments），只有提交表单能填；案例详情页只有它不为空时才在 Committee Discussion 下面多一小行；Edit Case 里没有，登记确认后谁都改不了，于是有人把背景写进了 Committee Discussion。用户 2026-10-22 定：提交案例的人也能改（NPI 经理与管理员照常能改）。范围：(1) 案例详情页 Case Comments 单独一张卡片，放在 Committee Discussion 上面，空的时候也显示；(2) 卡片上有 Edit，提交人本人与 NPI 经理 / 管理员可改，单独保存（同文件卡片，不跟 Edit Case 一起保存），记录最后改的人与时间；(3) 用户 2026-10-22 定：案例上不得另存提交人邮箱（公司不允许，信息泄露），是不是本人由服务端现查已确认的登记单，页面只拿到"能不能改"；Excel 导入的案例没有登记单，只有经理 / 管理员能改。 实现（2026-10-22）：`logic.is_case_submitter` 现查登记单（已确认、同一 SWAT 号、案例 `createdDate` = 登记 `submittedAt`、邮箱相同，不区分大小写），案例上不存提交人。新接口 `GET /api/cases/{id}/comments/access` 只回 `{canEdit}`；`PUT /api/cases/{id}/comments`（`CaseCommentsIn`，服务端判本人或 Manager 及以上，否则 403），只改 `submitterComments` 并记 `submitterCommentsEdited = {when, by}`（只记名字，不记邮箱）；Edit Case 保存不动它。前端：经理 / 管理员直接显示编辑按钮，普通用户打开案例时问一次 access（按账号 + 案例行记在内存），答"能"后只换掉这张卡片。页面：详情页 Case Comments 卡片在 Committee Discussion 上方，空时显示 "No comments yet."，有权限的人见 Add / Edit comments，原地编辑、单独保存，显示 "Last edited by …"；Edit Case 打开时也能改，未保存的编辑内容不丢；编辑中暂停每小时刷新。删掉了 Committee Discussion 下面那一小行 "Case Comments (from registration)"；提交页 Case Comments 输入框的提示改为说明背景用途、之后可在案例页改。`docs/manager-quick-start.md` 角色表与 Good to know 补了一条。已有那条写进 Committee Discussion 的 Getac 背景，上线后需管理员手动挪到 Case Comments。验证：pytest 545（新增 tests/test_phase31.py 4 项：提交人可改且案例与修改记录里都没有邮箱、经理可改 / 他人 403 / 未登录 401 / 404 / 超长 422 与 access 接口的回答、Edit Case 保存不冲掉、按登记单认本人的匹配规则）、前端回归 49（新增：空卡片、服务端答"能"后出现 Add 且只问一次、保存请求体与 Last edited、答"不能"无按钮、管理员不问、Edit Case 中改评论不丢编辑内容）、滚动回归 16、ruff；种子库临时实例 8065（通知、SharePoint 全关）以提交人账号实测保存、另一普通账号无编辑按钮，1440px 宽无横向滚动，快照里该案例没有任何邮箱。另发现（Phase-31 之前就有，未改）：快照的登记单列表带提交人邮箱、待办带提醒收件邮箱，未登录也能拿到，待用户决定是否收紧。

Spec: non-spec

## Phase-32: 提醒与通知里的链接可直接点击

Status: `awaiting-acceptance`

Description: 领导 2026-10-22 反馈（截图）："Open Action Case: http://10.13.100.10:8031/#case/110000034978 — Can we show the link which we could click directly?" 现状：通知正文是纯文字转义后换行变 `<br>`，网址没包成超链接，Outlook 不会把内网 IP 地址自动变成链接。用户 2026-10-22 定做。范围：邮件与 Teams 正文里的 http / https 网址都变成可点击的超链接（通知列表 + Power Automate 流这条现用的路，以及 Graph 直发邮件 / 频道消息、SMTP 备用路），文字内容不变；只认 http / https，其余照原样转义。同一张截图的另两条不在本 Phase：发件人显示 "Sourcing Open Action Reminder"（用户 2026-10-22 正在申请公共邮箱，到位后改流）；自动提醒记录 "We can't do anything"（含义待用户向领导确认）。 实现（2026-10-22）：`delivery.text_to_html` 统一把纯文字正文转成 HTML（转义、http / https 网址包成 `<a>`、句末标点不算进网址、换行变 `<br>`）；通知列表、Graph 频道消息共用它，Graph sendMail 正文改为 HTML，SMTP 另附 HTML 版（纯文字版保留）。Power Automate 流不用改。验证：pytest 551（新增 tests/test_delivery_graph.py 6 项：内网地址、句末标点与百分号编码、`&` 转义、非 http 不成链接且其余转义、引号截断、SMTP 带 HTML 版；改了通知列表与 Graph sendMail 两处期望值）、前端回归 49、ruff；2026-10-22 从本机经通知列表 + 流给用户发了一封测试提醒，用户确认 Outlook 里链接可点。服务器 8031 要 pull 新代码后自动提醒里的链接才可点。

Spec: non-spec

## Phase-33: 全项目检查修复（2026-10-23 审计）

Status: `awaiting-acceptance`

Description: 用户 2026-10-23 让另一个工具（Codex）"整体检查一下整个项目有没有需要修复优化的地方"，它修了约 12 类问题、补了测试，检查记录在 `docs/project-audit-2026-10-23.md`；没有提交，只更新了本机 Docker（8000 端口），服务器没动。用户 2026-10-26 定：审查后记成本 Phase 再提交。审查（2026-10-26）：逐行看了代码与文档改动，文档里端口、通知通道顺序等说法与代码一致；36 份历史 Excel 用改动前后两版各解析一遍对比，发现一处回归——金额区间 `1,76 -2,17 M€`（KW12、KW28 同一案例）的连字符被当成负号，Peak Year Spend 从 2,170,000 变成 0 并多一条警告，要修。用户 2026-10-26 定：修这处，并顺手让 Currency 列认 RMB / € / Euro 等写法。

范围（审计改动，详见检查记录）：账号读取、验证与写入放进同一写锁（登录、改密码不再覆盖并发的改名 / 停用 / 重置密码）；登录失败次数在写锁内检查；引导管理员恢复时撤销旧会话；临时密码账号不能给登记单传文件；账号更新显式 `null` 返回 422；确认登记与默认周标签用 ISO 周年（2025-12-31 记为 2026-KW01），文件名里无效周数不再抛异常；Excel 导入负数与非有限数给警告并跳过、裸金额按 Currency 列折算；导出不存在的周返回 422、导出时清掉 XML 不接受的控制字符；Database 搜索只换结果区（光标、输入法、横滚位置保留）；Extract action items 与 Case Comments 保存的慢响应不再冲掉新输入或新页面草稿；注册限流字典清理不活跃来源；测试清空 `SC_NOTIFY_LIST_NAME`；README / DEPLOY / Windows 说明按代码更正（`SC_PORT`、通知通道顺序、WAL 数据库备份）。金额与跨年修复只影响以后的导入与确认，已有记录未重算。

实现（2026-10-26 复核修复）：`excel_import.parse_amount` 先把紧跟在数字后面的连字符（`-` / `−` / `–`）换成区间记号，再把其余的当负号，带单位的区间取紧挨单位的那个数，无单位的 `5-6` 仍读不出、不会并成 56，警告里显示单元格原文；Currency 列按 `UNIT_CURRENCY` 认 RMB / ¥ / € / Euro / $ 等写法。验证：36 份历史 Excel 改动前后逐字段对比完全一致；pytest 611（审计新增 43 项 + 复核新增 17 项：区间写法 4 例、无单位区间 2 例、币种写法 10 例、未知币种 1 例）、前端回归 52、滚动回归 17、ruff 全过。`docs/project-audit-2026-10-23.md` 补了“2026-10-26 复核”一节。

Spec: non-spec

## Phase-34: 登记页 ECM 问题改问 CCB

Status: `awaiting-acceptance`

Description: 用户 2026-10-27 要求（截图）把登记页问题 "Does this case involve an Engineering Change (ECM)?" 改成 "Does this case involve a change management (CCB)?"（原话照用）。改了：登记页这个问题的文字、前端与后端"没答这题"的提示里引用的原句；同日用户定：案例详情里的 "Involves ECM?" 改成 "Involves CCB?"，SharePoint 登记列表 Screening 摘要里的 "ECM:" 改成 "CCB:"（DEPLOY.md 列说明同步）。答案字段 `involvesECM`、后续问题 "Has this case passed CCB2?" 与拦截逻辑不变；`_template.html` 与 `.design/demo` 旧演示快照按约定不动。验证（2026-10-27）：pytest 611（两处测试的查找文字改成新问题；SharePoint 建单测试补断言 Screening 为 "Family case: No; CCB: No"）、前端回归 52、ruff 全过。

Spec: non-spec

## Phase-35: 纪要开头带 Excel 单引号时也能识别编号任务

Status: `awaiting-acceptance`

Description: 用户 2026-10-28 转来截图：Kimball 案例的委员会 Excel Notes 格子开头是 `'1.`（Excel 文本前缀的单引号），编辑页 "Extract action items from discussion" 一条都识别不出来（第 1 条认不出，按顺序认编号的规则让 2～6 也全部落空），案例上只有手动加的 1 条待办。用户 2026-10-29 要求直接改代码。改了：`app/action_items.py` 的主编号规则允许编号前带一个单引号（`'`、`‘`、`’`，复制出来常变成弯引号），单引号算进编号、不留在上一条任务文字里；按行与挤在一行两种写法都适用。只改识别，不改库里的纪要原文（已存的纪要不用迁移，详情页照原文显示）。验证（2026-10-29）：pytest 614（tests/test_phase23.py 新增 1 组 × 3 种引号：领导截图纪要开头加单引号仍识别出 1～6 + 6a～6f 共 12 条、每行都带单引号、挤在一行的纪要）、ruff check 全过；纯后端改动，前端回归未跑。

Spec: non-spec

## Phase-36: 登记页 BPG 红字只在超过 3 Mio EUR 时出现

Status: `awaiting-acceptance`

Description: 北美同事 Patricia 2026-10-28 反馈（领导转来截图）：Bundle Lifetime Spend 312,698 USD、BPG 选 No，页面出红字 "This case cannot be registered: Lifetime Spend above 3 Mio EUR requires an available BPG."。原因是登记页 BPG 选 No 就显示红字、不看金额（提交时的检查是对的，不会真拦）。用户 2026-10-29 要求先改。改了：`bundleLifeOverBpg` / `syncBpgWarning`（index.html），红字只在 BPG = No 且 bundle Lifetime Spend 换算后超过 3 Mio EUR 时显示，改金额、换币种、改 BPG 答案都会重算；BPG 提示行用同一个判断。提交时的前后端检查没动。验证（2026-10-29）：前端回归新增 1 条（1 EUR = 1.17 USD：312,698 USD + No 不出红字；改成 3.6 Mio USD 出、3.4 Mio USD 消失、换成 EUR 3.4 Mio 出、改答 Yes 消失），改前跑过确认失败。

Spec: non-spec

## Phase-37: 案例编辑页可以改 Commodity

Status: `awaiting-acceptance`

Description: 领导 2026-10-28 反馈：旧案例的 Commodity 有错（"SO02"；KW47 19.11.2025 那份周会 Excel 的 Commodity 格子里本来就写成了 "Yajun Zhao"），编辑页没有地方改，只改 Cluster 没用。领导 2026-10-29 答复："案例上有些是错的，需要增加 edit 功能，让 admin 能手动去编辑修改" —— 错值由管理员在编辑页手改，不按推测批量改。改了：`commodities.options()` / `cluster_of()` 规范清单（按 Cluster 分组：Chemical = CH Chemical、CH01 Functional Plastics、Textiles；Metal = SC、FF、CA、Powder Metal；Electronics, EA and Pyro = EL、EA、Pyro），随快照下发 `commodityOptions`；编辑页 Cluster 旁加 Commodity 下拉（Not specified / 清单 / 导入时认不出的原值标 "not in the list"，不改就照存），选了清单里的 Cluster 自动跟着变并锁定；`CaseEditIn.commodity`（None = 旧页面没带，原值不动），`logic.commodity_problem` 拒绝清单外的新值（"Choose the Commodity from the list."），`logic.apply_commodity_edit` 合并 Cluster / Commodity，改动过的标 `commodityEdited`，`service.normalize_commodities` 跳过它；启动时一次性（`commodity_hand_edits`，只在库里词表版本 = 当前 VERSION 时做）给 Phase-37 之前在编辑页改过 Cluster 的导入案例补标记，以后词表升级不会把手改冲掉。权限同 Edit Case（Manager 与 Sourcing admin）。待领导答（不在本 Phase）：规范清单是否完整、登记页要不要加 Commodity 必选。验证（2026-10-29）：pytest 新增 tests/test_phase37.py（清单顺序与自洽、快照下发、选 Commodity 定 Cluster 并标记、清单外拒绝 / 原值保留、旧页面不带不动、词表重算跳过手改、补标记只标与词表不一致的导入案例），前端回归新增 1 条（原值 "Yajun Zhao" 显示 not in the list、选 Pyro / FF 时 Cluster 跟着变并锁定、保存载荷、详情显示 "FF Forging, Forming & Tubes (Excel: Yajun Zhao)"）；本机库副本起临时实例 8063：启动无报错、快照带 10 项清单、补标记 0 条（本机没人手改过）。

Spec: non-spec

## Phase-38: 案例详情页显示 Family Case / CCB 的登记答案

Status: `awaiting-acceptance`

Description: 领导 2026-10-28 反馈 "最新的页面也不显示这些问题了，is it a family case, Does this case involve a change management (CCB)"。登记页一直有这两题；git 历史里案例详情从来没显示过答案，只有 Approval 页显示，确认登记后就哪里都看不到了。用户 2026-10-29 要求先改：详情页按 Phase-31 的规则现查这条登场记录的登记单（`caseRegistration`：同一 SWAT 号、创建时间 = 提交时间，不在案例上另存一份），Case Information 卡片 Decision Level 之后显示 Family Case? / Family Alignment Done? / Involves CCB? / Passed CCB2? 四项（`screeningInfoItems`，文字同 Approval 页）；Excel 导入的案例没有登记单显示 "—"。纯前端改动。待领导确认（不在本 Phase）：说的是不是详情页、要不要进 Database 表格与导出、答案要不要能在编辑页改。验证（2026-10-29）：前端回归新增用例里覆盖（导入案例四项 "—"；同一 SWAT 有两张已确认登记单时取创建时间对得上的那张）；临时实例 8063 截图核对布局（`.playwright-mcp/phase38-detail-screening.png`）。领导 2026-10-29 答："这个需要显示的，因为 family case 就需要 family alignment；避免一个 case 上会了，family team not aware, no alignment before；需要保留"——登记页四问一直在（git 历史从没删过），Family = Yes 且 Alignment = No 本来就拦登记，详情页显示即本 Phase。领导说这话时看的是两条 Excel 导入案例（110000034978、110000032915），36 份历史周 Excel 都没有 Family / CCB 列，导入案例无从显示答案；用户 2026-10-29 定：导入案例把四个 "—" 合成一项 "Family Case? / Involves CCB?: Not recorded — imported from Excel"，写明原因（不在编辑页补填）；没有登记单的非导入案例仍显示四个 "—"。前端回归同步改断言（55 项全过）。要不要进 Database 表格与导出，领导没答。

Spec: non-spec

## Phase-39: Level 4 案例记录决议不强制演示文稿

Status: `awaiting-acceptance`

Description: 领导 2026-10-29："能不能 L4 的 case 不强制要求上传 presentation，不然我们很多 case 就无法点成 approved"（后半句是 2026-10-28 截图里的那句）。规则 1（记录非 Pending 决议必须有演示文稿链接或文件）对 Decision Level = Level 4 的案例不再要求：服务端 `logic.case_edit_problems` 与前端 saveCaseBtn 同一条件（按这次保存的级别判断），编辑页 Sourcing Presentation Link 的星号与说明同步。链接填了仍须是完整网址；全部待办关闭时的 Final PPT 规则不变（没有待办的案例本来就不要求）。验证（2026-10-29）：pytest（Level 2 无演示文稿 422、改 Level 4 后 200；Level 4 填了不完整的链接仍拒绝）、前端回归（在线登记案例 Level 2 记录 Approved 被拦、改 Level 4 可保存）。

Spec: non-spec

## Phase-40: 案例详情页的 Follow-up Tasks 改成表格

Status: `awaiting-acceptance`

Description: 领导 2026-10-29 反馈（截图）："还有这个follow up actions可不可以更突出task, 也表格化一下, 目前的layout一个task就能占满一大版面，要是有7，8个task看起来特别累"，"大部分都是显示邮箱地址去了"。现状：详情页每条待办是一张卡片（Task / Categories / Owner / Tags / Due Date / Status / Reminder to 邮箱 / Notes / 反馈区），一条约占 420px 高。用户 2026-10-29 看了三种原型（精简表格点行展开 / 两行一组全显示 / 按状态分组）后选 A：精简表格、点一行展开。范围：只改详情页查看状态；编辑状态的待办表单、Follow-ups 页不动。

实现（2026-10-29）：`caseTasksTableHtml`（index.html）把详情页待办改成表格，按案例上的顺序（即纪要编号顺序）一行一条：Task（加粗，下面是自动分类标签和反馈小标签："N to approve" 琥珀色、"N update(s)" 灰框）/ Owner（下面一行 Function）/ Due（超期标红）/ Status 徽章 / 行尾展开箭头。收起时不显示任何邮箱。点一行（或用键盘按行尾箭头）展开 `taskDetailHtml`：Reminder to（收件人 · CC · 通道，未关闭又没邮箱的标红）、Tags、Notes，以及原来的反馈与关闭审批区（`feedbackSectionHtml` 原样复用，Report progress / Approve / Reject 都在里面）。可以同时展开几行（`state.taskOpenIds`），每小时刷新后保持；收起一行时，如果里面开着汇报或审批面板就一并关掉，免得一直挡着自动刷新。点到按钮、链接或正在选中文字时不切换。宽度 ≤ 560px 时改为任务占一整行，负责人 / 截止日 / 状态排在下一行，不用左右滑。验证：前端回归 55（新增 1 条：顺序、收起时无邮箱、分类与反馈标签、超期标红、点行展开的收件人 / 抄送 / 标签 / 备注 / 审批按钮、同时展开两行、展开区按钮不收起行、键盘收起后关掉汇报表单且焦点留在箭头上、390px 宽不横滚且截止日在任务下面；改了 2 条旧用例：标签改在展开区里查，经理审批前先点开行）、滚动回归 17、pytest 622、ruff 全过；原型那份 Kimball 模拟数据（8 条待办）在本机临时实例 8063 上看了实物：1440px 宽 8 条加 1 条展开共约 900px（原来一条约 420px），390px 宽无横向滚动（截图 `.playwright-mcp/phase40-detail-tasks.png`、`phase40-detail-tasks-phone.png`）。原型代码与数据库副本已删，三种方案的截图留在 `.playwright-mcp/proto-followups-A/B/C.png`。

Spec: non-spec

## Phase-41: Pending 案例也能加待办

Status: `awaiting-acceptance`

Description: 领导 2026-10-29（截图）："有的case presented了但是暂时还是pending一些action，before we can approve"；"但是case改回pending，我就无法save follow up actions"；"能不能允许pending的case也可以加follow up actions"。用户 2026-10-29 同意方案：去掉规则 0（模板原有：Pending 案例不能带待办），前后端都改；Pending 案例的待办与其他案例一样进驾驶舱统计、自动提醒、纪要 Excel 的 Notes 与 Actions 表，Database 显示行动状态；唯一例外：Pending 案例待办全关不算结案，规则 2（全关须填 Final PPT）不适用，案例照旧 Pending，等记录决议。

实现（2026-10-29）：服务端 `logic.case_edit_problems` 删规则 0；新增 `logic.closing_tasks_closes_case`（Pending 返回 False），规则 2、单条编辑（`task_edit_problems`）、反馈批准关最后一条（`feedback.decide`）三处共用；`actionStatus` 不再对 Pending 强制为 None，一律按待办汇总（没有待办仍是 None）；`run_daily_reminder_check` 不再跳过 Pending 案例（标逾期、发提醒、Open / Overdue 计数）；纪要 Excel（`exports`）Notes 列与 Actions 表列出 Pending 案例的待办，没有待办的 Pending 案例 Action Status 仍留空；删掉没人调用、会清空 Pending 待办的 `normalize_pending_cases`。前端同一套：saveCaseBtn 删规则 0、规则 2 加例外，编辑页 Final PPT 星号与反馈审批面板的 Final PPT 输入框按 `closingTasksClosesCase`；`noActionYet`（Pending 且没有待办）决定行动状态显示 "—"（详情、编辑页、Database 列与排序、CSV）；驾驶舱待办统计 `decidedTasks` 改为 `caseTasks`（含 Pending），说明文字同步；编辑页 Pending 案例的空待办提示改成 "No tasks yet."；删掉没人调用的 `normalizePendingCases`，没在用的前端提醒函数里两处 Pending 跳过一并去掉。

验证（2026-10-29）：pytest 626（新增 tests/test_phase41.py 4 项：Pending 存待办 200、全关不要求 Final PPT、改 Approved 后规则 2 照旧 422；单条编辑与反馈批准关最后一条；提醒与计数；纪要 Notes / Actions）、前端回归 56（新增 1 条：Pending 案例加待办保存、详情 / Database / 驾驶舱显示与计数、全关不要求 Final PPT、改 Approved 被规则 2 拦）、滚动回归 17、ruff。

Spec: non-spec

## Phase-42: Follow-ups 的超期 / 待审反馈数字可点，跳到 Database 只看这些案例

Status: `awaiting-acceptance`

Description: Teams 评论（2026-11-02 收到截图）："I like the summary here for follow-ups. How can I quickly locate the overdue cases and feedback case? Can I click it, we can see the specific case list?"——指 Follow-ups 页顶部 "180 open tasks · 7 overdue · 1 feedback to approve"。用户 2026-11-02 定：点了跳到 Database，并加三处改进：① Database 只列这个数字背后的案例（Follow-ups 上的年份、分类、负责人、职能筛选一并带过去，实时计算，审批完自动消失），顶上一个可点掉的标签写明"几个案例（几条待办）"；② 从这份列表点进案例，详情页里超期 / 待审反馈的那几条待办自动展开并滚到待办区；③ Back to Database 回到同一份筛选（现状已是）。

实现（2026-11-02，index.html）：Follow-ups 的筛选抽成 `followupItems(f)` + `followupFiltersNow()`（状态、年份、分类、负责人、职能；取每个案例最新一条记录），Follow-ups 列表与 Database 共用。顶部两个数字改成按钮（虚下划线，`data-fu-jump`），点了清空 Database 原有筛选、记下 `state.dbTaskFilter = {kind, ...Follow-ups 筛选}` 并跳到 Database。`dbRows` 按 `dbTaskFilterMatch()` 实时只留这些待办所在的案例记录（对象比对，旧周的记录不进），CSV / Agenda / Minutes 导出也按这份列表；页头下一个红 / 琥珀色标签写 "Overdue follow-ups · N cases (M overdue tasks) · 带过去的筛选"，✕、Clear filters、Dashboard 磁贴、首页搜索都会清掉它。Database 点行走 `openCaseFromDb`：把这个案例里对应的待办加进 `state.taskOpenIds`（Phase-40 的展开状态）再进详情，滚到待办表（`scroll-margin-top` 避开顶栏）。

验证（2026-11-02）：前端回归 57（新增 1 条：数字跳转、标签文字与案例数、旧周记录不进、点进案例只展开超期的两条并滚到待办区、Back 保留、✕ 复原 4 行、带负责人筛选、Clear filters 清标签、待审反馈那条展开且有 Approve / Reject、反馈审批后案例实时掉出）、滚动回归 17、pytest 628、ruff；种子库临时实例 8063（通知全关）看了实物：1440px 宽 Follow-ups "4 overdue" → Database 4 个案例 → SWAT-10711 详情待办展开到审批按钮，390px 宽无横向滚动（截图 `.playwright-mcp/phase42-*.png`）。

Spec: non-spec

## Phase-43: 去掉 Follow-ups 页的自动提醒日志表

Status: `awaiting-acceptance`

Description: Teams 评论（2026-11-02 收到截图）："@Xiangwei Chen We don't need the list showing reminders sent automatically. Update them, move up or delete if not needed @Xin Chen"。用户 2026-11-02 定：只删 Automatic Reminders 卡片里的 "Reminders sent automatically" 日志表（连同 Phase-29 加在日志行上的 Edit）；提醒设置与待办行上的 "Auto reminder: 日期" 保留；服务器照样记发送记录。后半句 "Update them, move up or delete if not needed" 理解为请 Xiangwei 处理那些超期很久的待办（数据，不改代码），待用户向评论人确认；确认前服务器自动提醒保持 OFF。

实现（2026-11-02）：`renderAutoReminderCard` 去掉日志表，卡片说明去掉 "and in the log below"；删掉 Phase-29 的 `logTask` 与 `data-log-edit` 处理、`.reminder-log-table` 样式、前端读 `autoLog` 那一行。服务端 `service.snapshot` 不再带 `autoLog`——页面用不到，日志里又有收件 / 抄送邮箱，不再发给每个浏览器；提醒检查照样写库里的日志（`persist_log` 未动）。DEPLOY.md 提醒一节、manager-quick-start 同步。

验证（2026-11-02）：pytest 628（新增 tests/test_phase43.py 2 项：快照不含 `autoLog` 也不含日志里的邮箱；强制重跑提醒后 bootstrap 与设置接口的快照都没有日志、库里日志有记录）、前端回归（Phase-29 那条改为确认日志表与 "Reminders sent automatically" 不在、Automatic Reminders 设置卡还在、行上 Edit 照常）；临时实例 bootstrap 无 `autoLog`。

Spec: non-spec

## Phase-44: 汇率与登记截止从 Dashboard 挪到提交页卡片上编辑

Status: `awaiting-acceptance`

Description: Carrie Wang（2026-10-30 周五）指着 Dashboard 底部 Sourcing admin 才看得到的 Exchange Rates to EUR 与 Registration Deadline 两张卡："We don't need the those info in the dashboard page. Delete it"。这两张卡是唯一能改汇率与截止的地方，不能直接删。用户 2026-11-02 在四个方案（Accounts 页 / 提交页直接可编辑 / 提交页卡片加 Edit / 新开 Settings 页）里选 C：Dashboard 不再显示；提交页顶上的两张只读卡对 Sourcing admin 多一个 Edit，点了才变成输入框，Save / Cancel 后回到只读。

实现（2026-11-02，index.html）：Dashboard 去掉两张卡。`renderFxCard` / `renderRegistrationCard` 不再分 readonly 参数，按 `state.fxEditOpen` / `regEditOpen` 显示只读或输入框；卡头 `settingsHead` 对 Sourcing admin 多一个 Edit 和保存提示，编辑态下面是 Save + Cancel（Cancel 不发请求，焦点回到 Edit）。保存 / 取消只重画 `#submitSettings` 里的两张卡（`refreshSettingsCards` + `wireSettingsCards`），不整页 render，正在填的登记不丢；存汇率后调一次币种 onchange，提示与 EUR 预览按新汇率；存截止后 `refreshMeetingDateField` 重画会议日期一格（抽成 `meetingDateFieldHtml` / `wireMeetingDateField`，原选日期还在就保留，admin 例外选项按新截止出现或消失，字段说明同步）。离开提交页时编辑态复位。汇率卡在半宽卡里口径一栏占两份。Accounts 页说明、README、DEPLOY、manager-quick-start 改成"在提交页点 Edit"；Acceptance 里两条 "在 Dashboard 调整" 同步。

验证（2026-11-02）：前端回归（汇率用例改到提交页：Dashboard 无卡、只读无输入框、Edit 聚焦口径、保存发原文、回到只读显示新值、已填金额保留且提示与 €100 预览更新、Cancel 不发请求、离开再回来是只读；截止用例改到提交页：保存后已填零件号保留、会议日期改从 12-23 起、例外选项消失、字段说明同步；User / Manager 看不到 Edit）；临时实例 8063 实物：1440px 只读 / 编辑 / 保存后三态（截图 `.playwright-mcp/phase44-*.png`），390px 无横向滚动。

Spec: non-spec

## Phase-45: Decision Level 按 Lifetime Spend 门槛自动算

Status: `awaiting-acceptance`

Description: 用户 2026-11-03 发来 BU Sourcing Meeting 门槛幻灯片（"2025-10 / BU Sourcing Meeting" 第 2 页 Sourcing Thresholds (€)：≥ 1.500k PV lifecycle → BU Sourcing Meeting；≥ 750k – < 1.500k → Level 3；< 750k → Level 4），问能不能按它自动算 Decision Level。PV lifecycle 对应 bundle Lifetime Spend（欧元）；BU Sourcing Meeting 就是系统与纪要模板里的 Level 2。随系统附带的历史周会 Excel 142 个案例里 139 个手填级别与门槛一致（不一致的 3 个：2025-KW38 110000032080 €1,811,100 填 L3、2025-KW47 110000032595 €1,462,604 填 L2、2026-KW18 110000031312 €2,760,000 填 L3）。用户同日定：登记页不再让 buyer 选，按换算后的欧元自动算；只有 Sourcing admin 能在案例编辑页手改；编辑页改了金额级别自动跟着变。汇率缺失时服务端本来就拒绝登记，不需要退回手选。已有案例不动。"只有 admin 能改"指 Sourcing admin（用户 2026-11-03 确认）：Manager 能编辑案例，但级别只能跟着金额变。

实现（2026-11-03）：`logic.decision_level_for`（门槛含下限：正好 €1,500,000 是 Level 2、€750,000 是 Level 3）。登记：`create_submission` 按换算后的欧元 Lifetime Spend 定级别，请求里的 `decisionLevel` 不作数（字段保留，旧页面带了照样能提交），FRA 门槛按算出的级别判断；确认登记原样带进案例。编辑：`logic.edit_decision_level`——Sourcing admin 的请求带了非空级别就按 admin 选的；其他情况看录入的 Lifetime Spend（原币）改没改：改了按案例记录的汇率换算成欧元按门槛重算，没改或清成 0 保留原级别（历史例外、admin 改过的不会因为别人记录决议被冲掉；比原币不比欧元，因为 Phase-15 之前逐行换算的外币案例欧元合计可能差 1 欧元）；`save_case` 先定级别再过演示文稿规则（Phase-39 的 L4 豁免按最终级别，Manager 在请求里写 Level 4 绕不过去）。抽出 `logic.edit_spend_inputs` 供 `apply_case_edit` 与级别共用。前端（index.html）：登记页 Decision Level 改成只读框，随金额、币种、汇率保存实时显示，FRA 红字与提交前检查跟着算出的级别（`submitDecisionLevel` / `syncDecisionLevel` / `syncFraWarning`），请求不再带 `decisionLevel`；编辑页下拉框对 Manager 禁用、保存时不带级别，改 Bundle Lifetime Spend 时自动跟着门槛变（改回原金额回到原级别），选的和门槛对不上时下面一行写 "By the thresholds this case would be Level X (Lifetime Spend €…)"；级别为空的旧案例下拉框多一个 "—"，不再被悄悄存成 Level 2。字段 ⓘ 写明三档门槛；FRA 的 ⓘ 写明 €1,500,000。manager-quick-start 同步。未改：Excel 导入沿用文件里的级别（历史记录）；上线前已在审批队列里的登记单保留当时手选的级别。

验证（2026-11-03）：pytest 647（新增 tests/test_phase45.py 19 项：门槛边界 6 个、请求里的级别不作数、旧页面不带级别、USD 按换算后欧元（1,800,000 USD @1.25 → L3、1,875,000 → 正好 €1.5 Mio → L2）、FRA 跟算出的级别、确认带入、Manager 选不了、Manager 改金额重算、不动金额保留 admin 例外、逐行换算的外币案例差 1 欧元不算改金额、清成 0 不猜、编辑按案例汇率、演示文稿规则按最终级别、admin 改金额同时手选以手选为准、admin 不带级别或带空值按门槛；旧测试 5 处改成真实的 Level 2 金额：原来靠 buyer 手选 Level 2 而金额只有 €200 / €873,000）、前端回归 59（新增 2 条：登记页只读、四个边界、USD 换算、FRA 红字跟随、Level 2 缺 FRA 被拦、请求不带级别；编辑页 Manager 禁用 / admin 可选、改金额跟着变、改回原金额回原级别、提示文字、Manager 保存不带级别、外币案例按 1.25 换算）、滚动回归 17、ruff；临时空库实例 8063（SharePoint / 邮件 / Teams 全关）实测：真实提交 €2,760,000 且请求写 Level 4 → 登记单与案例都是 Level 2；admin 在编辑页改成 Level 3 出提示、保存后服务端读回 Level 3；1440px 截图 `.playwright-mcp/phase45-*.png`，394px 两页无横向滚动。

观察（幻灯片上有、领导没提，不在本 Phase）：BPG 门槛幻灯片写 "≥ 3.000k €"，系统是"超过 3,000,000"（Phase-7 特意定的"3 Mio 整不触发"），只差正好 3,000,000 这一个点；幻灯片对 Level 3 / 4 列了 FRA 仍须做的情形（对供应商依赖 > 30%、供应商 FG 差于 CCC），系统没有这些信息的字段。

Spec: non-spec

## Phase-46: Dashboard 单独列出 Saving / BPG / CQA 三类待办

Status: `awaiting-acceptance`

Description: 用户 2026-11-11 发来 Dashboard 截图："这里 follow up actions 能不能显示一下 saving related，BPG related，CQA related，帮忙筛选一下"。分类沿用 Phase-18 的关键词自动归类（八类里的 Saving / BPG / CQA），不新增字段。原话没说的两处按以下默认做，等用户确认：只数未关闭的（Open + Overdue），不数 Closed；只列这三类，其余五类仍在 Follow-ups 页的 Category 筛选里。

实现（2026-11-11，index.html）：Action Status 三个格子下面加一行 "Open + Overdue Actions by Category"，三个格子 Saving related / BPG related / CQA related（`DASH_CATEGORIES`），范围跟 Dashboard 所选年份 / 周一致；一条待办落两类各算一次（ⓘ 写明）；有超期的格子红点并写 "· N overdue"，没有待办绿点。点格子走 `applyKpiFilter('cat:…')`：到 Follow-ups 页，Category = 该分类、Status = Open + Overdue、Year = Dashboard 所选年份。后端未改。

验证（2026-11-11）：前端回归 60（新增 1 条：关闭的不算、落两类各算一次、超期标红与文字、换年份、点格子后 Follow-ups 的三个筛选与列出的待办）、滚动回归 17；临时实例 8063（本地库副本，SharePoint / 邮件 / Teams 全关）打开 Dashboard 三个格子在位、无横向滚动——本地库 2026 年没有待办，三个数都是 0，非零的样子是在浏览器里临时塞了 4 条待办看的（截图 `.playwright-mcp/phase46-dashboard.png`），真实数字要到服务器上看。pytest 未跑（没有改 Python）。

Spec: non-spec

## Phase-47: Dashboard 移到顶部导航放在 Data 旁边，Data 直接进 Database

Status: `awaiting-acceptance`

Description: 用户 2026-11-17 发来顶部导航截图："Can we move the dashboard to the top, next to the "data""。Dashboard 从 Data 侧边栏移出，成为顶部导航的一个按钮，排在 Data 右边。Data 组因此只剩 Database 一项，用户同日定：点 Data 直接进 Database、不显示侧边栏，和 Dashboard 一样。顶部现在是 Home / Case Workflow / Data / Dashboard（/ Accounts），只有 Case Workflow 还带侧边栏。

实现（2026-11-17，index.html）：`NAV_GROUPS` 只留 workflow 组；顶部 Data 改成 `data-nav="database"` 直接按钮（在 Database 页和案例详情页高亮），后面加 `data-nav="dashboard"` 按钮。删掉只为 Data 侧边栏服务的代码：Database / Dashboard 的侧边栏图标与状态行（"142 cases"、"2026 overview"），以及窗口不到 1440px 时 Database 侧边栏让位给表格的 `is-wide` 样式（Database 没有侧边栏了）；手机宽度下流程侧边栏收紧的样式改成不依赖 `is-wide`。后端未改。

验证（2026-11-17）：前端回归 60（导航那条改为：顶部顺序 Home / Case Workflow / Data / Dashboard / Accounts，点 Data、Dashboard 各自高亮且无侧边栏，1280px 宽的 Database 无侧边栏而 Submit 仍有，案例详情高亮 Data）、滚动回归 17（键盘 Tab 依次走到 Data、Dashboard 按钮且在导航条内可见）；临时实例 8063（本地库副本，SharePoint / 邮件 / Teams 全关）截图核对 Dashboard 页与 Data 页（`.playwright-mcp/phase47-dashboard.png`、`phase47-data.png`）。pytest 未跑（没有改 Python）。

Spec: non-spec

## Phase-48: 地区加 CLS，Follow-ups 页按地区筛选

Status: `awaiting-acceptance`

Description: 领导 2026-11-20（截图转述）："能不能在follow ups to track这一页……加上region EU, AP, NA, CLS to filter"。用户 2026-11-20 定：待办按所属案例的 Region 归地区；CLS 加成第 4 个案例地区（登记页、编辑页可勾，推翻 2026-09-29 "CLS 不加区域"），老案例要有人手动补勾 CLS 才筛得出来；所有 Manager 都能审批、改全部地区的待办（不按地区分权限）。

实现（2026-11-20）：地区常量收到 `logic.REGION_CODES = ("AP", "EU", "NA", "CLS")`，CLS 排最后，旧数据的 "EU + NA" 写法不变；`schemas._regions`、纪要排序 `exports.REGION_ORDER`、周会 Excel 导入 `excel_import.normalize_region` / `merge_regions` 都用它（Excel 里写 CLS 的地区也认得，项目名 "CLS8 Program" 不算）。前端 `REGIONS` 加 CLS，登记页 / 编辑页的地区勾选框、Database 的 Region 筛选、Dashboard 按地区计数随之多一项。Follow-ups 筛选栏在 Owner 后加 "Region: All"（`state.followupRegion`，按所属案例的 Region 包含匹配，`followupItems` 与 Database 跳转共用），点顶部数字跳 Database 时带过去、标签写 "Region: CLS"；从 Dashboard 格子进 Follow-ups 时清掉。权限未改。

验证（2026-11-20，三个 Phase 一起）：pytest 661（含编辑页清空截止日、每日检查都把没截止日的 Overdue 改回 Open）（新增 tests/test_phase48_50.py 14 项）、前端回归 64（新增 4 条，改 1 条）、滚动回归 17、ruff 全过；临时实例 8063（本地库副本，SharePoint / 邮件 / Teams 全关）实物：SWAT-10555 改成 EU + CLS 后 Follow-ups 选 CLS 只剩它；Due 格子 "Set date" 点开存成 2026-12-04；只上传 `KW40 MM.xlsx` 与一封 `.msg`、链接留空批准最后一条待办，案例 Closed，详情页 Final PPT 格列出两份文件；394px 宽案例页与 Follow-ups 无横向滚动（截图 `.playwright-mcp/phase48-followups-cls.png`、`phase49-due-editing.png`、`phase50-detail-final-files.png`）。

Spec: non-spec

## Phase-49: 截止日直接点改、按截止日筛选

Status: `awaiting-acceptance`

Description: 领导 2026-11-20（截图转述）："regional mangers可以 approve 并且 update due date……approve好像有了，是不是能update due date"；截图圈出详情页待办表里全是 "—" 的 Due 列。现状：Manager 在 Follow-ups 页点 Edit 就能改截止日（Phase-29）。用户 2026-11-20 定：Follow-ups 页与案例详情页的 Due 格子 Manager 直接点日期改，再加一个截止日筛选。筛选的档位：先是我默认的四档（No due date / Past due date / Due this week / Due next week，周一起算，"本周" 指今天到周日、不含已超期的）；用户 2026-11-20 看了解释后要“按周”和“按天数”都有，选定一个下拉框分两组：By calendar week（本周 / 下周）、By days from today（Due in 7 days = 今天起 0～6 天、Due in 8–14 days = 7～13 天），每档后面写出具体日期（如 "Due this week (Nov 20 – Nov 22)"）。

实现（2026-11-20）：新接口 `PUT /api/tasks/{id}/due-date {dueDate}`（Manager 及以上，`TaskDueDateIn`）只改截止日一个字段——不像 Edit 那样带整条待办，旧页面的其他字段不会覆盖别人刚改的；`logic.set_task_due_date` 未关闭的按新日期重判 Open / Overdue（清掉截止日回到 Open）；用户 2026-11-20 让顺手修编辑页的老问题：`logic._settle_task` 原来没有截止日就不重判，编辑页清空截止日后停在 Overdue，现在同样回到 Open；服务器上已有几条没截止日却停在 Overdue 的旧待办（用户 2026-11-20 在服务器 Follow-ups 页看到），用户让把每日检查也改了：`run_daily_reminder_check`（及前端 `runDailyReminderCheck`）遇到没有截止日的 Overdue 改回 Open、重算案例 actionStatus，不发提醒。每日检查按参考时区一天一次，部署当天已跑过的话第二天生效；想立刻生效可让 Sourcing admin 在 Reminders 页点一次保存设置（会强制重跑，不改开关），已关闭的保持 Closed，重算案例 actionStatus。不查收件邮箱（只改日期不影响提醒能否发出）。前端 `dueCellHtml`：Manager 看到可点的日期（没有日期显示 "Set date"，铅笔用 CSS 画，格子文字仍是纯日期），点了变成日期框并弹出浏览器日历，Save / Enter 保存、Cancel / Esc 放弃（日历开着时第一下 Esc / Enter 先关日历），焦点回到日期按钮；编辑中暂停每小时刷新；普通用户与已关闭的待办只显示日期。案例详情页点 Due 不会展开 / 收起这一行。Follow-ups 筛选栏加 "Due: All"（`state.followupDue`，`DUE_FILTERS` / `dueMatches`），同样带到 Database 标签。顺带：排序与显示把空字符串的截止日也当 "—"（之前空值排在最前、显示空白）。

验证（2026-11-20，三个 Phase 一起）：pytest 661（含编辑页清空截止日、每日检查都把没截止日的 Overdue 改回 Open）（新增 tests/test_phase48_50.py 14 项）、前端回归 64（新增 4 条，改 1 条）、滚动回归 17、ruff 全过；临时实例 8063（本地库副本，SharePoint / 邮件 / Teams 全关）实物：SWAT-10555 改成 EU + CLS 后 Follow-ups 选 CLS 只剩它；Due 格子 "Set date" 点开存成 2026-12-04；只上传 `KW40 MM.xlsx` 与一封 `.msg`、链接留空批准最后一条待办，案例 Closed，详情页 Final PPT 格列出两份文件；394px 宽案例页与 Follow-ups 无横向滚动（截图 `.playwright-mcp/phase48-followups-cls.png`、`phase49-due-editing.png`、`phase50-detail-final-files.png`）。

Spec: non-spec

## Phase-50: 关最后一条待办（结案）可上传文件代替链接

Status: `awaiting-acceptance`

Description: 领导 2026-11-20（截图转述）："这个case followup action我怎么点不了approve"；"如果有好几个action item的话，close到最后一个action就会出现这个问题，我没办法上传文件比如Meeting minutes，或者邮件证明close，点不了按钮关不了"。原因：批准最后一条未关闭的待办等于结案，规则 2 要求先填 `http(s)://` 开头的 Final PPT / Supporting Document Link，审批框里没有上传文件的地方。用户 2026-11-20 定：链接或上传文件都行——审批框与案例编辑页都能直接上传文件（PPT / PDF / Excel / Word / Outlook 邮件 .msg / .eml，存进案例），或被批准的这条反馈本身带了附件，都算满足；贴链接照旧可以。

实现（2026-11-20）：案例记录新增 `finalDocFiles`（文件记录，与演示文件 `files` 分开，不当演示文稿用）。接口 `POST /api/cases/{rowId}/final-files`（Manager 及以上，类型同反馈凭证 `files.FEEDBACK_EXTENSIONS`，保留原文件名不按案例改名，每案例最多 10 个）与 `DELETE …/final-files/{fileId}`（已结案的案例删掉唯一的最终文件时 422，先补链接或别的文件）；存放、下载、删除案例时一并删除都沿用 Phase-5 / 27（`iter_attachments` 带上结案文件）。规则 2 的判断统一成 `logic.has_final_doc`：这次的链接、案例已有的链接、`finalDocFiles`，或关闭待办时被批准的反馈带的附件（`closing_evidence`），任一即可；案例编辑（`case_edit_problems(has_final_files=…)`）、Follow-ups 单条编辑（`task_edit_problems`，提示改成 "add … (link or file) on the case page"）、反馈审批（`feedback.decide`，另认这条反馈自己的附件）三处共用。前端：审批框的 Final PPT 栏改成链接框 + "or attach" 文件选择（`finalDocDecisionHtml`），已有最终文件或反馈带附件时不再标星并写明原因；点 Approve 先逐个上传成结案文件再批准，非法类型前端先拦。编辑页 Final PPT 链接下面列出结案文件（可 Remove）、关闭待办的反馈附件，和 "Attach file…"（上传即生效，未保存的编辑不丢，同 Phase-19）；保存前的规则 2 检查同步。详情页 "Final PPT / Supporting Document" 格列出链接、结案文件与关闭时的反馈附件（`finalDocViewHtml`）。manager-quick-start 同步。

验证（2026-11-20，三个 Phase 一起）：pytest 661（含编辑页清空截止日、每日检查都把没截止日的 Overdue 改回 Open）（新增 tests/test_phase48_50.py 14 项）、前端回归 64（新增 4 条，改 1 条）、滚动回归 17、ruff 全过；临时实例 8063（本地库副本，SharePoint / 邮件 / Teams 全关）实物：SWAT-10555 改成 EU + CLS 后 Follow-ups 选 CLS 只剩它；Due 格子 "Set date" 点开存成 2026-12-04；只上传 `KW40 MM.xlsx` 与一封 `.msg`、链接留空批准最后一条待办，案例 Closed，详情页 Final PPT 格列出两份文件；394px 宽案例页与 Follow-ups 无横向滚动（截图 `.playwright-mcp/phase48-followups-cls.png`、`phase49-due-editing.png`、`phase50-detail-final-files.png`）。

Spec: non-spec

## Phase-51: 登记页存草稿（只存在本机浏览器）

Status: `awaiting-acceptance`

Description: 领导 2026-11-23（Teams 截图）："can we have a "save" button for registeration? in case we did partial inputs, but we have to join a call, to not lose all our entries that we have to start completely new with the registeration?" 用户同日定：不存服务器，只存在用户自己的浏览器（localStorage）；登记页加 Save draft 按钮、顶部 My drafts 列表（可存多份、可删），再加自动暂存兜底（忘了点 Save 就离开页面，回来时问要不要恢复）；附件不存，恢复时提示重新附上；60 天没动过的草稿自动清掉；正式提交成功后这份草稿删除。同一封反馈里的 Bring back to review 与拆分案例（Split）不在本 Phase，用户同日答复后见 Phase-52、Phase-53。

实现（2026-11-23，只改前端）：`localStorage` 两个键，按账号分开（键名 `sc_reg_drafts_v1:<邮箱 FNV-1a 散列>` / `sc_reg_autosave_v1:…`，不写明文邮箱）；drafts 是 Save draft 存下的列表（最多 20 份，60 天没再存过的读取时清掉），autosave 是一份自动暂存。`regFormSnapshot` 收表单：`REG_DRAFT_FIELDS` 按依赖顺序列的字段、Region 勾选、币种、零件表原样文字（`pnGridDomRows`，读不准的数也照存）、排队附件的文件名（只为恢复时提醒，不算内容）。和刚画出的空白表单（`regFormBaseline`）一样就算没填过、不暂存。暂存时机：表单里 input / change / paste / click / focusout 后 800ms、`render()` 开头（换页 / 重画提交页前）、`pagehide`（关标签页 / 刷新）。画出空白提交页时有暂存就在表单顶部问 Restore / Discard；没理会、直接填新内容时，旧暂存先收进 My drafts 再被覆盖（`regKeepAsDraft`，不丢）。My drafts 列表（Open / Delete，Delete 要确认；当前打开的标 "open"），Open / Restore 前若当前有没存的输入先 `confirm`。填回（`applyRegSnapshot`）按用户操作同样触发 input / change：案例号提示、金额汇总、欧元对照、Decision Level、BPG / FRA 警告、Family / CCB 追问都跟着更新；零件表整个按草稿重画并重新接线（币种切换改为现查表格，不再用闭包里的旧表格）；已不在下拉框里的值（多为已过去的会议日期）回到第一项并在提示里写明，附件提示重新附上。正式提交成功后删掉这份草稿与暂存，表单回到空白、不再询问；提交期间换了页的，回来询问的若是刚提交的内容也一并收起。存储被禁用 / 满了时 Save draft 提示存不了。manager-quick-start、README 同步。

验证（2026-11-23）：前端回归 67（新增 3 条：存草稿 → 重新打开页面 → Open 全部填回（含两行零件、原样价格文字、€ 汇总、Level 2、EU + CLS、Family 追问）→ 再存覆盖同一份 → 提交后草稿与键都删掉、回来不再询问；离开页面 / 关标签页后 Restore、Discard，不理会询问直接填新内容时旧内容进 My drafts，Open 前确认、Delete 确认；61 天前的草稿被清掉、过期会议日期与附件提示、换账号看不到），滚动回归 17，pytest 661、ruff（后端未改）；临时实例 8063（本地库副本，Graph / SharePoint 全关）用测试账号实物走查：存草稿后改 Presenter 再刷新页面，回来出现 Restore 询问与 My drafts，Restore 后 Presenter、B/2026/00135 的 comeback 提示、€7,838,054、Level 2 都回来；手机宽度（约 399px）无横向滚动（截图 `.playwright-mcp/phase51-drafts-desktop.png`、`phase51-drafts-mobile.png`）。服务器上没有任何新数据。

审查修复（2026-11-23，用户让查 bug，三个独立审查代理 + 逐条复现）：换账号后 Bring back 会带出上一个账号的恢复询问（`setCurrentUser` 换账号清掉询问与待填回内容，`bringBackToReview` 清掉旧询问）；换内容时排队的附件留在表单上、会跟着别的登记上传（Open / Restore / Bring back 清空 `SUBMIT_FILES`，有附件时先确认）；登录过期后 Save draft 存到空账号名下（表单上的按钮一律按表单主人 `regOwner()` 存取）；慢提交期间被收进 My drafts 的同样内容提交后还留着（`regAfterSubmit` 按内容一并删）；已在填表时点 Submit 导航把表单重画成询问（`goToView` 不再重画）；收进 My drafts 存不进去时不再丢掉暂存（`regKeepAsDraft` 返回成败、重复内容不重复存）。已知限制：同一账号同时开两个提交页只有一份自动暂存（各自点 Save draft 不受影响）。前端回归新增 2 条（审查场景各一遍、换账号后 Bring back）。

Spec: non-spec

## Phase-52: Bring back to review（重新登记、待办转过去）

Status: `awaiting-acceptance`

Description: 领导 2026-11-23（Teams 截图）："or can we design a Bottom to re-register a previously presented case? "Bring back to review" So the buyer do not need to repeat all the Registration info again. Just need to update the sourced price, or supplier name and we can keep the follow up actions, not lost"；另附登记页截图："seems there was such an idea, not sure how to copy old Registration and just update it and mention as a bring back"（现状：登记页输入已有 SWAT 号会提示 comeback，但表单是空的）。用户同日定：所有登录用户可点；确认后上次没关的待办转到新的一次上会；演示文件不带、重新附。

实现（2026-11-23）：案例详情页右上角 "↩ Bring back to review"（`bringBackButtonHtml`）：只在最新一次登场、上过会（有决议，或会议日期已过——上过会仍 Pending 的也算）、已登录时出现；同一 SWAT 号已有待确认的登记时按钮变灰并说明。点了 `caseToRegSnapshot` 把这次登场转成登记表的样子（与 Phase-51 草稿同一格式，走同一套填回）：案例号、Presenter、币种（外币登记的按原币，金额用 *Entered）、bundle 金额、零件行（件价 / 模具费按原币，老记录行上没有的项目 / 类型 / 供应商用案例级的）、Region、Family / Cluster / Parent PF / Part Family Code、Case Comments、商务字段，筛查答案取这次登场的登记单（`caseRegistration`，Excel 导入的没有就留空）；会议日期不带（自己选）、演示文件不带。提交页顶部写明 "Brought back from …（周、决议）"、要改什么、确认后待办会转过来；提交页上原有的未提交暂存先收进 My drafts。服务端：`POST /api/submissions/{id}/confirm` 对 comeback 登记（`existingSwatId`）调用 `logic.carry_open_follow_ups`：同一 SWAT 号之前各次登场里未关闭的待办整条搬到新的一次（编号、反馈、提醒记录不变，记 `carriedFrom` {caseId, week}），已关闭的留下；旧的一次记 `followUpsMoved`（转到哪次、哪一周、几条），两边 actionStatus 重算。对所有 comeback 都生效（手输已有案例号的同样是重新上会）。旧的一次只剩已关闭待办时不要求 Final PPT（`has_final_files` / 前端 `hasFinalFiles` 认 `followUpsMoved`，结案在新的一次），编辑旧记录不被规则 2 拦；编辑保存时 `carriedFrom` 以库里为准（`_settle_task`）。详情页：搬来的待办带 "from 2026-KWxx" 标签，旧的一次写明 "N open follow-up actions moved to the 2026-KWxx meeting …" 并可点过去。manager-quick-start、README 同步。

验证（2026-11-23，与 Phase-53 一起）：pytest 677（新增 tests/test_phase52.py 8 项：未关的转过去、已关的留下、两边标记与状态、待办接口照常找到；旧记录无最终文件也能保存；编辑新记录保留来源且不认浏览器带来的；首次登记 / 别的案例不动、多次旧登场都转并各记来源）、前端回归 73（新增 2 条：KW43 的按钮与 "from 2026-KW39" 标签、KW39 的转出说明与跳转、预填全部字段（USD 原币、两行零件、筛查答案）、不带演示文件、改价改供应商后提交载荷；未登录 / 未上会 / 上过会仍 Pending / 已有待确认登记四种情况）、滚动回归 17、ruff；临时实例 8063（本地库副本，给 B/2026/00135 加一条未关 + 一条已关待办）实物走查：Bring back 预填 10 行零件与 €4,070,000、Level 2、comeback 提示；Excel 导入案例缺的筛查 / 商务答案提交时一次列出，补齐后提交 SUB-0001，Approval 页 Confirm 后 FU-DEMO1 到了 2026-KW48（标 from 2026-KW39），已关的 FU-DEMO2 留在 KW39，KW39 记 "moved to 2026-KW48"。

审查修复（2026-11-23）：Final PPT 豁免过宽——改为只管转走那一刻留下的已关闭待办（`followUpsMoved[].keptTaskIds`、`follow_ups_moved_on`），之后在旧记录上新加的待办关完照样要最终文件；编辑保存按这次要存的待办判断（`has_final_files_for_edit`，结案文件与反馈附件仍看库里的案例），前端同步；预填的三位小数价格（"1.234"）被当成歧义拦住提交——预填的数标为已确认（同编辑页原值）；只从更早的登场转待办（`appearance_key`），并在确认这一刻判断有没有更早的登场（不再看提交时的 `existingSwatId`）；新案例先落库拿到最终行号再记 `toCaseId`（删过案例后行号会往后跳）；再次上会前打开的旧记录编辑页保存时说明待办已转到哪一周、请刷新；手动提醒外发期间待办被转走时，投递结果按待办编号回填到它现在所在的记录。已知影响：旧记录的待办全转走后 Action Status 为空（显示 —），重导出那一周的纪要不再列这些待办。pytest 新增 4 项。

Spec: non-spec

## Phase-53: 拆分案例（勾选零件号拆成新案例）

Status: `awaiting-acceptance`

Description: 领导 2026-11-23（Teams 截图）："would it be possible that we add a function to the cockpit to split the cases? E.g a case have 8 PNs, 2 belongs to NA, and 6 belongs to EU. We can approve EU case with certain follow up actions and leave 2 NA ones pending for a further update and decision"。用户同日定：做拆分；拆出的案例编号用原号加后缀。

实现（2026-11-23）：案例详情页 "Split case"（Manager；最新一次登场、两个以上零件号）打开拆分面板（`splitPanelHtml`）：零件行勾选、新案例 Region（默认原案例的）、新案例与原案例各自的 Peak Year / Lifetime Spend（按案例原币，同编辑页；原案例的默认 = 合计 − 新案例的，经理改过就不再跟着变），按钮写明新编号（`nextSplitId`：原号 + "-2"，占用了就 -3…，同时避开已有案例与登记单）。前端先按同样文案一次列全缺项。`POST /api/cases/{rowId}/split`（Manager，`SplitIn`）：`logic.split_problems`（至少两个零件号、勾了且没全勾、最新一次登场、Region、四个金额 > 0）→ `logic.split_case`：新案例复制原案例登记信息，换 id / 编号 / 同周下一个 case #、Region，决议 PENDING、待办 / 演示文件 / 结案文件 / 结案链接清空（文件不复制，免得删一边丢另一边）、去掉 Excel 导入来源（以后重导那一周不会把它删掉），Committee Discussion 写 "Split from …（周）: N part numbers moved …"，记 `splitFrom`；两边零件行、汇总的项目 / 类型 / 供应商、单零件的顶层字段（`sync_row_commercial`）、金额（沿用案例自己的汇率折算欧元，有汇率的记 *Entered）各自更新；Decision Level 新案例按其 Lifetime Spend 定，原案例按 `edit_decision_level`（金额变了才重算，admin 设的例外不被冲掉）；原案例记 `splitInto`。拆分后的成功提示、两边详情页标题下 "⑂ Split from … / N part numbers split into …" 可点跳转；面板打开时暂停每小时刷新。manager-quick-start、README 同步。

验证（2026-11-23）：pytest 新增 tests/test_phase53.py 4 项（4 个零件拆 2 个：后缀、Pending、同周、case #、金额与级别 Level 3 / Level 2、供应商汇总、两边互记；再拆后缀 -3、只剩一个零件号时顶层字段；待办留在原案例；权限 / 404 / 六种缺项各自的文案且被拦时不动；只有最新一次可拆、编号避开登记单）；前端回归新增 2 条（USD 案例的面板文案与币种、缺项一次列全、原案例金额自动减与手改后不再跟、提交载荷、成功提示、两边互链跳转；User / 旧记录看不到按钮）；临时实例 8063 实物：在 Bring back 后的 2026-KW48 记录上拆出 R004G206、R004J281 → B/2026/00135-2（Pending、NA、case #2、€700,000 → Level 4），原案例剩 8 个零件号、€3,370,000、Level 2，待办 FU-DEMO1 留在原案例；拆出的案例会议还没开，所以没有 Bring back 按钮；约 399px 宽面板无横向滚动（截图 `.playwright-mcp/phase53-split-panel.png`）。

审查修复（2026-11-23）：两个经理同时拆、按位置勾的会移错行——面板带上打开时看到的全部零件号（`expectedPartNumbers`），对不上就拒绝并请刷新；原案例记的 `splitInto.caseId` 改为新案例落库后的真实行号；服务端与页面对"最新一次登场"的判断统一（年份、周、案例号，`appearance_key`）；拆出的案例沿用原案例的登记单（页面筛查答案 / Bring back 预填，服务端登记人改 Case Comments）；去掉 Excel 原决议文字 `decisionText`，原案例只剩一行时把行上的 SWAT 号放到顶层（演示文件匹配照样认得）；删除拆出的案例时原案例上指向它的拆分记录一起去掉。已知限制：Excel 重导拆分所在那一周会把原案例恢复成导入时的样子（拆出的案例保留）；拆分前已打开的原案例编辑页再保存会写回旧的零件行（与其他同时编辑一样以后存的为准）；案例级的摊销 / 产能数字两边各留一份。pytest 新增 4 项。

Spec: non-spec


## Phase-54: 自动提醒只在工作时间发（工作日柏林 09:00）

Status: `awaiting-acceptance`

Description: 用户 2026-12-01："提醒时间能不能改在工作时间"。此前每日检查在服务器时区（`SC_TIMEZONE`，服务器为 Europe/Berlin）日期一变就发，实际在半夜 0–1 点、周末照发，服务器重启也会立刻发当天那批。用户同日定：发送时间 09:00 柏林时间（跟随 `SC_TIMEZONE`，不做页面设置）；周六、周日不发，周一补发周末本该发的（不做周五提前提醒，节假日不处理）。

实现（2026-12-01）：`logic.REMINDER_SEND_HOUR = 9`、`in_send_window`（周一至周五且 ≥ 09:00，参考时区）。`run_daily_reminder_check` 逾期标记照旧随时更新，发送只在发送时段内（管理员 Save 后的强制重跑也一样）；周一按周六、周日、今天三天里任一天该提醒就发一封（`_reminder_fires`），标题按今天的实际情况写（`_reminder_label`，单数改成 "1 day"）；发送轮跑过记 `lastSendDate`。`main._run_check_if_due` 的守卫改为 `logic.reminder_check_due`：今天没跑过（先标逾期），或已进发送时段而今天还没发过；后台循环改成睡到下一个整点过 5 秒，09:00 的提醒准点发。Save 时不在发送时段，返回 "Saved. Reminders go out on weekdays from 09:00 (…)…"，页面显示服务端返回的提示。快照带 `reminderSendHour`；Follow-ups 页 Automatic Reminders 的说明写明发送时间与周末规则；每行的 "Auto reminder: 日期" 落在周末的顺延到周一。DEPLOY.md 同步。

验证（2026-12-01）：pytest 685（新增 tests/test_phase54.py 8 项：发送时段边界；半夜只标逾期不发、同日 09:00 发且一天一轮、每条一天一封；周末强制重跑也不发但照标逾期；周一补周六 / 周日（到期当天、每 7 天的超期提醒）、不该发的不发；周二不补；提醒关着也结束当天发送轮；周末 Save 的提示与快照字段）、前端回归 74（新增 1 条：周日今天到期 / 周六到期 / 超期落周六都顺延到周一，工作日不变，提醒关时无日期；说明文字跟随 `reminderSendHour` 与时区）、滚动回归 17、ruff。

Spec: non-spec

## Phase-55: Committee Discussion 不再预填 "Pending for Sourcing Committee Review"

Status: `awaiting-acceptance`

Description: 用户 2026-12-04（截图：案例详情页 Committee Discussion 一栏）："里面的内容能去掉吗，每次都需要手动去掉"。此前登记确认成新案例时，系统把 Committee Discussion 预填成 "Pending for Sourcing Committee Review"，Excel 导入的 Pending 案例没有纪要时也一样，会后写纪要要先删掉这句话。

实现（2026-12-04）：登记确认建案例（`logic` 确认逻辑）与 Excel 导入（`excel_import`，没纪要时）的 `committeeDiscussion` 都改为空。旧占位句收成常量 `logic.LEGACY_PENDING_DISCUSSION`，只用来认旧数据：启动时 `service._clear_pending_discussion` 一次性把 Committee Discussion 恰好是这句话（前后空白不算）的案例清空，人在后面接着写过内容的不动，每清一条在日志留 warning，做完记 KV `pending_discussion_placeholder`，以后不再跑；纪要导出（`exports._notes`）照旧跳过以这句开头的旧内容。案例详情页 Committee Discussion 为空时显示淡色 "No discussion recorded yet."，不再是空框；编辑页文本框为空，直接写纪要。

验证（2026-12-04）：pytest 687（新增 tests/test_phase55.py 2 项：确认登记后的 Pending 案例会议讨论为空；启动清理只清整句占位句（含前后空白）、接着写过内容的与别的纪要不动、只跑一次；改 test_phase31、test_excel_import 的期望值）、前端回归 74（Phase-31 那条改为空讨论，检查显示 "No discussion recorded yet." 且没有空框）、滚动回归 17、ruff check。

Spec: non-spec

## Phase-56: Dashboard 删掉 "Cases by Commodity"

Status: `awaiting-acceptance`

Description: 领导 2026-12-09（截图：Dashboard 的 Cases by Cluster 打勾、Cases by Commodity 打叉）："这个没有必要单独列出来，删掉就好了"。理由：现在的 Commodity 分法没有依据（比如没有 "Stamping & Mechanical Metals" 这个叫法，"Forging, Forming & Tubes" 也不是一组），登记时也不要求填；正确的大组是 Cluster（Dashboard 已有、登记必填），更细的看 Part Family Code（登记选填）。只删 Dashboard 这张图；编辑页改 Commodity（Phase-37）领导没提，不动。

实现（2026-12-09，index.html）：`renderDashboard` 去掉 byCommodity 统计和 "Cases by Commodity" 卡片，删掉只给它用的 `.commodity-grid` 样式；"Cases by Cluster" / "Cases by Region" 不变。后端、导出、案例数据里的 commodity 字段都没动。

验证（2026-12-09）：前端回归 74（Dashboard 那条加断言：Cases by Region 还在，没有 Commodity 卡片和 `.commodity-grid`）、滚动回归 17。pytest / ruff 未跑（没有改 Python）。

Spec: non-spec

## Phase-57: Buyer 可改登记信息（Edit Registration）

Status: `awaiting-acceptance`

Description: 领导 2026-12-14（Teams 截图）："我们有case注册了，但还没awarded；现在amortization的plan有变化，但是buyer 不能edit registeration；能不能把这个功能给大到家，就是比如case registeration相关的信息, 比如供应商，价格，amortization这些他们还可以改；不是让他们改sourcing 状态，只改registeration信息"。此前只有 Manager / Sourcing admin 能用 Edit Case。用户同日定（按默认值）：登记这个案例的本人、Manager、Sourcing admin 可改；只在 PENDING 时可改；范围为登记页上的字段；决议、Committee Discussion、Follow-ups、改周、手选 Decision Level 不开放。

实现（2026-12-14）：案例详情页右上角 "✎ Edit Registration"（`editRegistrationSlotHtml`）：只给普通 User 显示（经理 / 管理员用 Edit Case），且只在 Pending、最近一次登场时才去问服务端 `GET /api/cases/{id}/registration/access`（同 Case Comments：页面拿不到提交人邮箱，按"账号 + 案例行"记一次，答"能"后只换按钮位置）。点了用 Edit Case 同一份表单（`openCaseEditor(scope)`，原 editCaseBtn 的建缓冲区代码提出来共用），`state.editScope==='registration'` 时：零件行、bundle 金额、Region、Family、Cluster（已选 Commodity 时跟着它、锁定）、Parent PF、Part Family Code、Presenter、商务字段可改；Decision Level 只显示（按 Lifetime Spend 自动跟）；决议、演示链接、Commodity、结案链接 / 文件、改周、会议讨论、待办都按只读显示；头部徽标 "Editing registration"；商务卡片下方 "Save Registration / Cancel" 并写明决议、讨论、待办不变。保存 `PUT /api/cases/{id}/registration`（`RegistrationEditIn`，只有登记字段，带了别的被丢掉）：`_registration_edit_denial` 先查人（登记本人现查登记单 / 经理 / 管理员，复用 `_may_edit_comments`）再查时机（`logic.registration_edit_block`：非 Pending → "only be changed while the case is Pending"；不是最近一次登场 → 去打开最近那次），`logic.registration_edit` 把决议、讨论、待办、链接、Lead time、级别补成案例原值、commodity 不动，级别按 `edit_decision_level(admin_choice=False)` 只在 Lifetime Spend 改了时重算，再走与 Edit Case 共用的 `_edit_candidate`（从 save_case 提出来：三条编辑规则 + Commodity + 商务门槛，一次列全、不通过不落库）。manager-quick-start 权限表与说明同步。

验证（2026-12-14）：pytest 692（新增 tests/test_phase57.py 5 项：提交人改供应商 / 落地价 / 摊销 / 金额，级别重算为 Level 2、摊销单价重算，硬塞的决议 / 讨论 / 待办 / 链接 / 级别 / 改周 / Commodity 都不认；别人 403、未登录 401、管理员可改、404；Approved 后提交人与管理员都 403；Region 空 + BPG No + 缺 CQA 理由一次列全且不落库、零件行为空 422；只有最近一次 Pending 登场可改）、前端回归 75（新增 1 条：User 看到按钮并只问一次、只读区块与可改字段、Cluster 跟 Commodity 锁定、422 问题显示且输入保留、保存载荷只有登记字段、已定案例不问不显示、别人的案例无按钮、经理只有 Edit Case）、滚动回归 17、ruff；临时实例 8063（空库，buyer 登记 2 行零件、admin 确认）实物：buyer 打开 Edit Registration（截图 `.playwright-mcp/phase57-edit-registration.png`），改第 1 行供应商与落地价 1.05、Lifetime 1,600,000、摊销 36,000、FRA Yes，保存后 Level 2、摊销单价 0.3、决议仍 PENDING。

审查修复（2026-12-14）：① 改完的登记仍须合格——此前走编辑页较宽的商务门槛，buyer 能把四个价格、Tooling Payment 清空，把 bundle 金额改成 0 存下；改为 `logic.registration_edit_problems`（代替 `commercial_state_problems`，经 `_edit_candidate(registration=True)`）：金额按录入原币须大于 0，价格、Tooling Payment、BPG / FRA 答案与 CQA 理由同提交页 `commercial_problems`（每条只报一次）。② 行上清空的项目 / 类型 / 供应商会被补成案例汇总值（"A, B"）存下——按请求原样跑 `bundle_rows_error`。③ Cluster 能存任意文字——只认清单里的或案例原值。④ 经理在 Edit Case 里存过超过 80 字的 Presenter 时提交人什么都存不了——Presenter 上限同编辑页。⑤ 编辑页数字框（Edit Case 同样受影响，原有问题）写成 "120,000" / "1,600,000" 时 `Number()` 得 NaN，发出去变成 null / 0，原值被悄悄清掉——改为原样留在框里，保存前列出（`wholeOrText`、`editNumberProblems`），两个保存按钮都查。⑥ Cluster 提示里的 Commodity 名转义。已知限制（同其他同时编辑）：buyer 打开编辑页后经理改了登记字段，buyer 再保存会用旧值覆盖（决议、讨论、待办不受影响，保存时以库里为准）。pytest 新增 3 项（共 695）、前端回归新增 1 条（共 76，User 与 Manager 两个编辑页都查）、滚动回归 17、ruff。

Spec: non-spec

## Phase-58: Buyer 可更新演示文件（Pending 案例）

Status: `awaiting-acceptance`

Description: 用户 2026-12-15 在 Phase-57 之后问"如果想 update 已经上传的 ppt 呢"，得知案例确认登记后只有 Manager / Sourcing admin 能传、删演示文件，定："现在需要把更新PPT也放开"。按 Phase-57 同一套权限（登记本人、Manager、Sourcing admin；只在 Pending、最近一次登场）：登记本人可在案例页 Sourcing Presentation Files 上传新文件、删掉旧文件；Final PPT 仍只有 Manager / Sourcing admin。

实现（2026-12-15）：`POST /api/cases/{id}/files`、`DELETE /api/cases/{id}/files/{file_id}` 从"经理及以上"改为登录即可进、由 `main._case_file_denial` 把门：经理 / 管理员随时可以（原样）；其他人须是登记本人（`_may_edit_comments`，现查登记单）且过 `logic.registration_edit_block`（加了 `what` 参数，提示写 "The presentation files can only be changed while the case is Pending"）；上传完落库前按库里现状再查一遍（上传期间案例被定下来 → 409、删掉刚存的文件）。服务器文件库（Attach from server）、Final PPT 文件不变，仍只有经理 / 管理员。已确认的登记单再传文件的提示改为"在案例页（Pending 时）加，或找 Sourcing admin"。页面：Sourcing Presentation Files 卡片内容提成 `caseFilesBodyHtml(c, manage)`、放进 `#caseFilesSlot`；登记本人复用 Phase-57 的 `canEditRegistration` 答案（同一次询问），答"能"后连同 Edit Registration 按钮一起换上 Add files / Remove，并提示"加新版、删旧版、立即保存"；接线提成 `wireCaseFiles(keepEdits)`（编辑页上传时未保存的内容不丢，同前）。manager-quick-start 权限表与说明同步。

验证（2026-12-15）：pytest 698（新增 tests/test_phase58.py 3 项：登记本人传新版、删旧版，旧文件下载 404、决议不动；别人 403、未登录 401、404；定下来后登记本人 403 且提示 Pending、管理员照旧可加可删。test_files 的"案例页非管理员 403"改用别的账号）、前端回归 77（新增 1 条：登记本人在服务端答"能"后出现 Add files / Remove、没有服务器文件库，传新版、删旧版后按钮还在；定下来的案例、别人登记的案例只能下载；经理照旧有加、删、文件库）、滚动回归 17、ruff。

Spec: non-spec

## Phase-59: Follow-up 进展邮件按地区 / Family case 定向发送

Status: `awaiting-acceptance`

Description: 领导 2026-12-15（Teams 截图）："我们follow up actions 能不能不带上所有的manager；不然他们每天都会收到很多邮件，没有针对性的邮件太多会导致他们以后这个邮箱就直接忽略了；如果可以比如说filter NA的CASE, NA相关的才抄送William Shorter，AP相关的才抄送 Eric Wu, family case 才抄送 Phil Chen"。现状：服务器自动提醒 ON、Always CC 为空（用户 2026-12-15 截图），所以"发给所有 manager"的是 buyer 提交待办进展后的 "Follow-up feedback to approve" 邮件（代码写死发给全部 Manager + Sourcing admin）。问题清单已交用户找领导确认；用户同日定"先按照给的信息做"。默认：只改进展邮件（提醒不动）；按案例 Region（含多地区）与登记单 Family Case = Yes 匹配；在 Accounts 页给 Manager / admin 账号勾负责范围（AP / EU / NA / CLS / Family case / All cases），不另存邮箱；没人匹配时发给 Sourcing admin；谁能批准不变。

实现（2026-12-15）：负责范围记在账号上（`feedbackScope`，可选 AP / EU / NA / CLS / Family / All，`logic.FEEDBACK_SCOPES`），不另存一份邮箱名单——提醒设置（含 Always CC）会下发给所有页面，邮箱不放那里；账号列表只有 Sourcing admin 能看（`GET /api/users`）。`PUT /api/users/{email}` 收 `feedbackScope`（`UserUpdateIn`，按固定顺序去重，未知值 422）。`logic.case_submission` 从 `is_case_submitter` 提出来（拆分案例沿用原登记单）；`logic.case_feedback_tags` 取案例 Region 里的每个地区，登记单 Family Case = Yes 再加 Family；`logic.feedback_recipients`：在用的 Manager / Sourcing admin 里勾了 All 或范围对上的都发，一个都没有时发给在用的 Sourcing admin。`main.post_feedback` 改用它（原来是全部经理 + 管理员）。提醒（自动 / 手动）、批准权限、批准结果邮件都不变。页面：Accounts 表加 "Follow-up feedback emails" 列（只对 Manager / Sourcing admin 显示；下拉勾选，勾一项存一次，重画后保持展开），ⓘ 说明规则；manager-quick-start 同步。上线后部署说明：所有账号默认没勾，进展邮件先全部发给 Sourcing admin，需要 admin 在 Accounts 页给 William（NA）、Eric（AP）、Phil（Family）勾上。

验证（2026-12-15）：pytest 701（新增 tests/test_phase59.py 3 项：按 Region / 多地区 / Family / All 匹配、停用账号与普通用户不算、没人对上发 admin；拆分案例沿用原登记单的 Family；admin 设范围（去重排序、未知值 422、经理不能改）后 NA 案例的进展邮件只发给 William，admin 照样能批。test_feedback 原"通知全部经理"改为：没人勾 EU 时只发 admin，经理勾了 EU 后只发经理）、前端回归 77（Accounts 那条加：经理行显示 None，勾 NA、再勾 Family 各存一次、下拉保持展开、摘要 "NA, Family"）、滚动回归 17、ruff；临时实例 8063 实物：Accounts 页给 Eric 勾 AP，截图 `.playwright-mcp/phase59-accounts.png`。

待领导确认（用户会上问，答案可能改设计）：是否只指进展邮件、提醒要不要也按范围抄送；"NA 相关"是否按案例 Region；EU / CLS 由谁负责；没人对上时发 admin 是否合适；负责人自己要不要收全部。

Spec: non-spec
