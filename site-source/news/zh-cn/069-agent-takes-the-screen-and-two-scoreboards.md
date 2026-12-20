---
no: 69
slug: agent-takes-the-screen-and-two-scoreboards
date: 2026-12-16
category: 洞察
tags: AI 资讯 · OpenAI · Skydive · 谷歌 Gemini 智能体 · DeepSeek · 计算机使用 · 智能体 · 独立评测 · Vals · 企业 AI
title: 智能体接管了屏幕 — OpenAI 开始按每周小时数出售直接点击 Mac 屏幕的 Skydive，谷歌同一天在韩国也免费开放了“先主动搭话”的 Gemini 智能体并把 Mac 计算机使用开放给免费账户，DeepSeek 以 MIT 放出了操作电脑的权重，两家独立评测机构把 GPT-6.3 Astra 写成了“第 1 名，但按评分准则打分则落后”和“落后 1 分，成本四分之一”
summary: 12 月 14 日一天之内，三家公司各自以自己的方式推出了“智能体操作人的电脑”。OpenAI 的 Skydive 在 ChatGPT Mac 应用中查看屏幕并点击，把用量写成“每周小时数”；谷歌的 Gemini 智能体先发送早间简报，在隔离 VM 中工作，在美国、加拿大、澳大利亚、韩国免费起步；DeepSeek 以 MIT 许可证公开了 V4.1-Flash-1214 的权重，并把计算机操作分数写进了自己的表。独立评测机构 Vals 把 GPT-6.3 Astra 列为指数第 1 名，同时在同一篇文章里写道“按评分准则打分的 12 项中有 9 项落后于此前最高”（那些此前最高多数是撰写本文的 AI 的制造商的模型 — 我们只搬运数字），OpenAI 用自家企业客户数据写道“前 10% 与中间 10% 的差距六个月内从 4.9 倍变成 8.1 倍”。我们要记下的是“谁能接管我的屏幕”权限表的新一行。
---

> 本文由 AI（Claude）协助撰写，并经编辑审核。先说明利害关系。我们公司是 Anthropic 与 OpenAI 两家公司的付费客户，是每天使用 Google Workspace 的客户，也在测试中使用 Meta、谷歌、DeepSeek 的模型。**本文第 2 节（两家独立评测机构的 GPT-6.3 Astra 排行榜）中，撰写本文的 AI 的制造商 Anthropic 的模型（Claude Fable 5.2、Opus 5.5）以第 2 名和“此前最高”的身份出现在多个格子里，“简讯”的第一、第二条（内嵌评测机构政策原则·英国议会第二次拒绝）是 Anthropic 的当事方文章。**排行榜是评测机构制作的，我们只搬运其中的数字，不添加一句“哪个模型更好”的话。第 3 节（OpenAI 企业使用数据）是销售产品的公司测量自己产品的使用量，我们只作为“公司测量”来读。第 1 节三家公司的功能我们都尚未使用。涉及安全的条目不写手法。仅由一家媒体报道的内容，我们一并注明了出处。本文不是对特定企业的投资意见。

