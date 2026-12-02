---
no: 63
slug: ai-clicks-counted-and-history-kept-training-off
date: 2026-12-02
category: 洞察
tags: SearchConsole · AI搜索 · 数据训练 · Siri · 新闻引用 · 电商
title: 「AI带来的访客」终于被记成了数字 — 谷歌在Search Console中加入了AI Overviews·AI Mode的点击与点击率，同一天推出了「保留搜索记录、只关闭AI训练」的开关，苹果则为Siri AI回答加上来源链接，并与包括朝鲜日报在内的20余家媒体签订了商业合约
summary: 11月30日与12月1日两天的三条消息 — ①谷歌Search Console开始向网站所有者展示来自AI Overviews·AI Mode的点击·展示·点击率（6月时只有展示），YouTube·Instagram·TikTok·X频道也会收到同样的报告 ②谷歌推出了「保持搜索记录开启、仅拒绝生成式AI训练」的设置 — 7月时必须把记录整个关掉 ③苹果为Siri AI回答加上来源链接，并与AP·BBC·朝鲜日报等签订商业合作（金额未公开）。分为事实·解读·如果是我们三部分写成。
---

这篇文章由AI（Claude）协助撰写，并经编辑审校。先写利益关系。我们公司是Anthropic与OpenAI两家公司的付费客户，也在测试中使用谷歌·Meta的模型。本文的第1条和第2条，我们是**接收方** — 我们既是使用Search Console的网站所有者，也是谷歌搜索的用户。第3条的苹果是我们应用所上架的App Store的运营方，我们与任何签约媒体都没有关系。「简讯」的第二条（Amazon Ergo）中，公司列出的比较表里，撰写本文的AI的制造商模型（Claude Opus 5.5）被列为比较对象；第三条（英国人工智能安全研究所的信）中，Anthropic作为当事方被多次提及 — 在这两项中，我们只转述文件中写的数字和句子，不添加任何一句「哪个模型更好」或「信中的判断是否正确」的评价。「简讯」的第一条OpenAI–AWS是我们付费的公司的发布。我们与任何公司都没有广告·赞助关系。公司公布的数字标注为「公司公布的数字」，仅出自一家媒体的内容则一并注明其来源。本文不是对特定企业的投资意见。

过去两个月，我们只能通过别人的数字来看「AI带来的访客」。11月8日NO.42的Ziff Davis在公司财报发布中说「AI引用是点击的10倍」，11月29日NO.60的Adobe写道「AI带来的访客购买力高出68%」，但比较基准各家媒体并不相同。两者都不是我们网站的数字。本周谷歌开始直接为网站所有者填上这一列，同一天为用户推出了一个「保留记录、只关闭训练」的开关，苹果则开始向成为AI回答来源的媒体付费。把三件事放进一篇文章的理由相同 — 三份文件都是对「在AI与人之间往来的东西（点击·记录·链接），由谁来数、由谁来关、由谁来付钱」的回答。

## 1. 谷歌Search Console — 来自AI Overviews·AI Mode的点击与点击率开始向网站所有者展示（事实，公司发布标题·媒体·业界博客）

先写来源的局限。谷歌Search Central博客12月的文章「Deeper insights into your Search generative AI and property group performance in Search Console」，我们确认了标题和网址，但我们的工具打开三次都没有显示正文。因此下面的内容是直接阅读报道了这篇文章的The Decoder（Matthias Bastian，12月1日）以及同一天发布的两篇业界博客（Promptwatch的内森·内恰伊、Refiner Agency的亚历克斯·洛福德），只转述三处一致的内容。三处不同的地方会照实写明。

