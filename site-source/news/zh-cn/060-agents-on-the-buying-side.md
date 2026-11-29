---
no: 60
slug: agents-on-the-buying-side
date: 2026-11-29
category: 洞察
tags: 电商 · 智能体 · 黑色星期五 · 支付 · MCP
title: 智能体站到了“买方” — 在黑色星期五 131 亿美元的一天里，Adobe 写道 AI 带来的顾客“买得好 68%”，AWS 把“带预算的会话”交到智能体手里让它购买软件，Google 则把 2027 年 2 月起智能体进入 Workspace 的门收窄为两扇
summary: 同一周发布的四份文件 — Adobe 的黑色星期五统计、Salesforce 的 Cyber Week 预测、AWS Marketplace 的“智能体购买”公告、Google Workspace 的“智能体只能通过 MCP、CLI”规定 — 都是“买方”智能体的故事，但数的东西各不相同。我们把“AI 带来的顾客”“AI 影响的销售额”“智能体直接支付的款项”“智能体的入口规格”四列分开来读，并写下了运营电商、应用和 AI 网红的小团队本周要做的三件事。
---

本文由 AI（Claude）协助撰写，并经编辑审核。先说明利益关系。我们公司是 Anthropic 和 OpenAI 两家公司的付费客户，也在测试中使用 Google 和 Meta 的模型。我们自己就是店家一方 — 我们运营电商（Hangul Cups）、社区应用（CourtMate）和 AI 网红（Lia），所以第 1 节的“AI 带来的顾客”关乎我们自己的营收。第 3 节的 Google Workspace，我们也把 Gmail、Drive、Calendar 连接到 AI 工具使用，因此是当事方。我们与本文提到的 Adobe、Salesforce、AWS 没有广告或赞助关系。公司公布的数字标注为“公司公布的数字”，仅出自一家媒体的内容则一并注明其来源。本文不是对任何特定企业的投资意见。

前两篇写的是“卖方” — NO.58 写道，店家对进门的智能体首先要问的是“身份”；NO.59 写道，店家的智能体之门分为偏好、强制、邀请三层。本周则是另一边，**站在买方的智能体**的文件出了四份。黑色星期五（11 月 27 日）次日 Adobe 发布的统计、前一周 Salesforce 发布的 Cyber Week 预测、AWS 在 re:Invent 之前发布的“智能体购买软件”公告，以及 Google 写在开发者文档里的“2027 年 2 月 1 日起智能体只能通过 MCP 服务器或 CLI”的规定。四份看似在讲同一件事，但数的东西不同。先从这个差别写起。

## 1. 黑色星期五 — Adobe 数了“AI 带来的顾客”，Salesforce 提前数了“AI 影响的销售额”（事实，公司发布·媒体）

我们直接阅读了 Adobe 的两份官方文件。9 月 28 日的预测新闻稿（news.adobe.com）预测 11~12 月美国线上销售额为 2,751 亿美元（同比 +6.7%），黑色星期五 129 亿美元（+9.2%），Cyber Monday 151 亿美元（+6.2%），从感恩节到 Cyber Monday 的五天 475 亿美元（+7.4%）。这份文件定义“AI 流量”的方式是本文的关键 — **“从 AI 工具进入美国零售网站的点击”**，并预测整个季度 +130%，感恩节 +159%，黑色星期五 +95%，Cyber Monday +88%。依据是“美国零售网站 1 万亿次以上访问、1 亿个 SKU、18 个品类”的直接线上交易，消费者调查则是 7 月对 5,000 人进行的（公司公布的数字）。11 月 25 日版的 Adobe Digital Insights 报告页面（business.adobe.com）仍是预测值版本，另有“AI 流量 8 月 +127%”以及调查项目“在 AI 助手帮助下购买的商品退货可能性较低 69%”。

