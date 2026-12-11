---
no: 67
slug: agent-gets-a-work-account-muse-in-eu-and-the-per-query-receipt
date: 2026-12-11
category: 洞察
tags: AI智能体 · Google Workspace · Meta Muse · OpenAI · AI电力与水 · 智能体权限
title: 智能体拿到了自己的邮箱地址 —— Google 给“团队 Mini”发了 Workspace 账号、邮箱和云端硬盘，还让它在里面连 Anthropic 的模型都能选；Meta 把 Muse 向整个欧盟开放；OpenAI 把一次查询的用电 0.33Wh、用水 0.002mL 按中位数和平均值分开写了下来
summary: Google 于 12 月 9 日把 Gemini 智能体向全球企业开放，给每个“团队 Mini”配了自己的 Workspace 账号、邮箱地址和云端硬盘，访问权限从 0 起步；管理员开启后即可在其中使用 Anthropic 的 Claude Opus 5.5 和 Sonnet 5.5，下周起可使用 OpenAI 模型。Meta 于 12 月 7 日把 Muse 向欧盟全体 18 岁以上用户开放，写明“购买前征得同意”和“自己的虚拟计算机”；12 月 9 日的 Messenger 和 Facebook 扩展则是仅一家媒体转述 X 帖子。OpenAI 以 7 月一整月的真实请求测算了每次查询的电、水和排放，分中位数、平均值和 90 分位发布 —— 电力中位数 0.33Wh，平均值 2.9Wh。智能体的“身份”成了账号，“模型”成了可选项，“收据”上写了两个数字。小团队本周要做的三件事。
---

本文由 AI（Claude）协助撰写，并经编辑审核。先写明利害关系。我们公司是 Anthropic 和 OpenAI 两家公司的付费客户，是每天使用 Google Workspace 的客户，也在测试中使用 Google 和 Meta 的模型。本文第 1 条（Google Gemini 智能体）中，撰写本文的 AI 的制造商 Anthropic 的模型被列为“可选模型”之一，“简讯”中的 Ramp 数据和 Apple 排名里也出现了 Anthropic。这些部分只转述发布文和排行榜上写明的事实，不添加一句关于哪个模型更好的话。第 2 条（Meta Muse）因我们处于商家一侧（电商、AI 网红账号），不写规则的对错，只写如何适用。第 3 条（OpenAI 报告）是公司自己测的数字，尚无第三方验证 —— 我们照原样当作“公司公布的数字”。与安全相关的条目不写手法。仅出自一家媒体的内容，一并注明了出处。本文不构成对特定企业的投资意见。

11 月 22 日的 NO.54 我们写了“智能体名册”，11 月 27 日的 NO.58 写了“对智能体先要问的是身份”，11 月 29 日的 NO.60 写了 Google Workspace 为智能体建了一个叫“专用 OAuth 客户端”的规格入口。本周，下一格被填上了 —— 平台给智能体发了与人类员工同样形态的账号。邮箱地址、云端硬盘、日历，以及“入职第一天访问权限为 0”。第二条消息是 11 月 28 日 NO.59（Meta Muse 英国上线）之后的下一个地区；第三条消息则是对“AI 一次用掉一杯水”这个老问题，公司第一次把中位数和平均值分开写出来的回答。三条消息分为事实、解读、换作我们三部分。

## 1. Google —— 把 Gemini 智能体向全球企业开放，给“团队 Mini”配了自己的账号，并让它在其中选择模型（事实，公司发布与媒体报道 —— 我们是 Workspace 客户，且包含 Anthropic 模型）

我们直接读了 Google CEO 桑达尔·皮查伊 12 月 9 日的文章“Bringing the Gemini agent to businesses everywhere”。这是把 10 月介绍的“单一通用工作智能体”通过网页和移动端向全球企业开放的发布，面向消费者的个人智能体只写了“即将推出”。写明的构成有四项。第一，进入 Workspace —— 在 Gmail 的 AI Inbox 中一键交办多步骤工作（起草回复、把数据汇总到 Sheets、经许可后协调日程），并连接 Jira、Microsoft 365、Salesforce、ServiceNow、Slack。第二，公司数据 —— “无需移动文件或支付额外传输费用”即可使用 BigQuery、业务应用和其他云的数据，用自然语言查询 Databricks 和 Snowflake 的功能为预览版。第三，Knowledge Catalog（预览版，默认开启）—— 按公司数据，“回答准确度接近 4 倍，延迟最多降低 33%，token 最多减少 75%”，智能体“只看获得许可的记录”。第四，“Mini（Minis）”（预览版）—— 承担重复任务（入职引导、周度管道报告、发布检查）的专业同事智能体，无需代码即可创建；个人 Mini 是个人工作流的私有扩展，团队 Mini 负责团队成员与系统之间的协调，并拥有“自己的 Workspace 账号和身份”。模型默认为 Gemini 4 系列，管理员选择加入后，即日起可使用 Anthropic 的 Claude Opus 5.5 和 Claude Sonnet 5.5，OpenAI 模型则在“下周”以预览版提供 —— 由此成为“在单一企业平台上提供三个领先闭源前沿模型的唯一超大规模云服务商”这句话，是公司的主张。客户列出了德勤、Pyl.Tech、罗技（入职 Mini 拥有自己的收件箱和团队聊天席位）、亚洲航空 Next；公司数据有“财富 100 强中近 90% 使用 Gemini”“知识工作用 AI 席位售出超过 1 亿个”“Gemini 应用用户 10 亿”“Neon 突破 100 万亿 token 的速度比上一代模型快 50%”“Antigravity 日活用户增长超过 60%”。这篇文章中没有价格。