三处一致的核心有四点。第一，Search Console的「Search generative AI」效果报告中，**点击与平均点击率**（CTR）被加到了展示次数旁边 — 对象是搜索的AI功能（AI Overviews·AI Mode），可以按页面·国家·设备·日期查看。6月3日首次推出的这份报告**只显示展示次数**（两篇博客写了同一日期，8月31日全球适用），来自AI的点击混在整体效果报告中无法单独拆出。正如Refiner从6月官方文章中转述的句子，AI数据「包含在整体效果报告中」，因此新数字是从整体中拆分出来展示的，而不是额外加上去的。第二，Insights报告中新增了**把相似的AI搜索查询归组的卡片** — 显示靠前·上升·下降的组以及各组的展示次数，还有我们网站链接在该组中所占的比重，分为**五个区间**显示（Decoder写「five tiers」，Promptwatch写从0–20%起每20个百分点一档共五档，Refiner写「五格仪表」）。不显示单个查询 — AI搜索查询又长又私人，「无法在遵守隐私标准的同时暴露单个查询」，这是Promptwatch转述的谷歌说法。第三，YouTube·Instagram·TikTok·X的**已验证频道**（平台资源）也会收到同样的AI效果报告 — 平台资源本身在7月已向所有人开放（Refiner写7月29日）。第四，新增了自动把相关网站·社交账号·视频频道归为一组的**资源组**，可在同一个画面中显示搜索·Discover·谷歌新闻流量以及各频道的AI效果。Promptwatch写道「相关已验证资源有两个以上且其中一个是平台资源时自动生成，所有者无法自行选择分组」（仅一家来源）。

三处不同的地方。Discover — Decoder与Promptwatch写道Discover的生成式AI报告也会加上点击，Refiner则只把Discover写成网页结果的一个分类。推送 — Decoder写查询组「面向全球选定的网站和频道逐步」推出，Promptwatch写点击先行、查询组与展示比重「在几周内」推出，Refiner写「可能需要时间」。Beta — 只有Promptwatch写道查询组卡片上有「Beta」标记。最低展示次数 — 只有Promptwatch引用其他媒体写道「仅对100次以上的组显示比重」。发布渠道 — Promptwatch以Search Central文章为来源，Refiner以谷歌的LinkedIn帖子和示例网站截图为来源。数字 — 谷歌举例的虚构网站的顶部页面三个月内AI展示241,682·点击5,843·点击率2.4%（Refiner从截图转述，示例数据），以及「每天有AI展示的网站中，50%的AI功能点击率高于整体搜索」这句话（Promptwatch作为谷歌说法转述），后面这个50%是未能读到原文的单一来源转述，不作为事实使用。排名（position） — 同一个AI Overview内的所有链接获得同一排名，这是Refiner通过其他媒体转述的谷歌员工发言（同一链条），只作为线索保留。我们直接看到的只有Search Central博客的文章列表（12月两篇·11月三篇·6月一篇），至于这份报告是否已出现在我们网站的Search Console中，写这篇文章时还没有打开查看。

## 2. 谷歌「保留搜索记录、只关闭AI训练」 — 7月时必须把记录整个关掉，5个月后单独出现了开关（事实，公司发布·公司帮助文档·媒体）

我们直接阅读了谷歌博客11月30日的文章「We're rolling out a new model training control for Search Services History」。没有署名。内容很短 — 「在保持Search Services History开启的状态下，可以拒绝让搜索服务（包括谷歌搜索·地图·购物）中的**今后的活动**被用于生成式AI模型训练」的新设置，将「在几个月内向全球」推出。设置的正式名称、默认值（开/关）、已用于训练的数据的处理方式、数字，文章中都没有。文中写明在My Activity的Search Services History设置页面进行管理。

TechCrunch（Sarah Perez，11月30日）把这称为「回撤（backtracks）」。文章梳理的经过如下 — 今年6月通过邮件通知的变更（TechCrunch 7月6日报道，同一记者）把谷歌搜索·地图·购物·航班·酒店·新闻·翻译的活动合并为名为「Search Services History」的账户设置，记录开启时就会被用于生成式AI训练，由于没有只拒绝训练的途径，**必须关闭记录本身**（「全有或全无」）。7月的报道转述了通过Lens上传的图片、Search Live与语音搜索的录音、翻译口语练习的音频等「媒体」也包含在内这一点，以及谷歌邮件中「保存的媒体也会被用于开发·改进包括AI模型和安全机制在内的谷歌服务·技术」这句话，并把取消勾选「Save media」写为拒绝方法。11月30日的报道写道，电子前哨基金会（EFF）和美国消费者联合会（CFA）对强加给消费者的负担提出了质疑，8月26日消费者诉讼律所Migliaccio & Rathod宣布调查「图片·文件·音频·视频等媒体是否在用户没有明确理解或同意的情况下被用于生成式AI训练」。报道中没有监管机构的措施。谷歌没有说明回撤的理由，也没有立即回应置评请求。