实测数据于 11 月 28 日（周六）发布，但**我们没有找到 Adobe 自己的新闻稿**，是两家媒体写了相同的数字。分别是 Reuters（Juveria Tabassum、Waylon Cunningham，11 月 28 日 — 我们直接阅读了刊登在 Yahoo Finance 和 WHTC 上的版本）和 CMSWire（Dom Nicastro，11 月 28 日）。黑色星期五美国线上销售额为 **131 亿美元，同比 +11.1%**（Reuters 的一个版本写作“11%”），超过了 9 月预测的 129 亿美元，卖得好的是电子产品、游戏和玩具（Adobe 数据，Reuters 叙述）。同一天的线下门店客流，按位置分析公司 PassBy 的统计为 −2.2%（约 9 亿 3,000 万次）（Reuters 转述，非 Adobe 数字）。AI 方面的数字 CMSWire 写得更详细 — 从 AI 聊天服务和 AI 浏览器进入零售网站的点击在黑色星期五 **+100%**（略高于预测的 95%，据称 2025 年黑色星期五的增长率为 +805%），AI 带来的访问**转化率比非 AI 访问（社交、付费搜索）高 68%**，2025 年这一差距为 38%，每次访问的销售额 +126%（2025 年 +74%），停留时间 +84%，每次访问页面数 +43%，立即跳出 −51%，加入购物车 +61%。还有 CMSWire 自己写下的保留 — **Adobe 没有公开 AI 流量占全部访问的百分比。** Reuters 把同一个 68% 写成了“聊天机器人、AI 浏览器流量的转化比一年前好 68%”。“相对非 AI”（CMSWire）和“同比”（Reuters）是两个不同的句子 — 由于未能打开 Adobe 原文，我们不确定哪一方准确。Forbes（Joan Verdon，11 月 28 日）报道的感恩节销售额和 AI 流量数字未能得到其他媒体证实，因此我们不再复述。

Salesforce 于 11 月 19 日发布的**不是结果而是预测**（直接阅读官方页面）。Cyber Week（11 月 24~30 日）全球线上销售额 3,570 亿美元（+6%）、美国 840 亿美元（+6%），其中 **“受 AI 和智能体影响”的销售额 758 亿美元 = 21%**，较 2025 年的 670 亿美元 +13%。零售网站来自 AI 的流量 +104%，年末流量的 20% 为“非人类”，参考过 AI 的购物者转化可能性为 2 倍。消费者调查方面，“有过个人智能体代为购买的经历”8%，“还没准备好把卡信息交给个人智能体”73%，“用过品牌的购物智能体”39%。依据是在“15 亿购物者、89 个国家”的购物指数上加入市场假设的预测（公司公布的数字）。**“影响”的定义在 2026 年的页面上没有** — 2025 年的结果发布（12 月 5 日，直接阅读）中有“AI 推荐影响了 20% 的订单”这一说明，而 2026 年是“销售额的 21%”，分母不同。同一个数字，Inc. 的一篇专栏（11 月 26 日）转述为“AI 智能体将花费 760 亿美元”，但 Salesforce 的句子是“受影响的销售额”，不是“智能体购买的销售额”（这就是本文不使用那种表述的原因）。Cyber Week 的结果尚未发布。

## 2. AWS Marketplace — 给智能体“带预算的会话”让它购买软件，并在结账环节留下了“人工确认”（事实，公司发布·媒体）

我们直接阅读了 AWS 的两篇官方博客（11 月 19 日）。Marketplace 博客“AWS Marketplace helps humans and agents buy, deploy, and transact”写道这是“配合 re:Invent 2026 推出的功能”（文中没有活动日期），核心是 **AI 智能体可通过 x402 协议和 Amazon Bedrock AgentCore 支付，以美元购买选定的商品，交易合并到现有的 AWS 账单中**。开发者“可以在智能体交易之前，在 AgentCore 支付中设置支出上限护栏”，所有交易可在 CloudTrail 中审计，商品发现则通过 AgentCore Gateway 的 Marketplace 连接器自动化。卖方需要在 Marketplace 上架并接入“AWS Marketplace x402 SDK”。同一篇文章里的“智能体模式”增加了结账智能体、信任智能体（安全审查，与 Drata、Vanta 合作）、部署智能体三个，这里写明：**“购买完成之前需要人工确认”**。采购政策可按金额标准、商品类型制定，并指定审批人和顺序，审批人无需 AWS 账户，通过电子邮件一次性验证码审批（提到与 Coupa、SAP Ariba 的集成）。“快速结账”从当天起在美国无需 AWS 账户，用电子邮件、社交登录和信用卡即可购买部分软件。没有客户数、交易数之类的数字，引用的数字只有 Gartner 的“采购周期 7~10 个月”“已发放许可证最多 25% 未使用”。

