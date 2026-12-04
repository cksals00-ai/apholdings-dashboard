---
no: 64
slug: ai-disclosure-reach-watermark-and-live-translate
date: 2026-12-04
category: 洞察
tags: AI披露 · Instagram · 水印 · C2PA · Gemini · 口译 · AI网红
title: 不写“AI制作”就会被踢出推荐 — Instagram 开始对没有披露的逼真 AI 内容切断面向新受众的推荐，Mistral 把文本水印和 C2PA 签名铺成两层并开放了公开检测页面，Google 推出 0.39 秒开口、2 秒内口译 70 种语言的 Gemini 4 Live，并给所有音频打上水印
summary: 12 月 2 日一天之内出现的三份文件 — ①Instagram 的“没有披露的逼真 AI 内容将被排除出面向新受众的推荐，屡次如此则整个个人主页被排除”（没有找到官方文章，由 3 家媒体·Meta 帮助中心交叉核对）②Mistral 的内容真实性工具（词元水印 + C2PA 元数据，Vibe 始终开启·API 默认关闭，检测 API 与公开检测页面）③Google Gemini 4 Live·Live Translate（首个语音 0.39 秒·70 种以上语言·2,000 种声音·默认声音为说话者克隆·SynthID 全面应用，Live Translate 每 100 万词元 3.50/21 美元无变动）。共同的问题只有一个 — “AI 制作”的标识由谁、在哪一层、以默认值的形式贴上。按事实·解读·换作我们三部分分开写。
---

本文与 AI（Claude）共同撰写，并经编辑审校。先写明利益关系。我们公司是 Anthropic 和 OpenAI 两家公司的付费客户，也在测试中使用 Google·Meta 的模型。本文第 1 条我们是**当事方** — 我们运营着 AI 人设“Lia”的 Instagram·TikTok 账号，Instagram 的披露规则不是别人的事，而是原样适用于我们账号的规则。第 3 条的 Google 模型我们在测试中使用，面向外国人的三款应用和 Lia 的英文内容中会用到翻译·口译。与第 2 条的 Mistral 没有任何关系。“简讯”的第一条（抗量子密码联合声明）和第四条（AWS 的 Claude 本地部署）因撰写本文的 AI 的制造商 Anthropic 是当事方，只转述文件和报道中写明的事实，不添加一行评价。与任何公司都没有广告·赞助关系。公司发布的数字标为“公司发布”，仅来自一家媒体的内容一并注明了出处。本文不是对特定企业的投资意见。

11 月 16 日的 NO.49 中，我们结合《AI 基本法》条文写了“AI 制作的直播·AI 网红应由谁、在哪里披露”；12 月 1 日的 NO.62 中写道，EU AI 法第 50 条的宽限期于 12 月 2 日结束，“机器可读的标识”成为义务。就在那个 12 月 2 日，平台和模型公司三家各自对同一个问题给出了答案。Instagram 用“没有披露就不推荐”的惩罚，Mistral 用“在输出物中植入信号、给文件附上签名，但 API 默认关闭”的设计，Google 用“给所有音频打水印，声音克隆须先确认同意”的默认值。把三者绑在一篇文章里的理由是相同的 — 三份文件都是对“AI 制作的标识由谁、在哪一层（账号·帖子·文件·词元）、以默认值的形式贴上”的回答，而我们在这三层都有涉足。

## 1. Instagram — “逼真的”AI 内容没有披露就会从面向新受众的推荐中被排除，屡次如此则整个个人主页被排除（事实，3 家媒体·Meta 帮助中心·8 月背景）

先写明出处的局限。这条消息的 Instagram·Meta **官方发布文章没有找到。** Instagram 创作者博客的最新文章是 10 月 20 日，Meta 新闻室 12 月 1~3 日的四篇文章（Threads 社区·Facebook 约会·Muse Charm·Messenger Kids）都不是这个内容。因此下文是直接阅读 TechCrunch（艾莎·马利克，12 月 2 日）和 Dataconomy（艾通·切莱比，12 月 3 日）·TechBriefly（12 月 3 日），只转述三家一致的部分，并以 Meta 帮助中心“AI 内容识别与标签”（显示“一天前更新”，12 月 3 日直接查阅）补充定义。TechCrunch 的图片标注为“Meta 提供”，看来是 Meta 向媒体提供资料的发布，但发布文本身我们没有读到。