细节我们直接读了 VentureBeat（卡尔·弗兰岑，12 月 9 日）从 Google Cloud 和 Workspace 博客及简报会转述的内容（反映时我们直接打开了 Workspace 博客原文，确认了团队 Mini 的账号、邮箱地址、“访问权限 0”、管理员控制台地址和“几周”的表述。创建团队 Mini 的“默认关闭”在该博客中是以“企业组织”为前提写的。价格和短期 token 不在该博客中，Cloud 博客原文我们未能打开 —— 见下文“未能确认的事项”）。团队 Mini 获得“经验证的企业身份”和自己的 Workspace 账号、形如 name@agents.yourcompany.com 的地址、Drive、Calendar 和云端计算机，从“对私人邮件、聊天、文件的默认访问权限为 0”起步，由团队像对待新员工那样授予权限。个人 Mini 以所有者的 Workspace 身份、最小权限和短期 token 运行，只与所有者交互，未经明确批准不得对外通信。团队 Mini 的创建“默认关闭”，须由管理员开启。在管理员控制台（gemini.admin.google.com）可以查看和拦截智能体、连接器、技能、插件，限制模型，查看用量和支出。执行在每个任务独立的临时非特权 micro-VM 中进行，对外的工具调用经过 Agent Gateway（“AI 网络防火墙”），输入和输出由 Model Armor 过滤提示注入和数据外泄，所有工具调用都记入绑定到智能体身份的不可变审计日志。关于训练，写明“企业的提示、文档和上下文未经明确许可不用于基础模型的训练和微调”。价格按 VentureBeat 转述 —— Workspace Business Standard（每用户每月 14 美元年付，月付 16.80 美元）和 Business Plus（22 美元，月付 26.40 美元）对新自助服务客户免费包含，Business Starter（7 美元，月付 8.40 美元）仅限网页和移动端独立访问，面向非 Workspace 组织的 Team Standard 5 席以内 30 天免费，Team Premium 为“5 倍用量”但价格未公布 —— 而是否按团队 Mini 计费、以及超出套餐上限的长时间自主任务如何计费，文章写的是“不明确”。推出自 12 月 9 日起分阶段进行，Enterprise Starter、Workspace for Education 和个人 Google One 起初不包含，面向受监管行业的数据驻留控制在 2027 年初，桌面应用在那之后。文章指出两篇博客的时间表述不同 —— Cloud 博客说个人和团队 Mini“在未来 10 天内”，Workspace 博客说团队 Mini 先行，个人 Mini 和多用户协作“在未来几周内分批”。转述 Mini 文章作者（Yuli Kwon Kim、Chandu Thota）的一句话 —— “不受约束的行动权限是任何企业都无法接受的风险。”文章末尾的保留意见也照原样保留 —— 展示跨数小时、跨多个应用任务可靠性的独立基准测试尚未公开；随着访问范围扩展到 Salesforce、Jira、Snowflake，权限配置失误的影响也会扩大；VentureBeat 自己的调查（VB Pulse）中，57% 的企业回答曾看到运行中的智能体给出“自信的错误结果”（媒体自有调查）。

TechCrunch（卢卡斯·罗佩克，12 月 9 日）把 Mini 放在始于 Meta Muse 和 OpenAI Dots 的“可爱团块形助手”潮流中，并转述了 Google Cloud AI 产品负责人 Jamie de Guerre 的话 —— 每个 Mini 都有自己的邮箱地址和云端硬盘账号，可以像人类同事一样协作。模型可按任务选择，不想选的话可以开启由 Gemini 挑选最高效模型的自动模式。同日，Google DeepMind 以官方文章发布了一项 30 天试点（至 2027 年 1 月 9 日）：个人 Google AI Ultra 订阅者可在 7 个外部编码工具（Amp、fx、Hermes Agent、omp、OpenClaw、OpenCode、Pi）中以“单独的月度额度”使用 Gemini 4 Neon、Carbon、Hydrogen 和 3.5 Flash-Lite —— 仅允许推理，不访问 Gmail、Drive 和 API 密钥，Workspace、教育和企业版 Ultra 不在范围内。在整个第 1 条中，撰写本文的 AI 的制造商的模型只是被列为“可选模型”，我们不说该选哪个模型。

## 2. Meta —— 把 Muse 向欧盟全体 18 岁以上用户开放，写明“购买前征得同意”和“自己的虚拟计算机”；Messenger 和 Facebook 扩展则是仅一家媒体转述 X（事实，公司发布与媒体报道 —— 我们是商家一侧）