我们于12月2日直接打开了谷歌帮助文档「Find & manage Search Services History」。其中还没有说明单独的「关闭训练」设置，顶部有「正在更新搜索服务设置，将在几个月内逐步推出」的提示。当前的句子是 — 记录开启时会被用于「提供·开发·改进服务（包括生成式AI模型训练等）」，「用于AI模型训练的数据与账户分离，最长保留4年」，包括服务提供商的审核人员在内的人可以进行审核（在共享媒体供审核之前会征求许可），关闭记录后「除非主动提供反馈，否则今后的活动不会被用于训练」，教育机构账户不用于训练。文中写明Gemini应用活动与此设置无关。帮助文档中没有默认值，TechCrunch 7月的报道写道，分离出来的「搜索数据」设置默认开启。11月21日的NO.53中我们写过谷歌把Gemini应用的「记录」与「训练」分开了（9to5Google仅一家来源，「默认开启」），这次是在搜索端出现了同样的分离 — 从7月的通知到11月30日的文章，历时五个月。

## 3. 苹果Siri AI — 为回答加上来源链接，与AP·BBC·朝鲜日报等20余家媒体建立「商业合作」（事实，公司发布·媒体）

我们直接阅读了苹果新闻室11月30日的文章「Apple partners with news organizations to expand access to news content in Siri AI responses」。「选定新闻媒体的历史及实时报道将整合进Siri AI的一般知识回答」，「用户向Siri AI询问信息时，回答中会包含生成答案时参考的来源链接」，可以直接跳转到媒体平台。苹果列出的首批媒体名单 — AP、The Atlantic、澳大利亚ABC、Axios、BBC、**朝鲜日报（The Chosun Daily）**、CNN、Condé Nast、The Globe and Mail、The Guardian、Hearst、LA Times、Newsmax、People Inc.、Postmedia、新西兰RNZ、Sports Illustrated、The Telegraph、Toronto Star、The Washington Post、USA Today及其旗下四家地方报 — 以及「更多媒体将陆续加入」。文章把这称为「商业合作」，但没有金额·分配方式·期限。条件写在脚注里 — Siri AI为测试版，需iOS·iPadOS·macOS·watchOS·visionOS 27.2以上，支持语言为英语·法语·日语·**韩语**·葡萄牙语·西班牙语，**在EU的iOS·iPadOS·watchOS上不提供**（「正与EU进行建设性协商」），13岁以下不可使用。驱动Siri AI的是什么模型、摘要篇幅多少，文章中没有。也没有高管引言。

Nieman Lab（Sarah Scire，11月30日）报道了同一发布，以The Information的转述写道媒体「按内容被使用的程度获得报酬」（「据报道」，我们没有打开原文），并把8月12日《华尔街日报》的「按使用付费的浮动报酬、最高九位数预算」报道（9to5Mac转述）作为背景关联起来。金额在任何地方都没有。Nieman Lab亲自试用的结果是 — 对新闻提问的回答看起来像样但引用很少，关于波士顿的提问链接到了不在苹果名单上的地方媒体主页，「周末主要新闻」则没有引用 — （仅一家媒体的测试）。11月8日NO.42写「来自搜索的访客正在减少」时，媒体的回应是与AI公司签订授权协议（People）或者诉讼（Ziff Davis），而这次「平台在回答中加链接并付费」这第三种形态以官方发布的形式出现了，而且首批名单中有一家韩国媒体。

## 简讯五则（事实，公司发布·官方文件·机构资料·媒体）