三家一致的核心有四点。第一，**可能被误认为真实照片·视频的 AI 内容若没有 AI 披露，该帖子就失去“向新受众推荐”的资格**（粉丝仍可看到，不会被删除）。第二，**屡次不披露的账号，整个个人主页都会被排除出推荐对象。** 第三，若文件中含有行业标准 AI 信号，Instagram 会在**发布前弹出提醒**（Dataconomy·TechBriefly 写道在 Edits 应用中同样如此，若能确认工具名称还会显示该名称），帖子或个人主页被排除出推荐时也会告知。第四，补加披露或以“标记有误”申请复核后，资格会恢复。还有一个新标签 — **“Captured with a camera（用相机拍摄）”**。这是贴在 Instagram 确认为用相机拍摄、且只经过裁剪·亮度等最小编辑的照片·视频上的标签，三家媒体都写道“这个标签不影响触达，没有这个标签也不等于是 AI 制作”。AI 标签同样只是信息标识，不影响分发，这是 TechCrunch 的原话 — **减少触达的不是标签，而是“所需标签的缺失”**。

三家不同的地方。范围 — TechCrunch 以照片为中心写成“可能被误认为真实照片的内容”，Dataconomy·TechBriefly 则写了三类“照片般的图像·视频·逼真的音频”。相机标签的验证范围 — TechCrunch 是“可确认为用相机拍摄的”，Dataconomy 则更窄，是“可验证为用 Instagram 应用内相机拍摄的”。开始时间 — Dataconomy·TechBriefly 写 12 月 2 日开始，TechCrunch 把发布前提醒写成了将来时。Facebook — 只有 TechCrunch 写道“AI creator”标签改为“AI-generated Page”，没有标签的主页分发也可能减少。Instagram 的说法只出现在 Dataconomy — “AI 是强大的工具，是创作过程中日益增长的一部分”“这一变化是为了让人们在内容看起来像真的时候掌握背景信息”（没有负责人姓名），以及“我们的技术可能出错、可能漏掉”。三家都沉默的部分 — 是 Reels·探索·信息流中的哪个推荐面，重复的基准次数，检测方式（C2PA 这个名字哪里都没有，只有“行业标准信号”），AI 角色·虚拟网红是否例外，戏仿·明显虚构是否例外。

**“逼真的”定义在 Meta 帮助中心。** 12 月 3 日直接打开查看 — 对象是“用 AI 制作或修改的照片般的图像·视频、逼真的音频”，例子有真实人物·事件·地点的 AI 照片·视频、**AI 人物说话的逼真视频**、听起来像两人通话的音频、AI 制作的歌曲、把当时不在场的公众人物合成进去的真实照片。例外是卡通风格的风景、手绘·动画·绘画，以及背景虚化·美颜滤镜·色彩校正之类的细微编辑。标签有三种 — 帖子的“AI 内容”标签、贴在 Meta AI 制作内容上的可见水印，以及贴在有 AI 人物出现的账号上的“AI-generated profile（Instagram）”·“AI-generated Page（Facebook）”。帮助中心只写到“没有所需标签就分享逼真的 AI 内容可能会受到不利处理”，没有使用“排除出推荐”的说法。上面写着广告的标签规则不同。

背景是 8 月 31 日。直接阅读了 Engadget（卡丽莎·贝尔，8 月 31 日）和 WikiTree（宋泰燮，9 月 2 日） — Instagram 当天把原本可选的“AI creator”标签改为 **“AI-generated profile（AI 生成的个人主页）”**，并要求有 AI 人物出现的个人主页使用这个标签。没有标签的账号触达会减少（Instagram 发言人“可能很快会看到限制”），WikiTree 写道“在 Reels·探索标签页中不会向非粉丝推荐”，申诉在账号状态页面进行。使用了标签的账号不会仅因是 AI 人物而受到不利处理，照片修饰·润色文案·图形之类的细微 AI 使用不属于标签对象。也就是说，8 月是**账号层**（是不是 AI 人物账号），12 月是**帖子层**（这条帖子是否会被误认为真实）。Lia 是 8 月规则的对象，Lia 的每一条视频都是 12 月规则的对象 — 我们是当事方，所以不写这规则是否正确，只在下文“换作我们”中写适用情况。

## 2. Mistral — 词元里有水印，文件上有 C2PA 签名，但 API 是“默认关闭”（事实，公司发布·公司研究文章）

直接阅读了 Mistral 12 月 2 日的文章“Content authenticity and detection tools for generative AI transparency”（署名“By Mistral”）。设计是**独立的两层**。一层是水印 — “直接植入输出物本身、不显眼但机器可检测的信号”，文本的情况是在生成的词元中加入统计信号。另一层是文件输出物的元数据 — 以 C2PA（内容来源与真实性联盟）方式附上数字签名和时间戳。文章只说明文本水印和“文件输出物”的 C2PA，图像·音频水印和支持的文件格式则交给技术文档（我们没有打开）。