技术博客“Enable AI agents to pay for AWS Marketplace x402 products with Amazon Bedrock AgentCore payments”写出了**权限的形状**。AgentCore 支付于 8 月正式发布，支持 x402、MPP 方式的付费 API、MCP 服务器、网页内容支付，这次新增了“AWS Billing”作为支付方式 — “既不需要稳定币钱包也不需要 API 密钥”，以美元支付。流程如下（公司文件）。开发者为每项任务创建**带支出上限的支付会话**，只把会话 ID 交给智能体 → 卖家 API 返回 HTTP 402 和签名报价 → 智能体请求支付时，只在会话预算内签发授权令牌（约 5 分钟有效），**预算用尽则调用失败且不产生费用** → 获批卖家名单由 AgentCore 策略控制，可购买的商品范围由 Private Marketplace 收窄。发布时仅支持 x402 的“exact”方式（每次请求固定价格），每个卖家的首次购买生成合同，之后的用量每月异步计入 AWS 账单。示例代码的默认值是会话预算 0.05 美元、每次请求 0.02 美元。把两篇文章并排放在一起，**能读出一个空隙** — 智能体模式结账是“需要人工确认”，x402 会话路径是“预算内自主”，但自主路径是否也有逐笔购买的人工确认，两篇文章都没有写。是正式发布还是预览、哪些区域，也都没有写明。

媒体用另一种说法称呼这个空隙。Fortune（Wen Shao，11 月 19 日独家，直接阅读）写道“不等人工批准就**预先授权**（pre-authorize）购买的智能体”，但这个词是 Fortune 的表述，AWS 的文章里没有。AWS Marketplace 副总裁 Matt Yanchyshyn 的话是 — “公司给智能体购买特定商品的预算，并制定哪些购买要交给人的规则”，“如果某些商品类别让智能体 100% 独立购买也没问题，那就这样做”，护栏由买方决定。文章的统计数字来自 G2 的 6 月调查（39% 的 B2B 采购者把“选定供应商后的 IT 安全审查”列为最大的延误），不是 AWS 的数字。Constellation Research（Larry Dignan，11 月 19 日，直接阅读）根据对 Yanchyshyn 的采访写道，**“智能体模式的买家转化率为 6~7%”**（AWS 高管发言，官方文章中没有），以及信任智能体处理“1,000 家以上供应商、约 3 万 5,000 个中的 4,500 个商品列表”（Constellation 叙述） — 两者都仅一家来源。

## 3. Google Workspace — 2027 年 2 月 1 日起“智能体只能通过 MCP 服务器或 CLI”，每天 5,000 次，专用 OAuth 客户端（事实，公司文件·媒体）