我们直接读了 Meta 新闻室（欧洲、中东和非洲）12 月 7 日的文章“Meet Muse: Your Personal AI Agent, Now in the EU”。欧盟任何 18 岁以上的人都可以在 iOS、Android、muse.ai 应用和 WhatsApp 内使用，“大多数事情免费，想做更多需要订阅”，但没有订阅价格。模型是 Muse Spark（“Meta 超级智能实验室的首个模型”）。列出的能做的事有：整理邮件、日历和收件箱，预订旅行，每周购物，填写表格和催促退款，制作追踪表、日程表和仪表板，关闭应用后仍继续推进长期目标（卖车、降低账单）；可以购买，但写明“在发送邮件或购买等重要行动前征求你的同意”。数据方面的句子有四句 —— “每个 Muse 在云端都有自己的虚拟计算机”，“与 Muse 的对话和虚拟机内的数据不与 Meta 的广告系统共享”，“Muse 看不到密码和支付方式”，是否用于训练可在设置中选择，且“包含私人消息（电子邮件、Instagram DM）的交互不用于 AI 模型开发”。连接器中写出名字的只有 Instagram（把食谱 Reels 变成购物清单），“全球热门连接器和各市场的本地连接器合作伙伴”没有名字。也没有国家列表 —— 法国阿尔卑斯、米兰、柏林是例子。Meta AI 眼镜支持是“未来几个月”。与 11 月 23 日英国文章（NO.59）写明 15 家合作商家的名字、虚拟卡和 Shop Pay 不同，欧盟文章既没有商家名字也没有支付方式。

Messenger 和 Facebook 扩展只在 TechCrunch（莎拉·佩雷斯，12 月 9 日）一处读到 —— Meta 于 12 月 9 日表示将把 Muse 放进 Messenger 应用和 Facebook 内的 Messenger 聊天，继上月的 Instagram DM 和 WhatsApp 之后，进入 Meta 全部消息服务。文章的依据不是 Meta 新闻室文章，而是 Alexandr Wang 的 X 帖子，我们没有打开 X 原文，而且在我们读到的存档版本（12 月 10 日早晨）之前，Meta 新闻室没有这样的文章。功能、国家和时间表文章中都没有。同一篇文章转述的公司说法 —— 用户超过 1,000 万，最常做的事是购物，扎克伯格对投资者说“达到规模后盈利”“一年内成本效率提高 10 倍以上” —— 是 TechCrunch 转述的公司言论，照原样保留。对我们有意义的是两行 —— 消费者智能体又开放了一个地区（从商家角度看，“顾客的智能体”可能到来的地区增加了），以及该智能体在发布文中写明了“购买前征得同意”和“支付方式不可见”。不写对错。

## 3. OpenAI —— 把“一次查询用多少水和电”按中位数、平均值和 90 分位分开写了下来（事实，公司发布 —— 无第三方验证）

我们直接读了 OpenAI 12 月 9 日的文章“How much water and electricity does AI use?”及其摘要。这是以 2026 年 7 月一整月 ChatGPT 和 Codex 的真实请求及数据中心记录测算的推理阶段的电、水和排放，公司写明这是“同时报告数据中心直接用水和发电用水的首个行业研究”。测的只有推理 —— “查询”指一个请求及产生其回答所需的全部步骤（多步推理、网页搜索、图像、音频），包括冷却和备用设备 —— 模型训练、API 流量、数据中心建设和芯片制造不计入主数字。样本是占推理容量“略超四分之一”的站点，电力和直接用水为全球样本，间接用水和排放仅限美国。数字各有三个。电力 —— 中位数 0.33Wh（约看电视 15 秒），平均值 2.9Wh（看电视 2 分钟多），90 分位 2.7Wh。数据中心直接用水 —— 中位数 0.002mL（芝麻粒大小的水滴），平均值 0.97mL，90 分位 1.0mL（五分之一茶匙）。发电所耗间接用水（美国）—— 中位数 0.91mL，平均值 11mL（两茶匙多）。排放（美国）—— 中位数 0.15g CO₂e，平均值 1.5g。平均值远大于中位数的原因，文章举了“少数又长又重的任务”（例如 Codex 从实验数据中筛选候选药物），并写明用水因冷却方式（闭环与蒸发式）不同，各站点间差异更大。对比是 —— 一瓶 0.5L 水相当于约 25 万次中位数查询（按 90 分位为 500 次），微波炉 1 分钟相当于 51 次中位数查询（按平均值约 6 次），美国驾驶者一天的出行（约 22 英里）排放相当于 58,000 次中位数查询（按平均值 5,800 次）—— 并写明 3 月到 7 月间每次查询的平均用电下降 27%，直接用水下降 49%（而 token 增加了），大部分归功于软件改进。保留意见也是公司自己写的 —— 一个月的快照；排放按地区电网计算，不是扣除可再生能源采购后的值（在 Google 站点若计入可再生采购会低 89%）；把“最近一个旗舰模型”的预训练按查询数分摊，到目前为止每次查询约 2.43Wh，随着服务量增加会下降；“测的是查询，不是对当地社区的影响或公司整体足迹”；容量的很大部分是租用的，没有那部分数据。承诺方面，写明了今后在所有自有自营的数据中心制定用水计划并公开实际用水量的“National Community Compact”，以及得克萨斯州米拉姆县和威斯康星州华盛顿港项目 5 年内“水正效益（water positive）”的目标。