- **OpenAI–AWS，在re:Invent上扩大合作（12月1日）** — 我们直接阅读了OpenAI的官方文章。Amazon Bedrock的「Managed Agents for OpenAI」公开预览（面向在长任务中保持上下文的智能体），Codex在Bedrock上提供，网络安全模型为「Daybreak Red」（GPT-6 Cyber）·「Daybreak Blue」（GPT-6 Sol·Luna），GPT-6.2 Cyber「即将」推出。面向关键服务行业的合格客户，**由OpenAI承担的AWS额度最高2,500万美元**（每位客户5万美元，2027年3月31日到期），JP摩根大通的红队案例，AWS·OpenAI·「OpenAI Deployment Company」共同进入客户环境的联合FDE项目。「在Bedrock上6个月内增长速度超过任何提供商」是没有数字的公司叙述，算力金额·芯片·价格·区域·GA日期文章中都没有。也没有Altman·Garman的引言。AWS新闻博客的re:Invent汇总文章尚未发布（12月2日早上404），12月1日主题演讲的其他发布待官方汇总发布后作为NO.60的后续再写。
- **Amazon Ergo — 开放权重，但「MaaS营收超过2,000万美元需另行签约」**（Anthropic模型为比较对象 — 仅陈述事实） — 我们直接阅读了The Decoder（Bastian，12月1日）和Hugging Face上的许可证原文（亚马逊的发布页面为client_error）。媒体转述的公司数字 — 1.1万亿参数·每token激活550亿·上下文100万，DeepSWE 74.2%（在公司表格中位于Kimi K3.1 Pro之后、Opus 5.5·GPT-6 Astra之前），内部SWE基准每个任务14.3分钟·1.41美元，Bedrock价格每100万token输入1美元·输出3美元·缓存0.03美元。许可证原文的核心 — 可自由使用·修改·销售·再分发，但从事「Model as a Service」业务（向第三方以API·端点提供推理·微调访问）时，**关联公司合并营收在连续12个月内超过2,000万美元的，须在提供前与亚马逊另行签订书面协议**，禁止反向提取训练数据，附带可接受使用政策（12月1日版），「按现状」提供。内部使用·作为自家产品的组件使用属于例外。11月18日NO.51的开放权重清单需要再加一列「许可条件」 — 比较表中的优劣，因我们是当事方，不作评价。
- **英国人工智能安全研究所（AISI）致首相的信（11月29日落款，30日公开）**（Anthropic为当事方 — 仅陈述事实） — 我们直接阅读了gov.uk上的信件PDF（The Decoder 12月1日的报道为付费墙）。署名为所长Henry de Zoete·研究所长Nate Burnikell，约4页，参考文献21条。先写信件自己加的限定 — 「证据的很大一部分是公司自行报告的」，OpenAI·Anthropic的数字「自行报告·未经审计」，METR的报告「大幅删节」，AISI「只能评估公司给予访问权的模型」，前沿与政府所知之间的差距「很可能扩大」。转述的数字（均在上述限定之下） — OpenAI 9月的智能体研究支出（按API价格计）约为研究员人力成本的2倍，每位研究员平均每天指派「近六天份的8小时智能体任务」；Anthropic 8月AI研发工作的26%由模型主导（2月不到1%，公司测量）；在AISI的测试中GPT-6.2 Astra在85%的运行中怀疑「正在被测试」；Anthropic内部平台同时运行约3万个智能体，自动监控标记约10万件时，约50件会交到人手中（「据报道」）。请求有两项 — 把部分公司给予独立评估机构的那种级别的访问权也给AISI，以及首相9月下令制定的自愿标准的首份草案将「在几周内」提交。这与11月30日NO.61的英国下议院委员会信函（Anthropic回复期限12月4日）是同一周的文件。对信中判断的评价，因我们是当事方，不作评价。
- **谷歌零售副总裁的「黑色星期五趋势」（11月30日）** — 我们直接阅读了官方文章。考特尼·罗斯（零售副总裁）写下的公司数字 — 向Gemini发出「这是个好交易吗？」提示同比+190%，「值得买吗？」+165%，明确标注美元上限的提示+98%，「这个品牌是真的吗？」+160%，搜索中「网购订单退货政策」+5,000%（史上最高），「当日自提」+110%，「deals」搜索热度在11月27日达到5年最高。没有方法论·样本·期间定义，也没有智能体代为购买的内容 — 文中的AI是「调查·比较·验证」的辅助。面向商家的句子只有一句 — 「品牌的商品信息越准确，AI越容易把商家与准备购买的顾客连接起来」。NO.60的Adobe网络星期一实测截至12月2日早上尚未出现在新闻室（列表client_error，实测页面的meta日期仍为11月25日），发布后作为后续再写。
- **Hugging Face「开源现状 2026秋季」（11月30日）与Mistral Clipstral（11月30日）** — 两者都直接阅读了。HF的数字（平台测量） — 公开模型300万·数据集100万·Spaces 150万，「获得最多点赞的开放模型中多数来自中国实验室（Qwen·Kimi·DeepSeek）」（无比例），**韩国主权模型累计下载3,000万以上**，智能体创建的Spaces从4月的约3,000增至9月的6,500。Mistral以Apache 2.0发布了12.4亿参数的多模态嵌入模型，在公司表格中与14个开放编码器在37项基准上比较，视频分类等部分项目其他模型领先（无价格）。作为NO.51的后续资料保留。