我们读了 Help Net Security（Anamarija Pogorelec，11 月 26 日）的报道“Google 强制 Workspace AI 智能体使用 MCP 或 CLI 访问”，并直接打开了 Google 开发者文档的三页。文档的层级表中有日期和句子 — **2027 年 2 月 1 日：“访问 Google Workspace 数据的 AI 智能体或类似访问工具必须使用 Google Workspace MCP 服务器或 Google Workspace CLI”**，同一天“Workspace AI Tools Addendum”生效。**2027 年 4 月 1 日：计费与配额执行**，Gmail、Calendar、Drive 的 Scaled 层级 MCP 使用从第一次请求起计费。层级有两个 — Standard 免费，上限为“每个项目、每个产品每天 5,000 次”，超出则限流直到配额窗口重新打开。Scaled 需关联结算账户。Google 写道“只有不到 1% 的活跃开发者会超出 Standard”。这项规定的前提，是 5 月 1 日 Workspace 更新博客（直接阅读）中“将为所有智能体工具引入标准化层级模型”的预告，但那篇文章里没有 2 月的强制要求，只写了“管理员目前无需采取行动，API 访问在管理控制台 安全 > API Controls 中管理”。安全配置文档（11 月 26 日更新，直接阅读）的前提条件有两个 — 标记为“用于 AI 驱动的智能体”的**专用 OAuth 客户端 ID**，以及一项义务：**“必须对提示和响应进行恶意内容与提示注入的筛查”**（Google 的 Model Armor 或有文档记录的自有方案）。

Help Net Security 额外写的内容 — 一般应用可以继续使用现有 REST API、最小权限范围、敏感操作前的用户确认、管理员的审计与撤销、限时授权（计划中）、禁止永久保存原始 Workspace 数据或用于训练、30 天保留要求 — 我们在所读的三页 Google 文档中未能确认其原句，报道将其归于“Workspace AI Tools Addendum”。那份附加条款（workspace.google.com/terms/ai-tools）我们没有打开。“直接调用 REST 的智能体从 2 月 1 日起限制在 Standard 配额”和“可能要求审计等验证”这两句是在文档后半部分的摘要中看到的，保留为待确认项。违反规定会怎样 — 除配额限流和计费之外，账户停用之类的制裁在任何文档中都没有。

## 简短两则（事实，媒体·公司数据）

- **“握着钱包的智能体，责任归谁”** — Fortune 的评论（Shlomit Wagman，哈佛肯尼迪学院研究员、Integria AI 创始人，11 月 21 日，直接阅读）写道，即使在像 ChatGPT Wallet（NO.47）那样由人逐笔批准购买的结构中，智能体判断失误时的责任分配仍是空白，并提出了强制性规定、责任分配和“忠实义务”。数字只有虚构的“旅行预算 5,000 美元”，属于评论。这是从买方视角看 NO.59 中报道的那个空白 — 五家英国银行以“没有责任归属规则”为由拦住了智能体。
- **Ramp AI 指数** — ramp.com/data（直接阅读）的卡片显示“截至 10 月，美国企业 AI 采用率 56.8%，环比 +1.0 个百分点”（Ramp 客户的支付数据，科技行业偏向的保留与 NO.43、47 相同）。11 月 11 日的 11 月版文章这次没有打开。

## 把四份文件放在一起读（解读）

第一，**“AI 带来的顾客”“AI 影响的销售额”“智能体支付的款项”是三个不同的列。** Adobe 的 68%、100%、126% 都是“来自 AI 工具的点击”之后由人做出的行为，而这些点击占全部的百分比并未公开。Salesforce 的 758 亿美元是“影响”，定义没有写明。其中智能体直接付钱的只有 AWS 的 x402 会话，而那里还没有数字。NO.21 写过“比较数字之前先看计算方式”，本周这三者不仅计算方式不同，**所数的事件本身也不同** — 点击、影响、支付。就像 Inc. 专栏把“影响”转述为“智能体花的钱”一样，这些列一旦混在一起，就会变成“智能体商务 760 亿美元”这样的句子。在我们看来，Adobe 数字最有用的部分不是 68%，而是“AI 流量比非 AI（社交、付费搜索）更能停留、加购、购买”这一**行为的形状**，而且就连这一点，由于 Reuters 和 CMSWire 对 68% 的比较基准写法不同，等 Adobe 原文可以打开时也需要重新核对。