附上一点背景。2025 年 6 月萨姆·奥尔特曼在博客中写“平均查询约 0.34Wh，用水约 0.000085 加仑（十五分之一茶匙）”时（直接读了 Data Centre Dynamics 塞巴斯蒂安·莫斯 2025 年 6 月 11 日的报道），那篇文章里没有“平均查询”是什么、是否包含长篇调研型请求、是哪个数据中心。这次的文章填上了其中几个空格 —— 期间（7 月）、样本（占容量略超四分之一的站点）、“查询”的定义，以及中位数和平均值分开写。2025 年的“0.34Wh”接近这次的中位数 0.33Wh，而与平均值 2.9Wh 相差近九倍，这是我们把两篇文章并排放在一起的观察；2025 年的数字是中位数还是平均值，那篇文章里没有。这是公司自己测的公司数字，尚无独立验证。反映时（12 月 11 日下午 KST）我们在搜索中找到了转述这份报告的简报和媒体文章（AI Weekly、AlphaSignal 等），但都是照搬公司数字，并非独立验证。

## 简讯六则（事实 —— 公司发布、独立评测、媒体报道）

- **OpenAI，ChatGPT 对“暴力风险”对话的干预（12 月 9 日，直接读官方文章 —— 与暴力预防组织 Moonshot 合作）。** 对象是“对暴力表现出持续且令人担忧的关注的对话”，写明询问新闻中的暴力或询问如何避免暴力不在此列。步骤有四 —— 对话内自动警告；终止对话（该对话无法再打开，并提示联系危机咨询、专业人士或信任的人，对青少年则是监护人、教师）；若跨多个对话持续，则账号停用 24 小时（最严重的违规为永久停用）；向已关联青少年账号的监护人发送安全通知。写明紧迫威胁“在适当情况下”可能通知执法机关。公司数据 —— 估计成为安全专家审查对象的账号中约 60% 此前已收到过警告、终止或停用之一；启用保护功能的账号中暗示危害他人风险的消息少 43%。首份“Community Safety Report”在 2027 年初。地区、申诉程序和判定标准文章中没有。作为我们应用的“关闭语句”（NO.61）对面的“切断语句”案例记下。
- **Meta Muse Ember 1.1 —— 直接读 Artificial Analysis 12 月 8 日文章。** 智能指数 41（比 Muse Ember 高 5 分，比 Muse Wonder 的 44 低 3 分），指数每任务成本 0.08 美元（约便宜 1.75 倍），每 100 万 token 输入 0.07 美元（降价 30%）、缓存输入 0.002 美元（减半）、输出 0.35 美元（降价 30%），每任务输出 token 从 84K 增至 96K，但因价格降得更多，每任务成本减少。编码智能体指数 v2.1 从 40 升至 46（高于 Muse Wonder 的 44，每任务 0.08 美元对 7.59 美元）。知识准确度 21.1→25.0%（在相近智能档位中仍为最低），幻觉率 17.4→24.2%（“更多地尝试回答”）。速度文章中没有。VentureBeat 标题的“每任务成本减半”和 AA 的“1.75 倍”不是同一个值，照原样保留。这是可填入“什么任务用什么模型”表的价格格的独立测量值，我们没有用过。
- **ASP.NET“NemesIIS”（CVE-2026-142748）和 OpenAI 的“漏洞协同响应”文章 —— The Hacker News（斯瓦蒂·坎德尔瓦尔，12 月 9 日）+ 直接读 OpenAI 12 月 8 日文章，不写手法。** 经典 ASP.NET（.NET Framework，IIS）的未认证远程代码执行，CVSS 9.8，微软 12 月月度安全更新中修复。文章写明发现者是 Searchlight Cyber 的 Adam Kues，与 OpenAI 模型（Daybreak）协同工作，OpenAI 评估了影响范围。受影响版本为 .NET Framework 3.5 和 4.6.2~4.8.1（Windows Server 2016~2025，部分 Windows 10 和 11），ASP.NET Core 和 .NET 5 之后不受影响，第三方应用可能受影响。微软建议打补丁、重启、更新应用，并写明 WAF 规则是“补充手段”。是否被利用，在文章时点 CISA 和 watchTowr 为“未观察到”，GreyNoise 有活动记录（是否针对此缺陷不明），说法不一；12 月 10 日同一媒体的“2,200 多台主机被大规模利用”报道只看了标题。OpenAI 12 月 8 日的文章称用 Codex 和 Daybreak 模型追踪漏洞的波及范围、寻找暴露的客户、在补丁前测试保护措施，合作伙伴列出 Searchlight Cyber、微软、CISA、Wiz、Cloudflare、Trail of Bits 和 PHP 维护者，没有件数和总计（NO.32、54 的后续资料，12 月 9 日 NO.66 中曾“打不开”的文章）。
- **Ramp 12 月 AI 指数 —— TechCrunch（丽贝卡·贝兰，12 月 9 日）一家，Ramp 原文未能打开。** 转述 Ramp 首席经济学家 Ara Kharazian 文章的数据 —— 7 月末以来 token 消耗增长 89%，token 支出总额持平，每 token 平均支付价格下降 47%，导入一年内使用多家供应商的企业约 70%，每月更换供应商的企业约 8%，企业 AI 支出增长率第一年为每月 23.6%，到第 18 个月为每月 6.8%，11 月 OpenAI token 支出 −6.2%、Anthropic +5.5%（撰写本文的 AI 的制造商 —— 仅陈述事实），整体 +0.6%，开源模型支出占比约 1%（不含自托管）。这是 Ramp 客户面板的值，不代表整个市场。接 NO.43、48、60 的 Ramp 行记下。
- **Apple“2026 年下载最多的应用”（美国 iPhone 免费榜）—— 直接读 Apple App Store 故事页面 + TechCrunch（艾莎·马利克，12 月 9 日）。** 第 1 位 ChatGPT（连续两年），第 2 位 Google Gemini（去年第 10），第 3 位 TikTok，第 4 位 WhatsApp，第 5 位 Google，第 6 位 Threads（去年第 2），第 7 位 YouTube，第 8 位 Instagram，第 9 位 Gmail，第 10 位 CapCut，第 11 位 Facebook，第 12 位 Google Maps，第 13 位 Claude by Anthropic（撰写本文的 AI 的制造商 —— 仅排名）。没有下载量。在 NO.16“哪个 AI 用得最多”的那一行 —— “各调查数字不同” —— 再加一种算法：“App Store 下载排名（美国、iPhone、免费）”。
- **微软布拉德·史密斯“AI safety can't wait”（12 月 8 日，直接读官方博客 + TechCrunch 朱莉·博特）—— 属于政策提案，只写事实。** 五项方案 —— “对最危险 AI 能力的开发和使用设定法律界限”、“包含政府评估的前沿模型安全监管”、“动员生态系统，包括让云服务商知道哪些客户在访问 AI 模型”、“AI 事故响应能力”、“国际合作” —— 以及要求 2027 年上半年两党立法。举例的“禁止私人主体使用的用途”中有“为破解密码而设计的 AI”，并写道智能体应“像内部人员风险那样”以独有身份、明确权限和外部执行控制来治理。文章引用了 Anthropic 的“短暂等待期”（NO.62）和 OpenAI 的“改进后的指标”（NO.62）—— 因提及撰写本文的 AI 的制造商，我们不写提案的好坏。白皮书（aka.ms/AISafetyPolicyPaper）没有打开。