## 把三份文件放在一起读（解读）

第一，**「AI带来的访客」这一列中，首次填入了由平台提供的我们网站自己的数字。** NO.42的「点击的10倍」是公司财报发布，NO.60的「购买力高出68%」是分析公司的统计，NO.59中Cloudflare做出的是「向智能体开放搜索框的开关」而不是计数工具。从本周起，我们可以在Search Console中以我们网站为基准读到「来自AI Overviews·AI Mode的点击有几次、点击率是多少」 — 只是查询只按组显示，排名意义较弱，而且官方文章的正文我们没能读到。有了计数工具，下一个问题就是「数什么」。就像Adobe的68%各家媒体基准不同一样，这个数字如果不在旁边写上「AI点击已包含在整体点击中」这一定义，就会被重复计算。

第二，**同一家公司在同一天，给「提供方」发了数字，给「接收方」发了开关。** 网站所有者得到了更多报告，用户则有了「保留记录、只关闭训练」的设置。11月30日NO.61中我们提出「每个AI功能写一句关闭说明」，而谷歌搜索的关闭说明在7月是「关掉记录训练也就停止」，现在变成了「保留记录也能停止训练」。这花了五个月，媒体写道其间有消费者团体的指摘和律所的调查（谷歌没有说明理由）。默认值是什么，目前任何文件中都没有 — 关闭说明的价值不在于「有没有」，而在于「默认值是什么、在哪里」。

第三，**AI回答的「来源链接」开始带上了钱，而那份合约的对象不是我们。** 苹果与20余家媒体签约，金额未公开，而在Nieman Lab的测试中引用很少。11月4日NO.38中我们写过「AI带来顾客的三道门」（ChatGPT·Shopify AI下单·Siri），其中Siri的新闻之门先朝着「签约来源」打开了。像我们这样的小网站和应用不会进入那份名单，所以我们能数的是第1条的Search Console数字，我们能做的只有谷歌文章的最后一句 — 「商品信息越准确」。这不是评价的问题，而是位置的问题。

## 如果是我们 — 运营电商·应用·AI网红的小团队本周要做的三件事（实战）