第二，**买方智能体的权限也有三种“形状” — 会话预算、获批卖家、人工确认。** 如果说 NO.57 中卖方（代码仓库）的审批文件写的是“从观察模式开始，自动合并要警告”，那么 AWS 在买方写下了同样的东西 — 带预算的会话（上限）、获批卖家名单（范围），以及结账时的人工确认（停顿）。三者之中，“停顿”是否也存在于自主路径，文档是空的，这是本周最重要的空白。Meta 的 Muse（NO.59）公司写的是“购买前请求批准”，ChatGPT Wallet（NO.47）是“逐笔人工批准”，而 AWS 的高管说的是“如果按商品类别 100% 自主也没问题的话”。消费者智能体正在以停顿为默认，企业采购智能体正在以上限为默认 — Salesforce 调查中的“还没准备好交出卡信息 73%”就是这一差异在消费者一侧的数字。

第三，**平台开始用规格收窄智能体的入口。** NO.58 中三大电信运营商和 Naver“挂断”了智能体的电话，NO.59 中 Cloudflare 建了“邀请”层。Google 是第三种方式 — 既不挂断也不邀请，而是**把入口定为两个（MCP 服务器、CLI），并给每个入口附上专用身份证（智能体用 OAuth 客户端）、每天 5,000 次的上限，以及“对进来的话和出去的话都要筛查”的义务。** NO.58 写过“店家首先要问的是身份”，Google 是把这个问题做成平台规格的第一个案例。这从两个方向触及我们。作为把 AI 工具接到 Workspace 上使用的“买方”，我们要在 2027 年 2 月之前确认这些工具从哪个入口进入；而当我们作为店家接待智能体时，“两个入口、专用身份证、每日上限、筛查”是值得照抄的规格形状。违反规定的后果只有“限流和计费”，这一点也值得记下 — 这是用价目表而不是制裁来收窄入口的方式。

## 如果是我们 — 运营电商、应用和 AI 网红的小团队本周要做的三件事（实战）

1. **在 Hangul Cups 的流量分析中增加一列“AI 引荐”。** Adobe 数的是“来自 AI 工具的点击”，我们也可以数同样的东西 — 把引荐来源（referrer）为 chatgpt.com、perplexity.ai、gemini.google.com、copilot.microsoft.com、claude.ai 等 AI 服务的访问单独归为一组，把 11 月 27 日~30 日四天的访问数、加入购物车、购买与非 AI 流量（社交、搜索）并排记录。样本只有几十条时，写上“样本小”，不写比例。是 0 条就写 0 条 — 那也是数字。只在 NO.42 的“从搜索来的顾客”表格所在的同一张表里加列，一个月后与 Adobe 的季度结算（1 月）比较形状。
2. **我们作为“买方”时的一页规则 — 会话预算、获批卖家、人工确认。** 我们也购买 API 额度、SaaS 和外包。借用 AWS 文件的形状写下三行 — ①允许智能体（或自动支付）的上限每项任务是多少 ②预先批准的卖家名单是什么 ③哪些品类无论金额大小都由人确认。在 NO.57 的权限表（读取/写入/执行）中增加“支付”一行，并如实记录目前所有支付都在“人工确认”一栏。开放自主支付时，要像 AWS 的示例那样从非常小的上限（每次请求几十韩元的量级）开始，并记录第一个月的失败次数（因超出预算而停下的次数） — 停下的次数为 0，说明上限太高或根本没有用。
3. **为接在 Workspace 上的 AI 工具制作一份“入口清单”。** 写下连接到我们 Gmail、Drive、Calendar 的全部 AI 工具（在管理控制台 安全 > API Controls 中确认），并向供应商问一句，每个工具从 Workspace MCP 服务器、CLI、直接 REST 中的哪个入口进入。到 2027 年 2 月 1 日前没有回复的工具，标记为届时断开的候选。这份清单直接成为 NO.54 的“进门智能体名册” — 把 Google 要求的“专用 OAuth 客户端、每日上限、筛查”三格用作我们名册的列，以后 CourtMate、Hangul Cups 接待智能体时可以把同一张表反过来用。Lia 的脚本里，以学习的语气放入“黑色星期五出现了 AI 带来的顾客买得更好的数字，但那些顾客占全部的百分之几，没有人写”，数字只以 reported 的形式加入。