## 三份文件放在一起读（解读）

第一，智能体的“身份”从名册上的一行变成了账号。NO.54 我们写了要建智能体名册（名字、权限、所有者），NO.58 写了商家对顾客的智能体先要问的是身份，NO.60 写了 Google 建了专用 OAuth 客户端这个规格入口。本周 Google 写了下一步 —— 给智能体邮箱地址、云端硬盘和日历，“像新员工那样”从 0 开始提升权限，而创建本身默认关闭。Meta 则在对面（消费者）的智能体上写了“自己的虚拟计算机”和“购买前征得同意”。两份发布从不同方向写的是同一句话 —— “智能体拥有与人同样形态的账号，但一开始什么都看不到。”微软的政策文章（“简讯”第六则）在同一周写“把智能体当作内部人员风险来治理”，也放在同一条线上（不评价提案）。对我们来说，变化的是问题 —— 从“给智能体什么权限”变成“谁能创建智能体账号、初始状态是什么、在哪里查看该账号的记录”。

第二，“模型”成了智能体的零件，成了可选项。Google 让人在自己的智能体内选择自己的模型和两家竞争对手的模型（包括撰写本文的 AI 的制造商的模型 —— 仅陈述事实），同日让个人订阅可在 7 个外部编码工具中使用。Ramp 的数据（“简讯”第四则）从另一侧展示了同一幅图景 —— 多家供应商 70%，每月更换 8%，每 token 价格下降 47% 而支出持平。NO.48 我们写了“换模型要花几周 —— 把知识放在模型之外”，而平台走向了把那个“之外”（记忆、技能、权限、审计记录）变成自己的东西、只让模型可以换插的方向。容易换插的是模型，不是平台 —— 我们读出的结论是，比起“哪个模型”，“我们的工作堆积在哪个平台的记忆和权限表里”是更难改变的选择。