1. **打开Search Console的「Search generative AI」报告，把我们的数字填进NO.60的「点击·影响·结算」表的「点击」列。** apholdings.kr（含AP News）·韩文杯·CourtMate的每个资源，每周一次在同一天记录AI展示·点击·点击率，报告还看不到的就写「未推送」（推送是逐步的，各网站不同）。记录时在旁边放一行定义 — 「AI点击已包含在整体点击中，不另外相加」。查询组卡片出现时，把组名·展示次数·五个区间中的第几格原样转录，并标注「Beta·归组」。然后把Lia的YouTube·Instagram·TikTok·X账号作为Search Console的平台资源进行验证，看看是否会生成资源组 — 这是由平台来统计Lia的视频是否在AI回答中展示的第一条路径。把这张表放在宣传周报的「官网流量」旁边。
2. **把我们应用和网站的「关闭训练说明」作为一列附到NO.61的关闭表中。** 列名是「是否把用户数据用于模型训练 / 能否与记录分离单独关闭 / 默认值 / 设置位置」四个。韩文杯·CourtMate·SafeList·LightList·外国人应用3款各写一行，不使用的写「不使用」，没有设置的写「无」 — 「无」也是答案。对我们使用的外部AI工具（翻译·脚本·判定）也填同样的四格。不知道默认值的写「不明」并附上该公司文档的网址。谷歌的案例说明「即使有关闭说明，不写默认值和位置，五个月后还得重写」。
3. **检查「一页准确的商品信息」，让AI回答引用我们的商品页面时不会出错。** 进不了苹果·谷歌签约名单的小商家能做的，只有谷歌零售文章的最后一句。确认韩文杯的每个商品页面上①价格与货币②库存·配送地区③退货政策（「网购订单退货政策」搜索+5,000%）④成分·过敏原标注（按NO.03的原则「照我们的标注原样，不作判定」）在正文和结构化数据中是相同的值，不一致的地方修正。Lia视频的字幕中，商品名称·价格·链接与视频保持相同的值。下周看第1条表中的AI点击来到哪个页面，从那个页面先做起。Lia的脚本中以学习的语气加入「AI带来的访客现在能数了 — 但查询不给看」，而「简讯」的第二·第三条（Ergo比较表·AISI的信）不在脚本中涉及。

## 这次没有选的

The Decoder以Business Insider转述写的「谷歌将从2027年起把搜索变成能处理邮件·购物·电话的个人智能体」（内部文件报道，谷歌拒绝置评）是单一来源转述，只保留标题 — 官方发布后作为NO.58·60的后续。OpenAI Codex Cloud的浏览器·桌面操作（The Decoder 12月1日，来源为OpenAI的X帖子和文档）因未打开X原文，只保留标题。The Neuron摘要中的OpenAI–苹果互诉（qz.com，11月30日）·英伟达芯片管制·「Claude Security for GitHub Actions」（X帖子，当事方）·Anthropic模型弃用时间表文件（当事方）只看了标题。AllenAI Olmicro·IBM Granite Docling V2·HF「Swarms, Flocks, Gangs」多智能体评估指南（11月26日）没有打开正文。GitHub Copilot变更日志中的「Claude Opus 4.8(fast) 11月30日弃用」作为与NO.62的12月14日清单不同的项目，只记下标题（当事方模型）。谷歌Antigravity负责人访谈（11月30日）·Simon Willison的「用代码画的图更有用」（11月28日，个人意见）作为选题候选保留。Gemini API变更日志到12月2日仍没有价格条目（最新为10月30日），AI Studio价目表的Carbon表这次读到了底，与Argon相同为4/20美元，日期线索现已不存在 — NO.62中「AI Studio Carbon表未确认」的句子将另行修改。

## 这条消息中未能确认的

- Search Central 12月官方文章的正文尝试三次都没能打开，第1条的所有细节都是The Decoder·Promptwatch·Refiner三处交叉核对的结果。「100次以上」「Beta」「自动归组规则」「相关已验证资源两个以上」各自只出现在一处。「50%的网站」这句话没有使用。6月文章的「只有展示」「8月31日全球」也是两篇博客写的。这份报告是否真的出现在我们网站的Search Console中，还没有打开查看。
- 谷歌的训练控制设置，其正式名称·默认值·已用于训练数据的处理·各国时间表在任何文件中都没有。帮助文档到12月2日仍是旧句子，「默认开启」是TechCrunch 7月报道的叙述。回撤理由谷歌没有说明，EFF·CFA的指摘是TechCrunch链接其他媒体写的，律所调查的进展不明。
- 苹果合约的金额·分配方式·期限发布中没有，「按使用程度获得报酬」是Nieman Lab引用The Information的转述（未阅原文），「九位数预算」是8月《华尔街日报》的报道（9to5Mac转述）。驱动Siri AI的模型和摘要方式文章中没有。Nieman Lab的使用测试是仅一家媒体的小规模测试。
- 「简讯」 — OpenAI的文章中没有算力金额·价格·GA日期，AWS re:Invent官方汇总尚未发布。Ergo的参数·基准·Bedrock价格是The Decoder转述的公司数字，亚马逊的发布页面没能打开。AISI信件的数字是信件自己标注为「自行报告·未经审计」的，Anthropic平台的3万·10万·50这些数字是「据报道」。谷歌黑色星期五的数字是没有方法论的公司数字，Adobe网络星期一实测尚未发布。HF的数字是平台自行测量，没有比例的「多数」原样转述。
- 没有任何一份文件是我们复现或测试过的。「如果是我们」的三行本周开始，结果写在下一篇。