## 这次没有选的

OpenAI 新闻室自 11 月 24 日的两篇科学文章（GPT-6 的蛋白质设计、Astra 的系外行星搜寻）之后没有新文章，Anthropic 新闻室自 11 月 20 日之后没有。Google 博客的 Gemini 4 Neon、Hydrogen“构建者案例”文章以及 Canvas、Photos 的说明属于公司宣传，只看了标题。Fortune 的 GoDaddy 评论（“智能体身份需要名称服务”，11 月 19 日）和 AT&T COO 的“智能体正在把流量转向上传方向”（11 月 17 日，OpenVault 第二季度家庭上传 +19.2%）留作 NO.58“身份”与基础设施的后续资料。Help Net Security 的六篇安全文章（SailPoint 2027 展望、CREST、Norton–Claude、ARTEX 等）按安全原则只看了标题，Reuters 的“瑞士政府：AI 智能体参与的攻击 5 起”（11 月 26 日）也只看了标题（reuters.com 打不开）。Techzine 的“公开代码可能扭曲 AI 基准测试”（智能体在公开代码上表现更好）在原论文可以打开时，是 NO.52、59 计分表的后续资料。SAP 裁员报道（内部人士转述）、Nvidia 芯片走私报道、加拿大算力基金、Next.ink 的 CPU 推理测试（Olala）、Signal 的智能体读取拦截（NO.53 后续资料）没有打开正文。Salesforce Cyber Week 结果和 Adobe Cyber Monday 统计若在 12 月 1~2 日发布，将作为后续写入。

## 本期未能确认的事项

- 我们没有找到 Adobe 黑色星期五 2026 实测新闻稿的原文。131 亿美元、+11.1%、AI 流量 +100%、转化 68% 是 Reuters 和 CMSWire 两家媒体作为 Adobe 数据转述的，**68% 的比较基准（相对非 AI 还是同比）两家媒体写法不同，我们不做确定。** AI 流量占全部访问的百分比，Adobe 没有公开。Forbes 报道的感恩节数字未能得到其他来源证实，因此我们没有写入正文。Adobe 的“在 AI 帮助下购买的商品退货可能性”调查，11 月 25 日页面（69%）与 CMSWire（“低约三分之一”，11 月 1,000 人调查）的数字和样本不同，两者都没有用作正文依据。
- Salesforce 的 758 亿美元、21% 是预测，且没有“影响”的定义。2025 年的“订单的 20%”和 2026 年的“销售额的 21%”分母不同。Cyber Week 的结果尚未发布。
- AWS 公告是否正式发布、区域、re:Invent 日期，两篇官方文章中都没有。x402 自主路径是否有逐笔购买的人工确认也没有。“预先授权”是 Fortune 的表述，“转化 6~7%”“1,000 家供应商、4,500 个商品列表”仅 Constellation 一家来源。G2 39%、Gartner 7~10 个月分别是各机构的数字，原始资料没有打开。
- Google 的“一般应用可继续使用 REST”“30 天保留”“敏感操作前用户确认”是 Help Net Security 的叙述，我们在所读的三页 Google 文档中没有找到相同的句子。Workspace AI Tools Addendum 正文以及 Help Net 引用的 Google Cloud 博客文章没有打开。“直接调用 REST 限制在 Standard 配额”“可能要求审计”是在文档摘要部分看到的。
- 任何一家公司的数字我们都没有复现。“如果是我们”的三行本周开始，结果写在下一篇。

## 一并阅读的文章

我们直接打开并核对了性质不同的来源。分为公司发布·官方文件、媒体报道、我们以前的文章三类记录。

**[公司发布·官方文件]**