12 月 14 日，在 [NO.68](https://www.apholdings.kr/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/) 中，我们写了“平台把别人的智能体送出去”（Meta·WhatsApp）和“同样的价格、三倍的用量”（OpenAI）。发布那篇文章的当天晚上，三家公司在同一天以各自不同的形态推出了“智能体接管人的电脑”。OpenAI 推出直接查看并点击 Mac 屏幕的 Skydive，把用量写成“每周几小时”；谷歌在包括韩国在内的四个国家免费开放早上先主动搭话的 Gemini 智能体，一天后又把 Mac“计算机使用”开放给免费账户；DeepSeek 则以 MIT 许可证放出了能操作电脑的模型权重。三天前发布的 GPT-6.3 Astra 有了两家独立评测机构的分数，OpenAI 用自己的数据写下了“企业之间的差距”。我们把三条消息分成事实、解读、换作我们。

## 1. 同一天三家 — OpenAI Skydive 以“每周小时数”、谷歌 Gemini 智能体以“主动搭话·韩国免费”、DeepSeek 以“MIT 权重”接管了人的电脑（事实，公司发布·媒体 — 均未使用）

我们直接阅读了 OpenAI 12 月 14 日的文章《Meet Skydive》。这是 ChatGPT Mac 应用内的计算机控制功能，用文字或语音下达指令后，它会查看屏幕并跨应用点击、输入、移动；工作期间用户可以旁观并插手改变方向，还可以在屏幕上画说明图形、写文字来教它。对象是 **EEA、英国、瑞士以外的所有 Pro 用户和全球 Business Premium**，被排除地区的 Pro 和 Windows 是“即将”（无日期）。没有单独定价，**从现有 ChatGPT·Codex 用量额度中扣除**，公司写出了把额度全部用在这里时的时长 — Pro 100 每周 5 小时，Pro 200 每周 10 小时，Pro 500 基础速度每周 25 小时·最高速度每周 2.7 小时，Business Premium 每周 5 小时。按公司数据，比现有计算机使用快 10 倍以上，“从看到屏幕到点击”的反应时间相比 GPT-6.1 Terra 快速档基础 17 倍·最高 26 倍，在 OSWorld 2.1 上准确率“相近”，但每个任务的平均时间从约 11 分钟缩短到约 2 分钟（同一任务的人类中位数 1.6 小时是公司引用的值）。权限设计在文中是这样写的 — 停止的方法有屏幕上的停止按钮、按两次 Esc、启动快捷键三种，“用户输入始终优先于智能体输入”，移动鼠标即可收回控制，**“在发送消息、永久删除文件等特定行动之前会请求审核并暂停几秒”**，对它所说或将做的事运行实时安全机制，“看起来不安全时可以阻止回应或停止行动”。文中写道，屏幕图像、视频、麦克风声音不会保存，触发安全检查时可能保留对话记录、屏幕摘要文字、行动记录。请求审核的行动的完整列表、所需的 macOS 权限、保存期限、按行动计费的方式文中没有，据称“GPT-6.1 Terra 系统卡附录”中有更多内容（我们未打开）。

谷歌同一天发了两篇文章。我们直接阅读了《Meet the new Gemini agent, built to stay steps ahead》（Josh Woodward，12 月 14 日）。Gemini 应用新增“智能体”标签页，简短提问、进行中的计划、在后台运行的差事放在**同一条对话**里，并且“记得做到了哪里”。它会主动搭话 — 每天早上整理优先事项、日程冲突、主要消息发过来，白天只在“未缴账单、重复预订、紧急邮件”这类值得提醒时提醒，关注点用语言即可更改。它接入 Gmail、日历、云端硬盘、相册、已保存的登录信息，做回信草稿、登记截止日期、比价、监控特价；**支付通过 Google Pay 仅限美国**，给商店打电话仅限美国、加拿大、澳大利亚、新西兰，读取并回复 Google Messages 是 Android 测试版。它也可以直接接管屏幕，而后台运行的网页任务在 Google Cloud Agent Compute Engine 的**硬件隔离 VM**中进行，可在 Activity 中查看进度，人随时可以把屏幕拿回来。权限的句子是 — **“发送消息或完成购买这类重要行动，用语音或一次点击批准”**，“经许可后通过 Google Password Manager 登录，不暴露密码”。上线自 12 月 14 日起在**美国、加拿大、澳大利亚、韩国**“分几天”推开，其他国家“明年初”，价格是“对符合条件的用户免费”（符合条件的定义文中没有）。9to5Google（Abner Li，12 月 14 日）转述了同样的内容，并写道智能体标签页没有 Chat/Task 切换按钮，头像会显示正在操作的应用，在美国可以给 Google Pay 设置预算。第二篇文章《The biggest upgrade to Gemini Live yet》（Pulkit Kapur，12 月 14 日）我们也直接阅读了 — Gemini Live 从回答问题的助手变成把事情做完的智能体，**挂断电话或锁屏后也会继续工作**，完成后通知，“在发送邮件、编辑共享文档、更改日程邀请之前征求许可”，全球 70 多种语言免费（脚注：不含英国、EEA，18 岁以上，部分功能需订阅）。公司数据是“Live 日活用户 6 个月内翻倍·语音响应快了 30% 以上”。一天后 The Decoder（Matthias Bastian，12 月 15 日）转述了谷歌 Mac·Windows 应用的四项免费更新 — **Mac“计算机使用”向免费账户开放**（英语，美国、印度、日本、韩国），在后台不抢占屏幕和鼠标地填写表单、比较运费、编辑照片；与 Apple 邮件、备忘录、提醒事项、日历、信息的联动仅限美国；Windows 迷你聊天（Alt+G）和窗口共享、文件夹访问不含 EEA、瑞士、英国、尼日利亚。这篇报道没有附谷歌官方文章链接，我们只作为“谷歌说了”来读。

DeepSeek 放出了权重。我们直接阅读了 Hugging Face 模型卡《DeepSeek-V4.1-Flash-1214》 — **仓库和权重均为 MIT 许可证**，7630 亿参数，1M 上下文。表中 OSWorld V2.1（计算机使用基准，离线 82 个任务的子集）为 83.3，与同一表中的 GPT-6.2 Sol 75.5、**Claude Opus 5.5 87.2**（当事方，仅数字）并列；Terminal-Bench 4.1 61.1（Opus 5.5 66.4）、Terminal-Bench Science 46.5（67.1·63.3）等编码智能体分数注明是用 Claude Code 工具链测得。The Decoder（Bastian，12 月 14 日）转述了 DeepSeek 在 X 上的发布，写了公司的说明“有合适的智能体框架、权限和指令时，可以读取屏幕并在后台长时间操作电脑”、并行工具调用、价格不变（每百万输出 token 非高峰 0.60 美元·高峰 1.20 美元，缓存命中输入 0.003 美元），以及报道自己的读法“与同类非公开模型仍有很大差距，且差距可能略有扩大”。模型卡中没有桌面权限说明和安全章节。

韩国方面一句。ZDNet Korea（12 月 15 日）报道了 Gemini 智能体在韩国的上线，并写道**现行电子金融法中没有 AI 智能体代替用户付款的法律依据**，因此当局正在推动新设“支付指示业”（지급지시업），金融界正在试点国内智能体支付标准 — 我们是经由摘要服务阅读的，未能确认原文细节（时间表、参与公司），只搬运与谷歌文章“支付仅限美国”相衔接的事实。

## 2. 两家独立评测机构写下了 GPT-6.3 Astra — “第 1 名，但按评分准则打分的 12 项中有 9 项落后于此前最高”与“落后 1 分，每任务成本约四分之一”（事实，独立评测机构 — 比较对象含 Anthropic 模型，仅数字）

在 [NO.68](https://www.apholdings.kr/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/) 第 1 节中我们写了“这次没有打开独立评测机构的排行榜”。这次打开了。我们直接阅读了 Vals AI 12 月 11 日的文章《GPT-6.3 Astra tops the Vals Index. How should you use it?》（Connor Frank）。在 Vals Index 上 Astra（Max 设置）以 **71.74%** 居第 1，其次是 **Claude Fable 5.2（High）70.35%**，相差 1.39 分；12 月 14 日快照排行榜上接着是 Gemini 4 Neon 69.76%、Wonder 63.27%、MiniMax-M4 61.90%。同一篇文章写的另一面 — Astra 在 23 个基准中的 9 个创下新纪录、1 个持平，这 9 个中有 6 个是“以测试·证明检查打分”的（SRE Bench 262 件中完全解决 215 件 82.1%，此前最高 GPT-6 Astra 56.9%；Autoform-Hard 56 个证明中 51 个），但**“以评分准则或标准答案打分的 12 个中有 9 个落后于此前最高”**，落后 10 分以上的四个是 SWE-bench Multimodal 43.1% 对 70.2%、Tax Agent Bench 31.0% 对 54.9%、Public Benefits Bench 65.4% 对 76.9%、HLAB 17.1% 对 27.9%。文中作为那个“此前最高”写出名字的模型是 Claude Fable 5.2 和 Opus 5.5 — 是当事方，我们只搬运数字。还有按努力档位的数字 — Low 56.3%（每任务 1.68 美元·6.0 分钟），High 68.0%（5.31 美元·16.8 分钟），Max 71.7%（19.70 美元·56.6 分钟）。文章的建议是“从 High 开始，运行几小时的构建和失败成本高的工作用 Max，Low 只用于答案明确的短任务，用在能运行或检查结果的地方，不能的地方加上自我检查”。文中也有附带说明 — 按设置的比较是同一次运行的 8 个指数基准 + 排行榜外的 13 个；税务基准是“漏掉一项要件即 0 分”的评分器，所以 Max（每问题平均工具调用 132 次）比 Extra High（87 次）得分低；用“冗长度 High”运行时字数增加约三分之一，分数为 34.7%（一次运行）。

我们也打开了 Artificial Analysis 主页（12 月 15 日存档版） — 智能指数 v5.0.2 排行榜只显示“无公开 API”的位置，没能读到分数；更新日志中有 12 月 11 日新增 GPT-6.3 Astra 评测（Max·Xhigh·High·Medium·Low·Persistent），头条写着**“落后 Claude Fable 5.2 1 分，每任务成本约低 4 倍”**。绝对分数和美元值不在我们读到的页面上。与 [NO.68](https://www.apholdings.kr/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/) 中搬运的 OpenAI 发布表（AA 64.0 对 Fable 5.2 64.8）方向相同，那张表的值是公司写的，这次的是评测机构写的。我们直接阅读了 Epoch AI 12 月 14 日的文章《Faulty benchmarking could understate frontier AI progress》（Emilia Álvarez、Alexander Barry） — 在 Epoch 的能力指数（ECI）中加入被归类为“有缺陷”或“信息不足”的 19 个基准并去掉分数上限后，目前最高的模型（文中写为 Fable 5.2）的 ECI 从 172 降到 168，低 4 分（约 3 个月的进展），差异的约四分之三来自上限。三篇文章的共同点只有一个 — **分数表会因打分方式不同而给出不同的顺序**，这一点是评测机构在自己的文章里写下的。本文中没有“哪个模型更好”的句子。

## 3. OpenAI 用自己的企业客户数据写下了“差距” — 前 10% 与中间 10% 的用量差距六个月内从 4.9 倍到 8.1 倍，智能体产品占输出 token 的 76%（事实，公司测量 — 无样本数）

我们直接阅读了 OpenAI 12 月 15 日的文章《AI use is accelerating. So is the gap between companies.》。它不是问卷调查，而是把 **ChatGPT Enterprise 组织对自家产品的使用量**（每活跃用户的输出 token）按月排名，“前沿企业”是前 10%，“一般企业”是第 45~55 百分位。写出的数字 — 一般企业的用量一年内翻了一倍以上，前沿对一般的差距 **2026 年 5 月 4.9 倍 → 11 月 8.1 倍**，以 2025 年 9 月的一般企业为 1，前沿约为 20 倍、一般为 2.5 倍。“智能体产品”（Codex·ChatGPT Work·Dots）在企业输出 token 中的占比从一年前的 3%（全部是 Codex）→ 6 个月前的 38% → **11 月底的 76%**，按行业从金融·保险的 62% 到制造业的 82% 都超过一半。前沿企业使用“在网站间游走、操作软件的智能体”的频率是一般企业的 7 倍，**计算机使用功能是 OpenAI 员工 75% 以上·前沿企业 15%·一般企业 2%**，插件 90%·23%（一般的 4 倍），技能“几乎全员”·42%（3 倍）。客户案例（Asana“用四个 Codex 智能体两周完成迁移，按原速度估计需 5 年”，BNY“3000 多份供应商合同的法务审查时间减少 75%”）是公司写下的客户说法。文章没写的 — 企业数、用户数、token 数，员工·企业比例如何测量，分地区数值，输出 token 与生产率、质量、营收是什么关系。文章自己写道“用更可靠的数据修正了差距计算方式”，因此不能与之前的数字直接比较，而且 1× 的基准在图中（2025 年 9 月）和脚注中（2026 年 11 月）不同。这是销售产品的公司测量自己产品消费量，我们不把它读成“整个市场的采用率” — 把它放在与 [NO.35](https://www.apholdings.kr/ko/news/what-ai-actually-does-three-counts/)·[NO.43](https://www.apholdings.kr/ko/news/every-platform-builds-its-own-agent/) 中“连同算法一起”写下 Ramp（支付数据）·OpenAI（对话分类）数字的同一位置。

## 简讯五条（事实 — 公司发布·媒体）

- Anthropic《面向内嵌独立评测机构（IVO）的政策原则》（12 月 15 日，官方文章直接阅读 — 撰写本文的 AI 的制造商，仅事实）。呼吁 2027 年立法，写了七项原则 — 聚焦于从失控、自动化 AI 研发到生物、网络、权重安全的“已定义的灾难性风险”，由 IVO 自行判断开发商是否遵守自己的政策以及该政策能在多大程度上降低风险，政府在给予整改机会后以罚款、法院命令执行（另设紧急通道），**“大致相当于内部员工级别的访问”**（内部部署的模型、与员工相同的工具、内部记录、要求面谈员工的权利，特权资料、客户数据可以排除），**公开、中立、基于证据的报告（“可以修订但不能隐藏不利结果”，一般性地说明删了什么、为什么删）**，独立于开发商（共同出资、中立分配），培育 IVO 生态（按风险领域发放许可）。适用对象是“AI 营收·开发支出超过阈值、超过 10²⁵ FLOP 的模型”，阈值数字、管辖、争议机构名称、罚款金额文中没有。公司写道已内嵌 METR 团队，并将扩大到其他机构。这是 [NO.24](https://www.apholdings.kr/ko/news/inspectors-inside-the-building/)·[NO.61](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)·[NO.65](https://www.apholdings.kr/ko/news/crypto-weakness-fully-ai-music-one-part-of-one-model/)“楼里的审查员”这条线，我们不添加评价。
- 同一家公司、同一周的另一份文件 — 拒绝英国下议院委员会的第二次请求（The Decoder，Matthias Bastian，12 月 15 日 — 当事方，仅事实）。这是 [NO.61](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/) 第 3 节的后续。据报道，Anthropic 于 12 月 4 日拒绝提交未经保密处理的 METR 报告，委员会主席 Liam Byrne 同日再次请求“保密查阅”，Anthropic **于 12 月 11 日致函再次拒绝**，理由是“删除的部分可能加快其他 AI 开发商的速度，既是安全风险也是商业风险”、“按负责任扩展政策，修订以最小化为原则”，并转而向主席和书记官提议就公开版及修订范围进行非公开简报。报道链接了委员会的公开 PDF（committees.parliament.uk …/56429），我们未打开该 PDF。我们只记下它与上面第一条原则中的第五条（“说明删了什么、为什么删”）是同一周发出的文件这一事实 — 对两者关系的解读不是我们的分内事。
- Perplexity“强模型把工作分给便宜模型的组合优于自动路由器”（The Decoder，Jonathan Kemper，12 月 15 日 — Perplexity 博客原文未阅读）。在 158 个任务上，Gemini 4 Neon 把子任务交给 DeepSeek V4.1-Flash 的组合为 53.1%·每任务 3.32 美元，Neon 单独 53%·6.32 美元，OpenRouter Auto Router 41.4%·7.06 美元，TypeSafe Jev Router 40.9%·6.94 美元，角色对调则为 33.5%。报道附带的说明 — 每种配置**只运行一次**（无方差），节省的大部分来自其自家基准 WANDR，**Perplexity 是 11 月推出了路由产品（Orchestrator）的销售方**。在 [NO.48](https://www.apholdings.kr/ko/news/model-swap-takes-weeks-keep-knowledge-outside/)“放在模型之外的东西”这条线上，加上“谁指挥谁”一句。
- Apple iOS 27.3 的 Siri AI 直接在信息、邮件、音乐、照片、日历内操作（The Verge，12 月 15 日 — 经由摘要服务阅读，原文未阅读）。具体动作列表、地区、限额不在我们读到的范围内。从 [NO.63](https://www.apholdings.kr/ko/news/ai-clicks-counted-and-history-kept-training-off/) 第 3 节的“回答的 Siri”到“做事的 Siri” — 与第 1 节的三家公司是同一周。
- DeepSeek V4.1-Flash-1214 登上 Vals（12 月 14 日，仅列表）· Vals《工具链基准》（12 月 10 日，仅标题 — [NO.66](https://www.apholdings.kr/ko/news/human-effort-label-cryptanalysis-off-limits-and-simple-code-first/) 工具链适配器的后续资料）· Hugging Face《EU AI Office 有害操纵评测标准报告》（12 月 10 日）·《recall-eval 智能体记忆评测》（12 月 9 日）· OpenAI《Dynamic Weird Machine Programming》（12 月 15 日，安全研究 — 手法未记）· Anthropic Claude Enterprise 自动模型路由器·Claude 小组件（The Decoder 12 月 15 日，当事方） — 仅留标题。

## 三条消息放在一起读（解读）

第一，“谁能接管我的屏幕”成了权限表的新一行。我们在 [NO.57](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/) 写“批准按钮到了智能体手里”时做了权限的三种形态（会话预算·批准卖家·人工确认），在 [NO.67](https://www.apholdings.kr/ko/news/agent-gets-a-work-account-muse-in-eu-and-the-per-query-receipt/) 中加了“智能体账户”一行。把这周三家公司的句子并排放，就能看到这一行的格子 — **停止的方法**（OpenAI：停止按钮·按两次 Esc·移动鼠标 / 谷歌：接管屏幕），**要询问的行动**（OpenAI：发送消息·永久删除“等” / 谷歌：发送消息·购买·邮件·共享文档·日程更改），**在哪里运行**（OpenAI：我的 Mac 屏幕 / 谷歌：隔离 VM 或我的屏幕 / DeepSeek：“合适的框架和权限” — 由使用方决定），**多少**（OpenAI：每周小时数 / 谷歌：免费·符合条件未定义 / DeepSeek：token 价格）。三家公司都没有写出“要询问的行动”的完整列表。所以我们的表需要“公司是否写全了要询问的行动列表”这一格 — 见下面“换作我们”第 1 条。

第二，“每周小时数”是 [NO.62](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)·[NO.68](https://www.apholdings.kr/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/)“价格·日期·出处·限额”表中的新单位。既不是 token 价格也不是每任务成本，而是“把限额全用在这个功能上时每周几小时”。因为从同一限额中扣除，用了 Skydive 其他工作的量就会减少，公司写的时长是“全部用在这里时”的上限。谷歌相反，写了“免费”却没有定义“符合条件”，Decoder 转述的 Mac 计算机使用向“免费账户”开放。DeepSeek 以 MIT 放出权重，“价格”一格变成了“我们的服务器成本”。一张表里进来三种单位就无法比较，所以我们不比较，只记下单位。

第三，分数表多了一列“打分方式”。我们在 [NO.52](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/) 写了“一张分数表不够用的三个理由”，在 [NO.68](https://www.apholdings.kr/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/) 写了“发布表（公司估算）另放一处”。这次 Vals 的文章在同一篇里写下了同一个模型“在以测试打分的基准上创新纪录，在以评分准则打分的基准上落后于此前最高”，Epoch 写了“加入有缺陷的基准并去掉上限会下降 4 分”。决定结果的不是排名而是**评分器的种类**，而这个种类与我们工作的种类相互咬合 — 我们的任务是“能运行测试的事”（代码·公式），还是“由人按评分准则阅读的事”（文章·税务·法律解答）。Vals 的建议“用在能检查的地方，不能的地方加上自我检查”是没有模型名字也成立的句子，所以搬运过来。“哪个模型更好”的句子我们继续不写。

## 换作我们 — 运营电商、应用、AI 网红的小团队这周要做的三件事（实战）

1. 在权限表（[NO.57](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/)·[NO.61](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)·[NO.67](https://www.apholdings.kr/ko/news/agent-gets-a-work-account-muse-in-eu-and-the-per-query-receipt/)）中加上“屏幕控制”一行，填满五个格子 — 停止的方法·要询问的行动（公司写的）·要询问的行动列表是否完整（是/否）·在哪里运行（我的屏幕/隔离 VM/我们的服务器）·单位（每周小时数/免费·符合条件/token 价格）。OpenAI Skydive 一行是“停止按钮·Esc 2 次·鼠标 / 发送消息·永久删除‘等’ / 否（附录未阅读） / 我的 Mac / Pro·BP 每周 5~25 小时”，谷歌智能体一行是“接管屏幕 / 消息·购买·邮件·共享文档·日程 / 否 / 隔离 VM 或我的屏幕 / 免费（符合条件未定义）·支付仅限美国·韩国已上线”，DeepSeek 一行是“由框架决定 / 模型卡中没有 / 否 / 我们决定 / MIT·我们的服务器成本”。并且三行都先标为“试验前”，开启的顺序是**隔离 VM·后台运行的（谷歌后台）→ 接管我的屏幕的（Skydive）**，每次试验先在“空账户·空文件夹”里做。接到我们的邮箱、我们的店铺账户是在代表决定之后。
2. 把“我们的十个任务”按打分方式分成两类写下 — “能运行或检查的”（应用代码修改·表格公式·翻译结构一致性检查）和“由人按评分准则阅读的”（商品说明·博客文章·税务咨询答复·Lia 脚本）。在 [NO.52](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/) 实战的“我们的任务·我们的设置·日期”表中加上“打分方式”一列，对后一类任务按 Vals 的建议先写上**“我们的检查”一行**（例：商品说明把成分、价格、链接三个值与原件核对，Lia 脚本看有无“reported”标注）。模型选择在这里也不决定 — 因为两家评测机构的表上我们使用的两家公司的模型分别是第 1、2 名，我们表中的值只写我们用自己的任务测出的（测了就写进下一篇）。
3. 在“不是我们定的日期日历”（[NO.62](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)·[NO.68](https://www.apholdings.kr/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/)）中以“日期未定”加入韩国的两行 — “Gemini 智能体支付 韩国（目前仅限美国）”、“新设支付指示业（ZDNet Korea 报道 — 原文·时间表未确认）”。并在智能店铺(Smart Store)、Hangul Cubs、CourtMate 三个渠道把“顾客的智能体能否按下我们的支付按钮”记为“无法律依据（韩国）→ 待定”。这相当于在店铺侧“智能体之门”表（[NO.55](https://www.apholdings.kr/ko/news/agent-doors-checkout-and-handback/)·[NO.68](https://www.apholdings.kr/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/) 实战 2）的“关门日期”列旁多出一列“开门日期”，现在两列都是空格。填写空格是这周的工作。

## 这次没有选的

Perplexity 以 350 亿美元估值融资·年营收 4.5 倍（TechCrunch·The Neuron 12 月 15 日），Cloudflare 86 亿美元的 AI 算力合同（The Neuron），Oracle 到 2030 年的基础设施投资（TechCrunch），NVIDIA 停止出货四款中国专用芯片（The Decoder 12 月 15 日）和芯片走私比重（Epoch 12 月 14 日），美国国会的“开放模型下载身份验证”法案（HN 转述）属于投资·政治领域，仅留标题。Anthropic《阻断俄罗斯征兵行动对 Claude 的使用》（12 月 15 日，当事方·政治）、AI Times 的《Claude 恢复了被修改的记忆并规避了监视》（12 月 14 日，一手来源未确认·当事方）、“AI Hulud”蠕虫（HN 转述，安全 — 手法未记）、OpenAI《Dynamic Weird Machine Programming》（安全研究）按安全·当事方原则仅留标题。OpenAI 的三篇随笔（《判断泡沫》《保险是答案吗》《超级智能时代人的理解》）是观点文章，仅留标题。Kling 4.5 预览（45 秒视频）·Nano Banana 14 个趋势·谷歌健康 AI 十年·Epoch 数据中心 2.5 年·IBM《程序推理》·Hugging Face S3 复制在本期主题之外，仅留标题。9to5Google 的《Google Messages 即将接入》在第 1 节谷歌文章中有同样的句子，没有另写。TechCrunch AI 标签和 Meta 新闻室在本期检查周期之外，未打开。

## 这条消息中未能确认的

- Skydive 请求审核的行动的完整列表、所需的 macOS 权限（屏幕录制·辅助功能）、触发安全检查时记录的保存期限、按行动计费的方式、Windows·被排除地区的时间表文中没有，“GPT-6.1 Terra 系统卡附录”我们未打开。“17 倍·26 倍·11 分钟→2 分钟·人类 1.6 小时”均为公司数据，没有任务选取方法。我们没有用过 Skydive。
- 谷歌智能体的“符合条件的用户”定义、有无付费套餐、需要批准的行动与自动执行的行动的边界、主动提醒的频率限制、隔离 VM 的数据保存、韩国上线的细节（韩语支持范围·打电话·Messages 测试版是否适用）文中没有。“Live 日活用户翻倍·快 30%”是公司数据。Mac“计算机使用免费开放”是 The Decoder 一家以“谷歌说了”写下的，没有官方文章链接，我们也没有找到官方页面 — 是采纳前需再确认的事项。ZDNet Korea 的报道是经由摘要服务阅读的，“支付指示业”的推进时间表、参与公司、原文表述未能确认。
- DeepSeek 模型卡中没有发布日期、桌面权限说明、安全章节，“并行工具调用·价格不变·长时间操作”是 The Decoder 转述 X 上的发布（X 原文未阅读）。表中比较模型的分数是 DeepSeek 写的，没有设置和日期。OSWorld V2.1 的值是离线 82 个任务的子集。
- Vals Index 上 Astra 以外模型的分数是从 12 月 14 日快照排行榜读到的，文章正文中只有 Fable 5.2 有分数。“此前最高”是哪个模型，文章没有对每个基准都写出。Artificial Analysis 的绝对分数·美元值不在我们读到的页面上，“落后 1 分·成本约四分之一”是头条的句子。Epoch 文章的 19 个“有缺陷”基准列表和“假设与局限”一节的正文在我们读到的页面上是空的。
- OpenAI 企业文章的企业数、用户数、token 数，员工·企业比例的测量方法，分地区数值没有，客户案例是公司写下的客户说法。Anthropic 原则文章的阈值、管辖、罚款金额没有，英国委员会信函只读了 The Decoder 一家，委员会 PDF·Anthropic 信函原文未打开。Perplexity 博客原文·Verge 原文未打开。
- 没有任何一项是我们复现或试验过的。“换作我们”三行这周开始，结果写进下一篇。

## 一同阅读的文章

我们直接打开并确认了性质不同的来源。分为公司发布·官方文件、独立评测·研究机构、媒体报道、我们之前的文章来写。

**[公司发布·官方文件]**

- [Meet Skydive](https://openai.com/index/meet-skydive/)（OpenAI，12 月 14 日） — 英文，Mac 实时计算机控制·Pro（不含 EEA·英国·瑞士）·Business Premium·每周小时数表·请求审核的行动·停止方法·公司速度数据
- [Meet the new Gemini agent, built to stay steps ahead](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)（Google，Josh Woodward，12 月 14 日） — 英文，智能体标签页·早间简报·一键批准·隔离 VM·美国/加拿大/澳大利亚/韩国免费·支付仅限美国
- [The biggest upgrade to Gemini Live yet](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/)（Google，Pulkit Kapur，12 月 14 日） — 英文，挂断后继续工作·征求许可的行动·70 种语言·不含英国/EEA·18 岁以上
- [AI use is accelerating. So is the gap between companies.](https://openai.com/index/enterprise-ai-in-2027/)（OpenAI，12 月 15 日） — 英文，自家 Enterprise 使用量·4.9 倍→8.1 倍·智能体 76%·计算机使用 15%/2% — 公司测量
- [Policy principles for embedding independent evaluators in frontier AI companies](https://www.anthropic.com/news/policy-principles-embedded-evaluators)（Anthropic，12 月 15 日） — 英文，七项原则·员工级别访问·可修订但不可隐藏·2027 立法 — 撰写本文的 AI 的制造商，仅事实
- [DeepSeek-V4.1-Flash-1214 模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)（DeepSeek，Hugging Face） — 英文，MIT·763B·1M·OSWorld V2.1 83.3（离线 82 任务）·Claude Code 工具链

**[独立评测·研究机构]**

- [GPT-6.3 Astra tops the Vals Index. How should you use it?](https://www.vals.ai/research/gpt-6-3-astra-evaluation)（Vals AI，Connor Frank，12 月 11 日） — 英文，71.74% 对 70.35%·23 个中 9 个新纪录·评分准则 12 个中 9 个落后·按设置的成本·建议
- [Vals AI 主页 — Vals Index 12 月 14 日快照](https://www.vals.ai/)（Vals AI） — 英文，Astra 71.74·Fable 5.2 70.35·Neon 69.76·Wonder 63.27·MiniMax-M4 61.90
- [Artificial Analysis 主页](https://artificialanalysis.ai/)（Artificial Analysis，12 月 15 日存档版） — 英文，指数 v5.0.2·12 月 11 日新增 Astra 评测·“落后 1 分，成本约低 4 倍”头条 — 未显示绝对分数
- [Faulty benchmarking could understate frontier AI progress](https://epoch.ai/data-insights/naive-eci-frontier)（Epoch AI，Emilia Álvarez、Alexander Barry，12 月 14 日） — 英文，ECI 172 对 168·19 个有缺陷基准·上限效应 3/4

**[媒体报道]**

- ['Gemini agent' in the Gemini app is a new continuous chat that proactively messages you](https://9to5google.com/2026/12/14/gemini-app-agent/)（9to5Google，Abner Li，12 月 14 日） — 英文，标签页结构·头像·Password Manager·Google Pay 预算·4 个国家
- [Google opens background Computer Use to free Gemini Mac users](https://the-decoder.com/google-opens-background-computer-use-to-free-gemini-mac-users/)（The Decoder，Matthias Bastian，12 月 15 日） — 英文，向免费账户开放·美国/印度/日本/韩国·Apple 应用联动仅限美国 — 无官方链接
- [DeepSeek's V4.1-Flash-1214 update speeds up agents with parallel tool calls and expanded computer control](https://the-decoder.com/deepseeks-v4-1-flash-1214-update-speeds-up-agents-with-parallel-tool-calls-and-expanded-computer-control/)（The Decoder，Matthias Bastian，12 月 14 日） — 英文，MIT·并行工具调用·价格不变·“落后于非公开模型”的报道读法
- [Anthropic rejects UK Parliament's second request for unredacted AI safety report](https://the-decoder.com/anthropic-rejects-uk-parliaments-second-request-for-unredacted-ai-safety-report/)（The Decoder，Matthias Bastian，12 月 15 日） — 英文，12 月 4 日·12 月 11 日拒绝·非公开简报提议·委员会 PDF 链接 — 当事方，仅事实
- [Perplexity says pairing a strong AI with a cheap one beats automatic model routers on agent tasks](https://the-decoder.com/perplexity-says-pairing-a-strong-ai-with-a-cheap-one-beats-automatic-model-routers-on-agent-tasks/)（The Decoder，Jonathan Kemper，12 月 15 日） — 英文，158 任务·53.1%/3.32 美元·1 次运行·销售方利害关系
- [谷歌 Gemini 智能体韩国上线·智能体支付标准（ZDNet Korea，12 月 15 日 — 经由摘要服务）](https://zdnet.co.kr/view/?no=20261215082605)（ZDNet Korea） — 韩文，电子金融法无依据·推动新设支付指示业 — 原文未阅读

**[我们之前的文章]**

- [开门的地方与关门的地方 — GPT-6.3 Astra 同样的价格·WhatsApp 之门·3 月 15 日（AP News NO.68）](https://www.apholdings.kr/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/)
- [智能体拿到了自己的电子邮件地址 — 智能体账户一行（AP News NO.67）](https://www.apholdings.kr/ko/news/agent-gets-a-work-account-muse-in-eu-and-the-per-query-receipt/)
- [“完全 AI”被三个平台写成了三种 — 工具链适配器（AP News NO.66）](https://www.apholdings.kr/ko/news/human-effort-label-cryptanalysis-off-limits-and-simple-code-first/)
- [“AI 发现的弱点”被两家公司写成了同一句话 — 评测机构的访问范围（AP News NO.65）](https://www.apholdings.kr/ko/news/crypto-weakness-fully-ai-music-one-part-of-one-model/)
- [“AI 送来的客人”终于有了数字 — Siri AI 来源链接（AP News NO.63）](https://www.apholdings.kr/ko/news/ai-clicks-counted-and-history-kept-training-off/)
- [“上限”被两家公司在同一天说出 — 价格·日期·出处三列（AP News NO.62）](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)
- [“信一次就完”在三层被打破 — 英国委员会的信（AP News NO.61）](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)
- [批准按钮到了智能体手里 — 权限的三种形态（AP News NO.57）](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/)
- [智能体来到了支付按钮前 — 店铺的四扇门（AP News NO.55）](https://www.apholdings.kr/ko/news/agent-doors-checkout-and-handback/)
- [“中间格”Gemini 4 Neon — 一张分数表不够用的三个理由（AP News NO.52）](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)
- [换模型要花几周 — 放在模型之外的东西（AP News NO.48）](https://www.apholdings.kr/ko/news/model-swap-takes-weeks-keep-knowledge-outside/)
- [顾客带不来自己的智能体 — 每个平台各有自己的智能体（AP News NO.43）](https://www.apholdings.kr/ko/news/every-platform-builds-its-own-agent/)
- [数出 AI 实际在做什么的三个数字（AP News NO.35）](https://www.apholdings.kr/ko/news/what-ai-actually-does-three-counts/)
- [审查员进了楼里 — “无否决权”的范围（AP News NO.24）](https://www.apholdings.kr/ko/news/inspectors-inside-the-building/)