第三，收据上写了两个数字，转述哪一个会造成十倍的差异。0.33Wh 和 2.9Wh 是同一张表、同一个月的数字。“AI 一次等于看电视 15 秒”和“看电视 2 分钟”都对，只转述其中一个则两者都错。我们认为，2025 年的“0.34Wh”在一年半里没人知道是哪一边的值，这才是这次文章的真正内容 —— 公司不写，读者就会转述最小的那个数字，公司也知道这一点。我们文章的规则已经有了（公司数据作为“公司公布的数字”，各调查不同的数字与算法一起写）。在此再加一行 —— 有分布的数值要把中位数和平均值一起转述，只有一个时写“文章中未说明是哪一个”。公司数字没有独立验证的保留意见照旧。

## 换作我们 —— 运营电商、应用和 AI 网红的小团队本周要做的三件事（实践）

1. 在权限表（NO.57、61）中新建“智能体账号”行，在管理员控制台确认我们 Workspace 的“创建团队 Mini”是否处于关闭状态，然后先写下开启条件（Workspace 博客写的是在“企业组织”中默认关闭，没有写 Business 套餐的默认值）。要写的格有五个 —— 谁能创建（仅管理员）、初始访问是什么（0 —— 若按发布文所述）、对外发送的邮件和消息由谁批准、审计记录在哪里看（gemini.admin.google.com —— Workspace 博客中写明的地址）、智能体邮箱地址的域名是什么（agents.我们的域名）。是否免费包含在我们的套餐（Business Standard）中、以及长时间自主任务如何计费，文章也说“不明确”，所以在控制台的账单页面直接读取，连同日期记入表中。模型选择不设为“自动模式”，而是按任务记录，但选哪个模型本文不做决定（因为撰写本文的 AI 的制造商的模型在候选之列）。开启要在代表决定之后。
2. 在商家一侧的“智能体之门”表（NO.55、58、60）中增加“Muse —— EU”行，并写下我们各渠道是否适用。Smart Store（Naver）和 Hangul Cups 几乎没有欧盟顾客，记为“不适用（观察中）”；Lia 的 Instagram 账号，因为 Muse 唯一写出名字的连接器就是 Instagram，记为“可能适用 —— 从 Reels 进入购物清单的顾客”，并在本周逐条检查视频说明栏中的商品名、价格、链接是否以机器可读的方式写明（NO.63 实践 3）。Messenger 和 Facebook 扩展是仅一家媒体转述 X 帖子，表中记为“已报道 —— 需确认官方文章”。支付方式和合作商家列表欧盟文章中没有，记为“需确认”，只留出与英国文章 15 家列表（NO.59）对比的格子。
3. 在成本表（NO.46、62）中新建“每次查询电与水”列，但我们不自己测，而是把供应商发布的数字按“中位数/平均值/期间/样本/出处”五格转录。现在能填的行只有 OpenAI 一行（0.33/2.9Wh、2026 年 7 月、容量四分之一样本、公司报告），Anthropic 和 Google 的行记为“无公开报告（我们的确认范围内）”—— 公司文章出来后按同样五格填写。这一列不是用于宣传，而是“有人问时能拿出来的出处行”。同一张表的 token 单价行，把 Ramp 的“每 token 平均价格下降 47%（7 月末以来，Ramp 面板）”标注为媒体转述记下，并与我们实际账单的每 token 价格（NO.62“数值、日期、出处”）并排放置。此外，在我们文章的编辑规则文档中今天加一行 —— “有分布的数值要把中位数和平均值一起写”。

## 本期未选的内容

VentureBeat 11 月的调查“编码领域 Claude 58% 对 Gemini 5%”（12 月 9 日）和 Artificial Analysis 首页的能力指数表（六个领域中五个由 Claude Fable 5.2 居首）是对撰写本文的 AI 的制造商有利的数字，未在正文中使用（仅看标题）。TechCrunch 的“Claude 新探索页面”（12 月 9 日）、The Neuron 转述的 Anthropic 矮行星候选和社会科学 RCT 文章、Anthropic 新闻室 12 月 10 日的“Announcements”（无标题）因涉及当事方，仅看标题。英伟达的 10-Q 警告、黄仁勋 1 美元年薪、芯片走私起诉（TechCrunch 12 月 8、9 日），霍利参议员的数据中心一年暂停法案，亚利桑那数据中心属于投资和政治领域，仅看标题。OpenAI 12 月 10 日的“分子结构还原”和 12 月 9 日的“马自达与 Astra”是案例文章，排除。The Hacker News 的“用假 CAPTCHA 把 OpenCode 编码智能体武器化”（12 月 10 日）和 F5 缺陷按安全文章原则仅看标题。Canva Cora、Roblox Build 美国上线、Nothing 录音耳塞、Quiver 新闻阅读器、Google“2026 年搜索的变化”和 Year in Search（未阅读）、Gemini Notebook 质量文章仅看标题。Learn:US 第 48 期“用一张表做 7 天 Reels 策划”（12 月 9 日）是与我们 Lia 运营重叠的实践文章，仅作为下一期实践篇的资料。promppy 的 X 转述条目（GPT-6.3 Astra 被发现的传闻、Anthropic 应用商店、Kimi K3.1 AISI 网络评估、Google q-stability 证明等）因一手来源未确认，未使用。CNBC 不在本期核查对象之列。