- [Adobe: U.S. Holiday Shopping Season to Hit Record $275.1 Billion Online, Rising 6.7% YoY](https://news.adobe.com/news/2026/09/adobe-us-holiday-shopping-season-to-hit-record)（Adobe，9 月 28 日） — 英文，季度、黑色星期五、Cyber Monday 预测，“来自 AI 工具的点击”定义与 +130%/+95% 预测，依据（1 万亿次访问、1 亿 SKU）
- [2026 Holiday Shopping Trends, Statistics & Actuals](https://business.adobe.com/resources/holiday-shopping-report.html)（Adobe Digital Insights，11 月 25 日版） — 英文，8 月 AI 流量 +127%，调查 69%，仍为预测值版本
- [Salesforce Data: Record Cyber Week Expected to Deliver $75.8B in AI-Driven Sales](https://www.salesforce.com/news/stories/cyber-week-ai-sales-2026/)（Salesforce，11 月 19 日） — 英文，3,570 亿、758 亿（21%）、+104%、调查 8%/73%/39%、依据 15 亿购物者
- [Salesforce Data: AI and Agents Propel Cyber Week to Record $336.6B in Global Spend](https://www.salesforce.com/news/press-releases/2025/12/05/cyber-week-ai-agents-sales/)（Salesforce，2025 年 12 月 5 日） — 英文，2025 年实测 3,366 亿、670 亿、“订单的 20%”（用于比较）
- [AWS Marketplace helps humans and agents buy, deploy, and transact](https://aws.amazon.com/blogs/awsmarketplace/aws-marketplace-helps-humans-and-agents-buy-deploy-and-transact/)（AWS，11 月 19 日） — 英文，x402、AgentCore 支付、AWS 账单、支出上限护栏、智能体模式“需要人工确认”、审批政策、快速结账
- [Enable AI agents to pay for AWS Marketplace x402 products with Amazon Bedrock AgentCore payments](https://aws.amazon.com/blogs/machine-learning/enable-ai-agents-to-pay-for-aws-marketplace-x402-products-with-amazon-bedrock-agentcore-payments/)（AWS，11 月 19 日） — 英文，支付会话、支出上限、预算耗尽时失败、令牌约 5 分钟、获批卖家、Private Marketplace、exact 方式
- [Google Workspace standardized tiering model for agent tools and APIs](https://developers.google.com/workspace/guides/quota-usage-tiers)（Google Developers） — 英文，2027-02-01“MCP 服务器或 CLI”句子、Addendum、2027-04-01 计费、Standard 每日 5,000 次、“不到 1%”
- [Agent tools and security updates for Workspace developers](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html)（Google Workspace Updates，5 月 1 日） — 英文，“标准化层级模型”预告、管理员无需行动、API Controls
- [Configure security for Google Workspace MCP servers](https://developers.google.com/workspace/guides/configure-mcp-security)（Google Developers，11 月 26 日更新） — 英文，“用于 AI 驱动的智能体”OAuth 客户端、提示注入筛查义务、Model Armor
- [Ramp Economics Lab — 数据页面](https://ramp.com/data)（Ramp） — 英文，截至 10 月 AI 采用率 56.8%、+1.0 个百分点卡片

**[媒体报道]**

- [US Black Friday online spend rises 11% to a new high of $13.1 billion](https://whtc.com/2026/11/28/black-friday-online-shopping-rises-to-13-1-billion-in-the-us-adobe-analytics-data-shows/)（Reuters，WHTC 刊载版，11 月 28 日） — 英文，131 亿、超出预测、“转化比一年前好 68%”、PassBy −2.2%、Cyber Monday 151 亿
- [US Black Friday online spend rises 11% to a new high of $13.1 billion](https://finance.yahoo.com/markets/articles/black-friday-online-shopping-rises-140859722.html)（Reuters，Yahoo Finance 刊载版，11 月 28 日） — 英文，+11.1%、BNPL Cyber Monday 10.9 亿预测
- [Adobe Black Friday Data Shows Chatbot Shoppers Outbuy Everyone Else](https://www.cmswire.com/digital-experience/who-won-black-friday-conversions-ai-in-a-landslide/)（CMSWire，11 月 28 日） — 英文，AI 流量 +100%、“相对非 AI 68%”、每次访问销售额 +126%、购物车 +61%、“AI 占比未公开”
- [Black Friday Isn't Dead, But Definitely Different As AI And Online Grow](https://www.forbes.com/sites/joanverdon/2026/11/28/black-friday-isnt-dead-but-definitely-different-as-ai-and-online-grow/)（Forbes，11 月 28 日） — 英文，感恩节数字（未经其他来源证实，未用于正文）
- [Exclusive: AWS Marketplace head on letting AI agents shop for software](https://fortune.com/2026/11/19/aws-marketplace-rolls-out-ai-agents-to-shop-for-software-autonomously/)（Fortune，11 月 19 日） — 英文，Yanchyshyn 发言、“预先授权”（媒体表述）、G2 39%
- [AWS Marketplace adds bevy of agentic commerce agents, removes approval friction for purchases](https://www.constellationr.com/insights/news/aws-marketplace-adds-bevy-agentic-commerce-agents-removes-approval-friction-purchases)（Constellation Research，11 月 19 日） — 英文，“转化 6~7%”、1,000 家供应商、4,500 个商品列表（仅一家来源）
- [Google mandates MCP or CLI access for Workspace AI agents starting February 2027](https://www.helpnetsecurity.com/2026/11/26/google-ai-agent-security-requirements/)（Help Net Security，11 月 26 日） — 英文，一般应用保留 REST、专用 OAuth、30 天保留（报道叙述）
- [Your AI agent has a wallet. Who answers for its decisions?](https://www.fortune.com/2026/11/21/chatgpt-wallet-ai-agents-payments-liability-mandates/)（Fortune 评论，11 月 21 日） — 英文，责任分配、“忠实义务”提议
- [AI Agents Could Spend $76 Billion This Cyber Week. They Can't See Your Brand.](https://www.inc.com/michael-tasner/ai-agents-76-billion-black-friday-brand-visibility/91443182)（Inc. 专栏，11 月 26 日） — 英文，把“影响”转述为“智能体支出”的案例（作为反例引用）

**[我们以前的文章]**

- [每周 AI 新闻 — Meta 的智能体把 15 家英国店铺的名字写进公告后进了门，店家的智能体之门分三层](https://www.apholdings.kr/ko/news/weekly-2026-11-28/)（AP News NO.59）
- [关过门的店家坐到了谈判桌前，三大电信运营商和 Naver 挂断了智能体的电话 — 首先要问的是“身份”](https://www.apholdings.kr/ko/news/agent-door-talks-and-hung-up-calls/)（AP News NO.58）
- [批准按钮到了智能体手里 — 权限的三种形状](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/)（AP News NO.57）
- [智能体走到了支付按钮前 — 店家要决定的是四种门中的一种](https://www.apholdings.kr/ko/news/agent-doors-checkout-and-handback/)（AP News NO.55）
- [四家中已有一家在运行智能体 — 名册和事故日志，这两页先行](https://www.apholdings.kr/ko/news/agent-roster-and-incident-log/)（AP News NO.54）
- [每周 AI 新闻 — Google 在五天内换了三个模型和搜索，OpenAI 把钱包交到了智能体手里，United 把“顾客的智能体”拦在门外](https://www.apholdings.kr/ko/news/weekly-2026-11-14/)（AP News NO.47）
- [顾客不能带自己的智能体进来 — Amazon、Airbnb、Ramp](https://www.apholdings.kr/ko/news/every-platform-builds-its-own-agent/)（AP News NO.43）
- [从搜索来的顾客正在减少](https://www.apholdings.kr/ko/news/when-search-visitors-stop-coming/)（AP News NO.42）
- [比较数字之前先看计算方式](https://www.apholdings.kr/ko/news/count-before-you-compare/)（AP News NO.21）