**默认值因产品而异。** 在面向消费者·办公的应用 Vibe 中，除 OCR 模型和语音转写模型外，“Mistral 与第三方模型都始终开启”。相反，**在 API 和 Studio 中默认关闭**，API 按每次请求用参数开启，Studio 由企业管理员用开关开启。检测有检测 API 和 **公开检测页面（mistral.ai/verify）** 两条路，C2PA 凭证也可以用第三方工具读取。局限也写在文章里 — “文本越长检测越可靠”，漏检和误检都存在，而且 **“即使文档只有一部分由 AI 撰写，整份文档也可能被标记”。** 部署方面，SaaS 无需设置，私有云“进行中”，自托管则由客户管理水印密钥·签名证书·密钥保管。文章写道应对“包括 EU AI 法在内”的监管是目的之一，但没有第 50 条这个条文编号，也没有检测率·误检率之类的数字和价格。

同一天发布的研究文章“Keyrings and TextOrca”（37 分钟篇幅，后半部分以摘要方式阅读）是那个水印的工作原理。只转述要点 — Keyrings 是在**采样时点**用密钥生成的随机数来挑选词元的水印，因此“不扭曲概率分布”（对没有密钥的人来说与普通的随机抽取无法区分），并且每次请求都从多个密钥组中隐蔽地选一个，所以即使重复同一个问题答案也不会收敛为一种，“保留多样性”是其特点。TextOrca 是其检测器，给出保守的 p 值。公司写的数字 — 在 256 词元长度的输出上、误检目标 0.1% 时，**检测出 91~95% 的带水印回答**，在 Qwen 系列的两个模型上也有同样的优势，质量差异“不显著”。全部是公司测量，0.1% 是目标值而非观测值。代码·权重是否公开以及许可证在文章中没能确认（前一篇文章写道“今年夏天把水印方案开源了”，但没有写那是否就是这项研究）。Google 那边的同一层是 SynthID — 第 3 条的 Gemini 4 Live 文章写了“所有音频流都有 SynthID 水印”，11 月 21 日 NO.53 的 Genie 4 API 也附有 SynthID。哪一方的水印更好的比较无法做，因为双方都没有给出相对数值。

## 3. Google Gemini 4 Live·Live Translate — 0.39 秒开口，2 秒内口译 70 种语言，默认声音是“说话者的声音克隆”（事实，公司发布·模型页面·模型卡·媒体）

直接阅读了 Google 博客 12 月 2 日的文章（首席研究员李博·埃文·克鲁，Gemini 音频团队）。公司写的数字 — **Gemini 4 Live 到首个语音的时间 0.39 秒**，比前作 Gemini 3.8 Live（1 秒以上）快“3 倍以上”；语音代理评测 **Tau Voice v2 上 79.6%**（3.8 Live 为 65.1%）；**Live Translate 的口译启动从 3 秒以上缩短到 2 秒以内**，70 种以上语言；AI Studio 和 Live API 中**预设声音 2,000 种以上**。翻译质量是 Google 用 12 个语言对·1,500 个语音片段跑的自动评测，正文没有分数数字，只有图表。“主动视频（proactive video）” — 持续观看摄像头或屏幕、场景变化时主动开口的功能 — 的基准测试也只写了“在已报告的分数中领先”而没有数字，脚注写道竞争模型的分数取自论文·博客。可用的地方 — Gemini 4 Live 在 Gemini 应用（Gemini Live）·Antigravity（语音模式）中立即可用，搜索的 Search Live 陆续推出，开发者可用 AI Studio 和 Live API 预览版，企业版“即将”。Live Translate 在 Google 翻译应用（Android·iOS，全球，任何耳机）·Meet（AI 订阅者）·AI Studio·Live API，以及**12 月 10 日上市的智能眼镜上，美国和韩国先行**。Gemini 应用新增了包括韩国在内六个地区的本地口音声音。两句话单独记下 — “**所有音频流都有 SynthID 水印**”，以及“自定义声音克隆在 Gemini API 3 级（Tier 3）项目中须经**口头同意确认**之后”。