## 本期消息中未能确认的事项

- Google Cloud 博客 12 月 9 日的原文我们的工具未能打开。Workspace 博客原文在反映时打开了，但价格表、各套餐是否额外收费、短期 token 不在该文中，因此照 VentureBeat 转述保留；“10 天内”（Cloud 博客，VentureBeat 转述）与“几周”（Workspace 博客）的差异未能确认；像我们这样的 Business 套餐中创建团队 Mini 的默认值，文中也没有写，皮查伊的文章中没有价格。“接近 4 倍准确、33%、75%”的测量方法和“唯一超大规模云服务商”的比较范围文章中没有。各国可用时间、OpenAI 模型预览的实际开始日期、是否按团队 Mini 计费未能确认。我们还没有开启试用。
- Meta 欧盟文章中没有国家列表、连接器合作伙伴名字、订阅价格和支付处理方式。Messenger 和 Facebook 扩展是 TechCrunch 一家转述 X 帖子，Meta 新闻室没有官方文章（12 月 10 日早晨存档版本）。用户 1,000 万和“10 倍成本效率”是媒体转述的公司言论。
- OpenAI 报告的数字全部是公司自己测的，没有独立验证和同行评审。样本（占容量略超四分之一）与其余部分相同也是公司的叙述；间接用水和排放仅限美国；训练、API、建设和芯片制造不包含；“2.43Wh”是把“一个模型”的预训练按到目前为止的查询数分摊的公司计算。2025 年 6 月的“0.34Wh”是中位数还是平均值，那篇文章里没有。反映时找到的媒体文章也是转述公司数字，没有找到独立测量。
- OpenAI 暴力干预的地区、申诉程序、判定标准和人工审查程序文章中没有，60% 和 43% 是公司估计和公司比较。
- Muse Ember 1.1 的速度 AA 文章中没有，VentureBeat“减半”和 AA“1.75 倍”的差异未能确认。NemesIIS 的实际利用规模在 12 月 9 日的报道中说法不一，12 月 10 日“2,200 多台”的报道只看了标题。Ramp 原文未能打开，不知道“7 月末以来”的准确比较时点和面板规模。Apple 榜单没有下载量。微软白皮书没有打开。
- 没有任何一项是我们复现或测试过的。“换作我们”三行本周开始，结果写在下一篇。

## 一同阅读的文章

我们直接打开并确认了性质不同的来源。分为公司发布与官方文件、独立评测、媒体报道、我们此前的文章。

**[公司发布与官方文件]**

Bringing the Gemini agent to businesses everywhere（Google，桑达尔·皮查伊，12 月 9 日）—— 英文，全球扩展、Workspace 集成、Knowledge Catalog 公司数据、Mini、Claude Opus 5.5 和 Sonnet 5.5 选择加入、OpenAI“下周”
https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/

Try your Google AI Ultra plan in eligible coding agents（Google DeepMind，Seth Odoom、Evan Otero，12 月 9 日）—— 英文，7 个外部编码工具、4 款 Gemini 4 模型、30 天试点、仅推理
https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/

Meet Muse: Your Personal AI Agent, Now in the EU（Meta，12 月 7 日）—— 英文，18 岁以上、WhatsApp、购买前征得同意、自己的虚拟计算机、不与广告共享、Instagram 连接器
https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/

How much water and electricity does AI use?（OpenAI，12 月 9 日）—— 英文，7 月样本、中位数 0.33Wh/平均值 2.9Wh、直接用水 0.002mL、间接用水、排放、保留意见、承诺。公司自行测量。
https://openai.com/index/how-much-water-and-electricity-does-ai-use/

Preventing violence-related harm in ChatGPT（OpenAI、Moonshot，12 月 9 日）—— 英文，警告、终止对话、停用 24 小时、监护人通知、60%、43%
https://openai.com/index/violence-interventions-in-chatgpt/

Scaling a coordinated response to critical vulnerabilities（OpenAI，12 月 8 日）—— 英文，用 Codex 和 Daybreak 追踪波及范围、合作伙伴名单、无件数。无手法。
https://openai.com/index/vulnerability-response-with-ai/

AI safety can't wait（Microsoft，布拉德·史密斯，12 月 8 日）—— 英文，五项方案、要求 2027 年上半年立法、云 KYC、智能体“像内部人员风险那样”
https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/

Top Apps of 2026（Apple App Store，美国）—— 英文，iPhone 免费应用排名（ChatGPT 1、Gemini 2、Claude 13），无下载量
https://apps.apple.com/us/iphone/story/id6822888594

**[独立评测]**

Meta's Muse Ember 1.1 scores 41 on the Intelligence Index（Artificial Analysis，12 月 8 日）—— 英文，41（+5）、每任务 0.08 美元、降价 30%、幻觉 17.4→24.2%、编码智能体 46
https://artificialanalysis.ai/articles/muse-ember-1-1

**[媒体报道]**