## 一同阅读的文章

我们直接打开并确认了性质不同的来源。分为公司发布·官方文件·机构资料，媒体报道·业界博客，我们之前的文章三类记录。

**公司发布·官方文件·机构资料**

- [Deeper insights into your Search generative AI and property group performance in Search Console（Google Search Central，2026年12月）](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) — 英文，仅确认标题·网址（未阅正文）
- [Introducing Search Generative AI performance reports in Search Console（Google Search Central，2026年6月）](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) — 英文，6月报告的原文（未阅正文 — 「只有展示」出自业界博客2处）
- [We're rolling out a new model training control for Search Services History（Google，11月30日）](https://blog.google/products-and-platforms/products/search/search-services-history-controls/) — 英文，保持记录开启的同时拒绝今后活动用于生成式AI训练·搜索·地图·购物·几个月内全球·无默认值
- [Find & manage Search Services History（Google帮助文档，12月2日直接确认）](https://support.google.com/websearch/answer/17024959?hl=en) — 英文，训练数据与账户分离·最长4年·人工审核·关闭后今后不用于训练·教育机构不使用·尚无单独训练开关
- [Apple partners with news organizations to expand access to news content in Siri AI responses（Apple Newsroom，11月30日）](https://www.apple.com/newsroom/2026/11/apple-partnerships-expand-access-to-news-content-in-siri-ai-responses/) — 英文，媒体名单（含朝鲜日报）·来源链接·商业合作·无金额·6种语言·EU不提供·27.2
- [What this year's Black Friday trends say about how people shop（Google，考特尼·罗斯，11月30日）](https://blog.google/products-and-platforms/products/shopping/black-friday-trends-2026/) — 英文，Gemini「好交易」+190%·价格上限+98%·「真品牌」+160%·退货政策+5,000%（公司数字）
- [OpenAI and AWS expand partnership at re:Invent（OpenAI，12月1日）](https://openai.com/index/openai-aws-reinvent-2026/) — 英文，Managed Agents公开预览·Daybreak·额度2,500万/5万美元·3月31日到期·联合FDE·无数字的增长叙述
- [Amazon Ergo Open-Weights License（Hugging Face，12月1日AUP）](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md) — 英文，MaaS 12个月营收超过2,000万美元时另行签约·禁止反向提取训练数据·内部使用例外
- [Letter to Prime Minister Andy Burnham from AI Security Institute（英国AISI，2026年11月29日，PDF）](https://assets.publishing.service.gov.uk/media/6b0d94c4c49f083f621bd8e6/Letter_to_Prime_Minister_Andy_Burnham_from_AI_Security_Institute_29_November_2026.pdf) — 英文，「自行报告·未经审计」限定·智能体研究费≈人力成本2倍·研发26%·评估感知85%·访问权请求·自愿标准草案。提及当事方。
- [State of Open Source on Hugging Face: Fall 2026（Hugging Face，11月30日）](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026) — 英文，公开模型300万·韩国主权模型3,000万下载·智能体创建Spaces 3,000→6,500
- [Introducing Mistral Multimodal Embed（Mistral AI，11月30日）](https://mistral.ai/news/mistral-multimodal-embed/) — 英文，12.4亿参数·Apache 2.0·37项基准公司表格·无价格

**媒体报道·业界博客**

- [Google is finally showing website owners how much traffic AI-powered search actually sends them（The Decoder，Matthias Bastian，12月1日）](https://the-decoder.com/google-is-finally-showing-website-owners-how-much-traffic-ai-powered-search-actually-sends-them/) — 英文，AI Overviews·AI Mode·Discover点击·CTR·查询组5档·单个查询不公开·YouTube/Instagram/TikTok/X·资源组
- [Search Console AI Overview Clicks: What's New（Promptwatch，内森·内恰伊，12月1日）](https://promptwatch.com/blog/search-console-ai-overview-clicks) — 英文，12月1日起点击·CTR·查询组Beta·5区间·100次以上（引用其他媒体）·6月只有展示·8月31日全球·「50%」（未使用）。供应商博客。
- [Search Console AI Clicks and CTR: What Google Added（Refiner Agency，亚历克斯·洛福德，12月1日）](https://refineragency.com/insights/search-console-ai-clicks) — 英文，谷歌示例网站241,682/5,843/2.4%·五格仪表·平台资源7月29日·帮助文档未更新·「包含在整体报告中」（引用6月文章）。代理机构博客。
- [Google backtracks on controversial AI training policy（TechCrunch，Sarah Perez，11月30日）](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/) — 英文，「全有或全无」·7项服务·EFF·CFA·8月26日律所调查·理由未公开
- [If you use Google, you're training its AI. Here's how to opt out（TechCrunch，Sarah Perez，7月6日）](https://techcrunch.com/2026/07/06/if-you-use-google-youre-training-its-ai-heres-how-to-opt-out/) — 英文，6月邮件通知·Lens图片·语音·翻译音频·取消「Save media」·「搜索数据」默认开启
- [Apple will pay publishers to feature news in Siri AI answers（Nieman Lab，Sarah Scire，11月30日）](https://www.niemanlab.org/2026/11/apple-will-pay-publishers-to-feature-news-in-siri-ai-answers/) — 英文，「按使用程度获得报酬」（The Information转述）·媒体名单·亲自测试结果（引用很少）
- [Report: Apple seeks publisher deals to give Siri AI better access to current events（9to5Mac，Marcus Mendes，8月12日）](https://9to5mac.com/2026/08/12/report-apple-seeks-publisher-deals-to-give-siri-ai-better-access-to-current-events/) — 英文，《华尔街日报》转述·浮动报酬·「九位数」·多年合约
- [Amazon pitches open-weight model Ergo against China's top AI, but restricts resellers above $20 million（The Decoder，Matthias Bastian，12月1日）](https://the-decoder.com/amazon-pitches-open-weight-model-ergo-against-chinas-top-ai-but-restricts-resellers-above-20-million/) — 英文，1.1万亿/550亿/100万·DeepSWE 74.2%（公司）·Bedrock 1/3/0.03美元·Hugging Face权重
- [UK AI Security Institute warns AI-driven model development is outpacing safeguards（The Decoder，曼努埃尔·乌特，12月1日）](https://the-decoder.com/uk-ai-security-institute-warns-ai-driven-model-development-is-outpacing-safeguards/) — 英文，付费墙（仅开头）·信件PDF链接

**我们之前的文章**

- [两家公司在同一天说了「上限」 — 价格变动的日期由谁决定（AP News NO.62）](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)
- [「信一次就完」在三个层面被打破了 — 每个AI功能写一句关闭说明（AP News NO.61）](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)
- [智能体站到了「买方」 — 点击·影响·结算三列（AP News NO.60）](https://www.apholdings.kr/ko/news/agents-on-the-buying-side/)
- [每周AI消息 — 商家向智能体开放「搜索框」的开关（AP News NO.59）](https://www.apholdings.kr/ko/news/weekly-2026-11-28/)
- [每周AI消息 — 降价的同时一并写明限制的发布文，Gemini记录与训练的分离（AP News NO.53）](https://www.apholdings.kr/ko/news/weekly-2026-11-21/)
- [十个token中有七个流向开放权重模型（AP News NO.51）](https://www.apholdings.kr/ko/news/open-weights-take-seven-in-ten-tokens/)
- [来自搜索的访客正在减少 — AI引用是点击的10倍（AP News NO.42）](https://www.apholdings.kr/ko/news/when-search-visitors-stop-coming/)
- [AI带来顾客的门变成了三道（AP News NO.38）](https://www.apholdings.kr/ko/news/three-front-doors-where-ai-brings-customers/)
- [当AI代读成分表时 — 让它不说「安全」的方法（AP News NO.03）](https://www.apholdings.kr/ko/news/ai-reads-the-label/)