价格在官方文章中没有，于是打开了文档。直接阅读了 **Live Translate 模型页面**（ai.google.dev 地址 302 跳转到 aistudio.google.com，“最近更新 2026 年 12 月”） — 模型代码 gemini-4-live-translate，稳定版，输入 16,384·输出 32,768 词元，**每 100 万词元输入 3.50 美元·输出 21 美元**（按音频每分钟换算约 0.0368 美元），有免费层级，70 种以上语言·4,900 个以上语言对，**“默认声音是说话者的即时语音克隆”**，也可以从 2,000 种预设中选择，用 Voices API 制作的声音不能用。不支持思考（thinking）·函数调用·搜索接地·缓存·批处理。“可以从 3.5 Live Translate 预览版直接换用，**词元价格无变动**”是该页面的原话。Gemini 4 Live 的价格在 Gemini API 价格页面（显示“当前：Gemini 3.5”）没有找到，PPC Land（路易斯·里霍，12 月 3 日）也写道“价格页面上还没有”，The Decoder（马蒂亚斯·巴斯蒂安，12 月 2 日）写道“音频输入 3·输出 12 美元，与 3.8 Live 相同” — 只有一家媒体，所以 Gemini 4 Live 的值暂作未确定。Gemini API 变更日志到 12 月 4 日早上为止还没有这次发布的条目（最新为 10 月 30 日）。DeepMind 模型卡“Gemini 4 Audio”（12 月 2 日）也直接读了 — 两个模型是在 Gemini 3 Pro 基础上叠加 Gemini 4 Hydrogen 的扩展，知识截止 2025 年 1 月，基准测试数值不在卡片上而是链接到外部评测页面，已知局限是幻觉·延迟·词元过度使用。**词元上限在文档之间不一致** — 模型卡写两个模型都是输入 128K·输出 64K，模型页面写 Live Translate 为 16,384·32,768（PPC Land 也写了同样的差异但没能解释）。

媒体补充的两点。The Decoder 写道，Tau Voice 2.0 是 Artificial Analysis 的排名，Gemini 4 Live 的 79.6% 是**第 4 位** — 前面是 Phonic 1.1（87.1%）·LingX-Live-1（80.7%）·GPT-Live-1 Astra（80.4%），后面是 Grok Voice 3.0（66.9%） — 如此写道（官方文章没有写评测主体，我们也没有打开 AA 语音排行榜）。它还读取 Google 的图表写道，口译**启动**以 1.83 秒最快，但**到口译结束为止的延迟为 4.81 秒，比前作（4.00 秒）·GPT-Realtime-Translate（4.43 秒）更长**，翻译质量 0.64 对 Qwen 3.8 LiveTranslate 0.66，自然度 3.08 对 3.23 — 这是一家媒体从图表读出的数值，只作为线索。VentureBeat（12 月 2 日）的标题是“比 ElevenLabs·OpenAI 顶级语音模型便宜约 3 倍”，但没有读正文，不知道比较基准。

## 简讯四则（事实，公司发布·媒体）