Google launches its Gemini Agent for Workspace with support for Anthropic, OpenAI, and new 'Minis'（VentureBeat，卡尔·弗兰岑，12 月 9 日）—— 英文，价格表、管理员控制台、团队 Mini 访问权限 0、默认关闭、10 天 vs 几周、VB Pulse 57%
https://venturebeat.com/orchestration/google-launches-its-gemini-agent-for-workspace-with-support-for-anthropic-openai-and-new-minis-for-individual-employees

Google launches Gemini minis, cute assistants like Dots and Muse（TechCrunch，卢卡斯·罗佩克，12 月 9 日）—— 英文，每个 Mini 的邮箱和云端硬盘、模型自动模式
https://techcrunch.com/2026/12/09/google-launches-gemini-minis-cute-assistants-like-dots-and-muse-meant-to-help-you-with-work/

As Google launches its AI agent 'minis,' Meta's Muse comes to Messenger（TechCrunch，莎拉·佩雷斯，12 月 9 日）—— 英文，Messenger 和 Facebook 扩展（X 转述）、1,000 万用户、“10 倍成本效率”公司言论
https://techcrunch.com/2026/12/09/as-google-launches-its-ai-agent-minis-metas-muse-comes-to-messenger/

Sam Altman: ChatGPT queries consume 0.34 watt-hours of electricity（Data Centre Dynamics，塞巴斯蒂安·莫斯，2025 年 6 月 11 日）—— 英文，2025 年的公司数字及当时缺失的定义和样本
https://www.datacenterdynamics.com/en/news/sam-altman-chatgpt-queries-consume-034-watt-hours-of-electricity-and-0000085-gallons-of-water/

Microsoft Patches Critical ASP.NET Flaw (9.8) Enabling Unauthenticated RCE（The Hacker News，斯瓦蒂·坎德尔瓦尔，12 月 9 日）—— 英文，CVE-2026-142748、Searchlight Cyber、OpenAI 模型辅助、受影响版本、是否被利用说法不一。不转述手法。
https://thehackernews.com/2026/12/critical-microsoft-aspnet-flaw-enables.html

AI's Jevons paradox may be losing steam（TechCrunch，丽贝卡·贝兰，12 月 9 日）—— 英文，Ramp 12 月指数转述（token +89%、支出持平、单价 −47%、多家供应商 70%）
https://techcrunch.com/2026/12/09/ais-jevons-paradox-may-be-losing-steam/

ChatGPT is once again Apple's most downloaded free iPhone app in the US（TechCrunch，艾莎·马利克，12 月 9 日）—— 英文，排名变动（Gemini 10→2、Threads 2→6）
https://techcrunch.com/2026/12/09/chatgpt-is-once-again-apples-most-downloaded-free-iphone-app-in-the-us/

Microsoft calls for AI laws, warning that agents are slipping out of human control（TechCrunch，朱莉·博特，12 月 8 日）—— 英文，史密斯文章摘要、游说背景
https://techcrunch.com/2026/12/08/microsoft-ai-agents-evade-humans-invented-their-own-language-calls-for-laws-to-restrict-dangers/

**[我们此前的文章]**

三个平台把“完全 AI”写成了三种 —— 判定手段与密钥更换日（AP News NO.66）
https://www.apholdings.kr/ko/news/human-effort-label-cryptanalysis-off-limits-and-simple-code-first/

“AI 带来的顾客”终于有了数字 —— 说明栏中机器可读的值（AP News NO.63）
https://www.apholdings.kr/ko/news/ai-clicks-counted-and-history-kept-training-off/

两家公司同一天说了“上限” —— 数值、日期、出处三列（AP News NO.62）
https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/

“信一次就完”在三层被打破 —— 关闭语句（AP News NO.61）
https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/

智能体站到了“买方” —— Workspace 的规格入口（AP News NO.60）
https://www.apholdings.kr/ko/news/agents-on-the-buying-side/

AI 周报 —— Meta Muse 英国上线、15 家商家（AP News NO.59）
https://www.apholdings.kr/ko/news/weekly-2026-11-28/

曾经关门的商家坐到了谈判桌前 —— 对智能体先要问的是身份（AP News NO.58）
https://www.apholdings.kr/ko/news/agent-door-talks-and-hung-up-calls/

批准按钮到了智能体手中 —— 权限的三种形态（AP News NO.57）
https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/

智能体四个中已有一个在运行 —— 名册与事故日志（AP News NO.54）
https://www.apholdings.kr/ko/news/agent-roster-and-incident-log/

换模型要花几周 —— 把知识放在模型之外（AP News NO.48）
https://www.apholdings.kr/ko/news/model-swap-takes-weeks-keep-knowledge-outside/

有了“每天用的模型”一格 —— 每任务成本（AP News NO.46）
https://www.apholdings.kr/ko/news/hydrogen-daily-driver-price-per-task/

哪个 AI 用得最多 —— 数字各不相同的原因（AP News NO.16）
https://www.apholdings.kr/ko/news/who-uses-which-ai/