- **抗量子密码转换联合声明（12 月 2 日）**（Anthropic 当事方 — 仅事实） — Anthropic 公告栏和 OpenAI 公告栏发布了同一篇文章，直接阅读了 Anthropic 一方。签署方九家 — Amazon·Anthropic·Apple·Cloudflare·Google·Meta·Microsoft·OpenAI·Oracle。内容很短 — 支持美国 CISA 的联合指南（以近期密码·网络能力的进展为由，要求“尽快”迁移到 NIST 抗量子密码标准），并将帮助组织和政府转换。没有期限·数字·各公司的个别承诺。“为什么是现在”不在声明正文中，同一天在社交网络上流传的“NSA 要求停止密码研究”之类的传言是未经证实的 X 帖子，所以不写。按照安全类文章的原则，不涉及手法·漏洞。
- **OpenAI Dots 向 Plus 全球扩展（12 月 2 日）** — 直接阅读了官方文章。Dots 是 9 月介绍的“穿梭于应用和网站之间、承担常设职责”的个人助理代理（在云端计算机上运行，连接邮件·日历·Drive，可从 ChatGPT·Slack·CarPlay·iMessage/RCS 调用）。这次 **Plus 全球**，扩展到 EEA·英国·瑞士的各套餐，Enterprise 默认开启且 **2027 年 1 月 13 日前免费·14 日起计费**，以“临时提高的用量”包含在 Plus·Pro·Business 中（无数值），由 dot 发起的 Codex·Work 任务从套餐额度中扣减。钱包支付（Amex·Chase·Mastercard·Visa）**仅限美国 Plus·Pro**。没有单独定价。是 11 月 14 日 NO.47 的“ChatGPT 钱包”和 NO.60 “买方代理”的后续资料。
- **OpenAI–Salesforce 扩大合作（12 月 2 日）** — 官方文章直接阅读。ChatGPT 的 Salesforce 插件以测试版获得 Marketing Cloud·Revenue Cloud 工作流和新的 Sales Cloud 技能，可用语音查询客户数据，可把常设工作交给 dots（在 Slack 共享频道中也可以）。Salesforce 向全体开发者·知识工作者提供 ChatGPT Enterprise·Codex，并参与 Daybreak 计划。管理员控制插件访问和写操作许可，记录变更由用户在屏幕上批准。没有价格·席位数·GA 日期（合作关系自 2023 年起）。是 NO.57 “权限的形状”表中的“写操作开关”案例。
- **AWS 将 Claude 放进客户数据中心（12 月 2 日）**（Anthropic 当事方 — 仅事实） — 直接阅读了 TechCrunch（朱莉·博特，12 月 2 日）。在 re:Invent 上，AWS 与 Anthropic 宣布让企业可以在自己的数据中心运行 Claude，路径是 AWS AI Factories（放在客户设施内的全托管系统）和 Bedrock，芯片是 Trainium·NVIDIA，电力和空间由客户承担，“Nitro v7”隔离工作负载，使模型提供方和 AWS 无法看到提示词·输出·文件（AWS 的说法），这是报道内容。“Claude Managed Agents for Amazon Bedrock”也一并发布。**是哪个 Claude 模型、日期、价格、引语、官方发布链接，报道中都没有。** 与 NO.63 “简讯”中的 OpenAI–AWS 发布是同一场活动 — 两家都是我们付费的公司，不写哪一方的发布更好的评价。

## 把三份文件放在一起读（解读）

第一，**“AI 披露”分成了四层，每一层贴标的人都不同。** 账号层（Instagram 8 月，由运营者贴）— 帖子层（Instagram 12 月，由运营者贴、平台用信号确认）— 文件层（C2PA 签名，由模型公司贴、第三方工具读取）— 词元·音频层（Mistral Keyrings·Google SynthID，由模型公司植入、只有该公司的检测器能读）。NO.49 中我们把“谁来披露”分成了广播方·平台·法律，而本周的文件要求在那张表里加一列“层”。Instagram 的惩罚只落在运营者贴标的两层上，平台用于判断的“行业标准信号”来自第三层 — 如果我们经过编辑工具时抹掉了那个信号，发布前提醒也会消失，那么是否贴标签就完全留在我们手里。这不是省事的一边，而是危险的一边。

第二，**默认值因产品而异，而且没有写明不同的理由。** Mistral 的应用（Vibe）始终开启、API 则关着，Google 对全部音频开启、对声音克隆设了同意确认，Instagram 的“用相机拍摄”标签只在平台能够确认时才贴。12 月 2 日的 NO.63 中，我们看着 Google 搜索的训练控制开关写道“关闭语句的价值取决于默认值和位置”，标识开关也一样。API 默认关闭在给开发者“不标识的自由”的同时，对于像 EU 第 50 条那样要求“机器可读标识”的一方来说，是**把开启的责任推给开发者**的设计。我们是用 API 生成文章和翻译的一方，所以这个默认值是必须写进我们设置表的值。

第三，**口译的默认声音变成了“说话者的克隆”，而那个克隆版本上带有水印。** 把 Google 文档的两句话（默认语音是即时克隆·所有音频都有 SynthID）代入 Lia — 把 Lia 的韩语脚本用 Live Translate 转成英语，结果是“像 Lia 的声音、带有 Google 水印的英语语音”。Lia 规则（英文单独画面·明示 AI 人设）现在还需要再加两行：“含有哪家公司的水印”和“同意声音克隆的人是谁”。0.39 秒和 2 秒作为数字令人印象深刻，但如果 The Decoder 从图表读出的“口译完成延迟 4.81 秒”属实，就意味着“开口快、结束晚”，所以在我们的测试中必须分别测量开始时间和结束时间。

## 换作我们 — 运营电商·应用·AI 网红的小团队本周要做的三件事（实战）

1. **把 Lia 账号的“披露检查表”按四层重写。** 在 NO.49 的 AI 披露表和 NO.62 实战 3 的“机器可读标识”列中加入本周的四层 — ①账号：今天确认 Instagram “AI-generated profile”标签是否在 Lia 的个人主页上开启，并留下截图（TikTok 另行确认其自身的标签规则）。②帖子：Lia 的视频·图像全部是“AI 人物说话的逼真视频”，没有例外，每次上传都开启 AI 披露 — 把规则写成**即使没有弹出提醒也开启**，而不是“弹出发布前提醒才开启”（因为信号可能在编辑中消失）。③文件：我们使用的生成·编辑工具是否附加 C2PA 签名、编辑·压缩·重新上传后是否还保留，按工具逐一写一行，不知道就写“不知道”。④水印：用哪家公司的模型制作的语音·视频（意味着含有该公司的水印），写在文案备注栏里。收到被排除出推荐的通知时，按“添加标签 → 申请复核”的顺序处理并记下日期。我们是当事方，所以不评价这规则是否正确，只是遵守。
2. **为用 API 生成的文章·翻译制作一张“标识设置表”。** 对 AP News 翻译版（5 个语种）·应用说明文·商品描述这类我们用模型 API 生成的每一种输出物，填写“哪家公司的模型 / 水印默认值（开启·关闭·无）/ 我们是否开启了 / 是否有 C2PA 签名 / 供人阅读的披露位置”五栏。目前确认的值只有 Mistral API “默认关闭·用请求参数开启”、Google Live 音频“始终开启”，我们主要使用的 Anthropic·OpenAI 模型的文本是否有水印，本文没有确认，因此标为“需确认”（制造商是当事方，不下断言）。AP News 翻译页面的“AI 翻译·母语者审校前”横幅，是这张表“供人阅读的披露”一栏中已有的值。Mistral 的“即使只有一部分是 AI，整份文档也可能被标记”这句话，在确定像本文这样“与 AI 共同撰写、经编辑审校”的文档的标识文字时作为参考 — 写成“与 AI 共同撰写·审校”而不是“AI 撰写”的理由就在这里。
3. **用“开始·结束两只表”在面向外国人的三款应用和 Lia 上测试 Live Translate。** 把面向外国人的应用的 10 条说明语句（韩语→英语·越南语·日语）和一段 30 秒的 Lia 脚本用 Gemini 4 Live Translate（模型代码 gemini-4-live-translate）跑一遍，分别测量①到口译开始②到口译结束两个时间，并按每分钟 0.0368 美元计算每件成本，填入 NO.46·52 的每任务成本表（含日期列 — Gemini 4 Live 的值未确定，所以只填 Live Translate）。声音**从 2,000 种预设中选择，关闭默认值（说话者克隆）** — 因为要克隆 Lia 的声音，必须先确定“口头同意”由谁来做，而 Lia 是 AI 人设，这个问题没有答案。把结果中含有 SynthID 这一点写进第 1 条检查表的④栏，12 月 10 日眼镜上市（含韩国）作为 Lia 视频的素材候选。Lia 的脚本中以学习的语气加入“不写‘AI 制作’就会被踢出推荐 — 所以我写”，但“简讯”的第一·第四条（Anthropic 当事方）不在脚本中涉及。

## 这次没有选的

TechCrunch（丽贝卡·贝兰，12 月 1 日独家）对 Gray Swan “奖励黑客”的追踪 — OpenAI·Anthropic 模型得分低、其他公司模型得分高的结果 — 是对撰写本文的 AI 的制造商有利的排名，因此不放进正文，只留标题（原文 grayswan.ai/hazards/reward-hacking 未查阅）。OpenAI 的“How we measure alignment”（12 月 3 日）·“The demand for frontier intelligence”（12 月 2 日）只看了标题。TechCrunch 的“OpenAI 与 SpaceX 签新合同后撤回对 Cursor 的封锁”（12 月 2 日）作为 NO.62 “简讯”（Cursor→Grok Build）的后续资料，只记标题。“Perplexity 抓住了试图窃取词元的自主 AI 黑客”（12 月 2 日）按安全类文章的原则（不记手法）只留标题。Mistral 的 GLM-5.4 托管（12 月 2 日，1.4/0.14/4.4 美元·EU 端点）·Crash Dynamics·Voxtral Transcribe 3 是 NO.51 的后续资料。Google 的“用 Gemini 4 做的 14 个项目”·CellGemma·Ask Family Link（12 月 1~2 日）只看标题。promppy 上出现的“Gemini API 支持在对话中途更改系统指令·工具”没有原文链接，变更日志中也没有，未确认。Amazon Ergo 登上 Hugging Face 趋势第 1 位（ZDNet 转述）·MiniMax-M4（X 帖子）未确认一手来源。Apple Watch 的 Claude 语音（12 月 1 日，当事方）只留标题。**12 月 3 日（周四）没有每日执行记录，因此没有当天的草稿**（不追溯）。

## 这则消息中未能确认的

- Instagram 12 月 2 日规则的**官方发布文章没有找到。** 只转述了三家媒体一致的部分，范围（仅照片 vs 照片·视频·音频）·相机标签验证范围·开始时间因媒体而异，照原样写下。“排除出推荐”的对象面（Reels·探索·信息流）、重复基准、检测方式（是否 C2PA）、AI 角色·戏仿例外哪里都没有。Meta 帮助中心的“一天前更新”是相对显示，不知道确切的更新日期。Instagram 的引语只有 Dataconomy 一家。
- Mistral 的文章中没有检测率·误检率·价格，图像·音频水印和支持的文件格式被交给技术文档，没有打开。Keyrings 的 91~95%·0.1% 是公司测量，0.1% 是目标值。代码·权重公开和许可证没能确认。Mistral 的检测页面无法判定其他公司模型的文本，这在设计上理所当然，但我们没有测试。
- Gemini 4 Live 的**价格未确定**（没有官方文章·价格页面，The Decoder 一家“3/12，无变动”）。Live Translate 3.50/21 美元·“无变动”来自模型页面直接阅读。词元上限在模型卡（128K/64K）和模型页面（16,384/32,768）之间不一致。Tau Voice 排名（第 4 位）和口译完成延迟 4.81 秒·质量 0.64·自然度 3.08 是 The Decoder 从 AA 排行榜和 Google 图表读出的，我们两者都没有打开。翻译质量·主动视频基准测试的数字不在官方文章正文中。VentureBeat 的“便宜 3 倍”比较基准不明。变更日志中还没有这次发布。
- “简讯” — 抗量子密码声明没有期限·数字，也没有写背景。Dots 的“临时提高的用量”的数值和期间、是否包含 Free 套餐都没有。Salesforce 文章中没有价格·GA 日期。AWS 本地部署 Claude 只有 TechCrunch 一家，报道中没有官方发布文链接·模型·日期·价格 — Anthropic 是当事方，没有添加报道之外的事实。
- 没有任何一份文件是我们复现或测试过的。“换作我们”的三行本周开始，结果写在下一篇文章里。

## 一并阅读的文章

直接打开并核对了性质不同的来源。分公司发布·官方文件、媒体报道、我们之前的文章三部分记录。

**公司发布·官方文件**

- [AI content identification and labelling on Meta products（Meta 帮助中心，12 月 3 日直接确认）](https://www.meta.com/en-gb/help/artificial-intelligence/1783222608822690/) — 英文，“逼真的”定义·例子·例外·三种标签·“没有所需标签就分享可能会受到不利处理”
- [Content authenticity and detection tools for generative AI transparency（Mistral AI，12 月 2 日）](https://mistral.ai/news/content-authenticity/) — 英文，词元水印 + C2PA 两层·Vibe 始终开启·API/Studio 默认关闭·检测 API·公开检测页面·局限语句·无数字
- [Keyrings and TextOrca: a diversity-preserving, distortion-free watermark and a stronger detector（Mistral AI，12 月 2 日）](https://mistral.ai/news/keyrings-textorca-watermark/) — 英文，采样时点水印·无扭曲·保留多样性·256 词元·0.1% 目标·91~95%（公司测量）
- [Introducing Gemini 4 Live and Gemini 4 Live Translate（Google，李博·埃文·克鲁，12 月 2 日）](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) — 英文，0.39 秒·Tau Voice v2 79.6%·2 秒以内·70 种以上语言·2,000 种声音·SynthID 全面·口头同意·眼镜 12 月 10 日·无价格
- [Gemini 4 Live Translate 模型页面（Google AI Studio 文档，12 月更新）](https://aistudio.google.com/docs/models/gemini-4-live-translate) — 英文，3.50/21 美元·每分钟约 0.0368 美元·16,384/32,768·4,900 个以上语言对·默认语音为说话者克隆·“词元价格无变动”
- [Gemini 4 Audio（Live、Live Translate）模型卡（Google DeepMind，12 月 2 日）](https://deepmind.google/models/model-cards/gemini-4-audio) — 英文，基于 Gemini 3 Pro·128K/64K·知识截止 2025 年 1 月·无基准测试数值
- [Joint statement on transition to post-quantum cryptography（Anthropic，12 月 2 日）](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) — 英文，9 家公司签署·支持 CISA 指南·无期限·数字。当事方。
- [Bringing dots to more people in ChatGPT（OpenAI，12 月 2 日）](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) — 英文，Plus 全球·EEA/英国/瑞士·Enterprise 1 月 13 日前免费·钱包支付仅限美国
- [OpenAI and Salesforce expand their partnership（OpenAI，12 月 2 日）](https://openai.com/index/expanding-our-salesforce-partnership/) — 英文，插件测试版·语音查询·委托 dots·写操作开关·无价格

**媒体报道**

- [Instagram cracks down on undisclosed realistic AI-generated content（TechCrunch，艾莎·马利克，12 月 2 日）](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/) — 英文，排除出面向新受众的推荐·屡次则个人主页·发布前提醒·“Captured with a camera”·Facebook “AI-generated Page”·无官方文章链接
- [Instagram Limits Reach of Unlabeled Realistic AI Content（Dataconomy，艾通·切莱比，12 月 3 日）](https://dataconomy.com/2026/12/03/instagram-limits-reach-of-unlabeled-realistic-ai-content/) — 英文，图像·视频·音频·12 月 2 日开始·应用内相机验证·Instagram 声明·“可能出错”
- [Instagram limits reach of unlabelled AI-generated content（TechBriefly，12 月 3 日）](https://techbriefly.com/2026/12/03/instagram-limits-reach-of-unlabelled-ai-generated-content/) — 英文，“不会仅因 AI 制作而减少触达”·发布前提醒中显示工具名称
- [Instagram will demote AI-generated influencers if they don't clearly label their account（Engadget，卡丽莎·贝尔，8 月 31 日）](https://www.engadget.com/2246914/instagram-will-demote-ai-generated-influencers-if-they-dont-clearly-label-their-account/) — 英文，“AI-generated profile”标签·无标签账号触达缩减·申诉
- [Instagram 强制 AI 网红“公开身份”…没有标签则限制 Reels·探索曝光（WikiTree，宋泰燮，9 月 2 日）（原标题为韩文）](https://www.wikitree.co.kr/articles/1156624) — 韩文，8 月 31 日规则·Reels·探索非粉丝推荐排除·细微 AI 使用除外
- [Google launches real-time audio models Gemini 4 Live and Gemini 4 Live Translate（The Decoder，马蒂亚斯·巴斯蒂安，12 月 2 日）](https://the-decoder.com/google-launches-real-time-audio-models-gemini-4-live-and-gemini-4-live-translate/) — 英文，AA Tau-Voice 第 4 位·图表数值（4.81 秒·0.64·3.08）·价格 3/12（一家）
- [Google's Gemini 4 Live cuts spoken reply delay to 0.39 seconds（PPC Land，路易斯·里霍，12 月 3 日）](https://ppc.land/googles-gemini-4-live-cuts-spoken-reply-delay-to-0-39-seconds/) — 英文，Live Translate 3.50/21·Gemini 4 Live 价格未刊载·词元上限不一致·各层级上限
- [AWS is making Anthropic Claude available on-premises for the first time（TechCrunch，朱莉·博特，12 月 2 日）](https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/) — 英文，AI Factories·Bedrock·Nitro v7·无模型·日期·价格。当事方。

**我们之前的文章**

- [“AI 带来的客人”终于有了数字 — 保留记录、只关闭训练（AP News NO.63）](https://www.apholdings.kr/ko/news/ai-clicks-counted-and-history-kept-training-off/)
- [两家公司同一天说了“上限” — EU 第 50 条与机器可读标识（AP News NO.62）](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)
- [代理站到了“买方”（AP News NO.60）](https://www.apholdings.kr/ko/news/agents-on-the-buying-side/)
- [批准按钮落到了代理手里 — 权限的三种形状（AP News NO.57）](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/)
- [每周 AI 资讯 — Genie 4 API 的 SynthID（AP News NO.53）](https://www.apholdings.kr/ko/news/weekly-2026-11-21/)
- [“中间档”Gemini 4 Neon — 每任务成本表（AP News NO.52）](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)
- [没有带货主播也没有摄像机的直播进入了常规编排 — 谁必须披露（AP News NO.49）](https://www.apholdings.kr/ko/news/no-host-ai-broadcast-and-who-must-disclose/)
- [每周 AI 资讯 — ChatGPT 钱包（AP News NO.47）](https://www.apholdings.kr/ko/news/weekly-2026-11-14/)
- [出现了“日常使用的模型”一档 — 按每任务成本解读的方法（AP News NO.46）](https://www.apholdings.kr/ko/news/hydrogen-daily-driver-price-per-task/)
