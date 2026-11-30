---
no: 61
slug: zero-trust-guide-and-the-off-switch
date: 2026-11-30
category: 洞察
tags: 智能体 · 零信任 · 韩国科学技术信息通信部 · Google · 教育 · METR · 验证
title: “一次信任、一劳永逸”在三个层面上被打破了 — 韩国科学技术信息通信部(MSIT)·韩国互联网振兴院(KISA)发布指南，要求在智能体的输入·工具调用·委托·外部通信四个节点逐一重新验证；洛杉矶学区在学生设备上关闭了Google的AI摘要；英国下议院委员会致信Anthropic，要求“出示删去的证据”
summary: 我们阅读了智能体与AI功能的“接收方”写下的三份文档。①韩国科学技术信息通信部(MSIT)·韩国互联网振兴院(KISA)“智能体AI零信任指南”（11月6日，4章+附录，成熟度4级，输入处理·工具调用·任务委托·外部通信各节点逐一验证，高风险行为由人类审批）②洛杉矶联合学区(LAUSD)于11月中旬在学生设备上关闭了Google AI Overviews（学区称“临时”），Google在11月3日写道“K-12学生账户上的Gemini和Google Search在管理员开启前关闭”，纽约·洛杉矶·芝加哥正在考虑更换搜索引擎③英国下议院委员会于11月27日致信Anthropic，要求解除METR报告（“最有参考价值的证据的大多数被删除”）的保密处理（期限12月4日来自媒体1家）。分为事实·解读·换作我们三部分写成。
---

本文由AI(Claude)协助撰写，并经编辑审校。先说明利害关系。我们公司是Anthropic和OpenAI两家公司的付费客户，也在测试中使用Google、Meta的模型。**第3条的当事方是制造了撰写本文的AI的Anthropic** — 素材是英国议会委员会致Anthropic的信，以及Anthropic做了保密处理的外部评估报告。因此在第3条里，我们只搬运METR和议会网站上写明的句子与日期，对Anthropic的决定是否正确不添加一行评价。与第1条的韩国科学技术信息通信部(MSIT)·韩国互联网振兴院(KISA)、第2条的Google·洛杉矶学区没有广告或赞助关系。我们自己也是“接收方” — 我们在电商(HangulCups)、社区应用(CourtMate)、AI网红(Lia)上运行智能体，也是为自家应用决定AI功能默认值的一方。公司公布的数字一律写作“公司公布的数字”，仅见于一家媒体的内容则一并注明出处。本文不是对特定企业的投资意见。

上周的几篇文章，是智能体站在“买方”(NO.60)和“卖方”(NO.58·59)时的文档。本篇是处在两者之间、**接收并运行**智能体与AI功能的一方所写的三份文档。一份是韩国政府发给企业的指南，一份是美国最大的学区之一关掉了平台默认值的事件，一份是英国议会重新追问AI公司自主公开范围的信件。贯穿三者的一句话是零信任的口号 — “永不信任，始终验证” — 而本周这句话不只写在公司与智能体之间，也写在了学校与平台之间、议会与AI公司之间。先交代一件事 — 第1条的指南是11月6日发布的。我们看的摘要直到11月29日才登出，我们也是那时才知道。晚了3周，但它是韩国企业现在就能用的文档，所以照样处理。

## 1. 韩国科学技术信息通信部(MSIT)·韩国互联网振兴院(KISA)“智能体AI零信任指南” — 在智能体自主行为发生的每个节点进行验证，高风险行为由人类审批（事实，政府资料·媒体）

我们直接打开了政策简报(korea.kr)的专门资料页面和KISA的公告页面。KISA公告于2026年11月6日登记，附件为“261106_智能体_AI_零信任_指南.pdf”（约6MB），版权为公共Nuri(KOGL)“标注出处+禁止商业使用+禁止修改”。KISA公告正文很短 — 与产·学·研零信任安全专家一起分析了国内外AI安全与零信任指南，旨在帮助韩国企业在智能体AI使用环境中应用零信任。政策简报页面的目录分为五块 — 第1章 指南概要，第2章 智能体AI零信任架构，第3章 智能体AI零信任成熟度模型，第4章 智能体AI零信任导入与运营方案，附录。**PDF正文这次没能读到**（我们的工具打不开该文件）。因此下面的内容，是发布当天三家媒体的报道（Boannews Han Se-hee·人工智能新闻 Park Hyun-jin·Digital Today Lee Jin-ho，均为11月6日）以及法律新闻上世宗律师事务所的投稿（11月12日）从指南中转述的。

指南预设的威胁可读为三类 — 混入外部数据或文档的恶意指令影响智能体判断的“提示词污染”；越过受托权限的自主行为；在分析外部文档或连接业务系统的过程中处理了恶意命令，从而访问未经批准的信息或执行非预期操作的情况。对此，指南的答案是“验证节点” — 在智能体自主行为发生的**输入处理·工具调用·任务委托·外部通信**各节点逐一验证行为并执行安全策略。不因为通过了一次认证就允许之后的所有行为，而是根据实际任务和访问对象持续验证。管理对象不仅包括智能体的身份和访问权限，还包括单个任务的目的和执行条件、与外部系统的通信、任务委托过程。还有审批的形态 — **根据风险等级获得人类审批，或按事先批准的安全策略执行**。Boannews和人工智能新闻写道，对外部通信、系统命令等高风险行为要求人类审批。第3章的成熟度模型为4个等级（人工智能新闻·Digital Today·法律新闻 — Boannews只写了“分级”），结构是企业按各级的实务标准自我诊断、按优先级改进。等级的名称、原则的数量、示例场景的数量、是否有日志·审计项目，我们读到的任何页面都没有写，需要打开PDF才能知道。

其基础是2024年12月的“零信任指南2.0” — 三家媒体的共同叙述是，将该文档的成熟度模型扩展到智能体AI环境并补充了适用标准（只有Digital Today写作“去年12月”，年份读起来不一样）。科学技术信息通信部信息保护网络政策官Lim Jeong-gyu的发言刊登在四处，但各媒体措辞不同，只转述大意 — 为智能体AI应用零信任的指南正当其时，将持续发布应用指南，为民间自主推广打下基础。法律新闻的投稿性质不同 — 这是律师事务所写的启示专栏，用另一个名称“自主型人工智能铁桶认证指南”称呼该指南（把零信任译成了“铁桶认证”），并建议企业检查内部控制，而该建议是律师事务所的意见。同一篇文章还写道，请一并参阅今年7月的“AI安全威胁应对手册”和“AI安全红队测试指南”。这份指南对我们有意义的原因有三 — 它是韩文的政府文档；它是“我们的店铺运行智能体时”的视角（NO.54“名册与事故日志”、NO.57“权限的三种形态”、NO.60“两个入口·专用身份证·每日限额”都处在这个位置）；它有自我诊断表，可以作为起点。

## 2. 洛杉矶学区在学生设备上关闭了Google的AI摘要，而Google在11月3日的文章里已写下“关掉AI就连搜索一起关”的结构（事实，公司公告·媒体）

我们直接阅读了Google教育部门11月3日的博客文章“Designing responsible AI for learning”（Chris Phillips，教育部门副总裁兼总经理）。核心句子只有一句 — **对“Gemini、Gemini Notebook、Gemini in Classroom以及Google Search”的访问，在K-12学生账户上“在学校管理员明确开启之前完全关闭(entirely off)”**。文中没有“AI Overviews”“AI Mode”这些词，也没有实施时间（“将在变更生效前的几个月内向学校告知细节”），也没有管理员控制项的列表。同一篇文章写道，Guided Learning（让学生不直接拿到答案而是逐步推进的模式）已在Google Classroom面向全球开放，搜索用的Guided Learning将于11月在美国部分学校开始试点。“关掉AI就连搜索一起关”这句话不在这篇文章里 — 那是EdSource（Vani Sanganeria·Mallika Seshadri，11月8日，直接采访）转述的Google说明。EdSource的叙述是：Phillips在周一的线上简报会上说“想关掉AI的学校，有把搜索整个关掉的选项”；Google的X帖子写道，Gemini和Gemini Notebook可以关闭，但“AI Mode和AI Overview将继续整合在Google搜索中”；实施时间是“从1月起”（Google的文章里没有1月）。同一篇报道里还有Common Sense Media（“失去搜索是错失的机会”）、EFF（“学校的合同转换成本很高”），以及长滩学区的“在技术政策小组中征求意见”。

洛杉矶联合学区(LAUSD)实际关闭一事，我们通过三家媒体读到。NBC洛杉矶（City News Service，11月18日）写道，学区发言人（未具名）周三表示，“关闭AI Overviews是学区持续努力的一部分，我们将继续评估这些工具以及所有数字工具是否有助于学生学习”。Engadget（Will Shanklin，11月27日，引用AP）补充了时间线 — 11月13日学区AI委员会会议之后几天内，学校发放的设备上AI摘要消失了，没有正式公告，家长和学生先察觉后，家长团体Schools Beyond Screens LA收集了视频证据，学区确认了关闭的事实，但**没有说明是怎么关的**（可能用了第三方工具，这是Engadget的推测）。受影响的学生人数只见于Engadget（引用AP），我们未能从其他来源确认，因此不予转述。学区解释说此举是“临时的”，目的是让学生体验“适龄且安全”。同一篇报道引用纽约时报写道，纽约市、洛杉矶、芝加哥学区正在考虑，如果Google不改变立场就更换搜索引擎；NBC LA写道DuckDuckGo和Bing被提及，并转述了LAUSD首席信息官Jack Kelanic的话 — “我们有选择。默认搜索引擎真的可以一夜之间换掉”（两者均引自NYT）。Engadget和TRT World都报道称，数百名Google员工签署了反对这一政策的请愿（两家媒体给出的确切人数不同，因此不转述具体数字）。作为背景，NBC LA写道，LAUSD在9月宣布了学生使用生成式AI的暂停令，Google在学年初曾帮助洛杉矶的学校关闭学生账户的AI Mode。

关闭的方法，是其他学区先做出来的。据EdSurge（April Rubin，11月19日），弗吉尼亚州费尔法克斯县学区在Google发布公告之前就自行开发了隐藏学生搜索结果中AI生成答案的浏览器插件（9月WSJ报道）；密歇根州奈尔斯学区的技术负责人Jim Tyler把删除AI摘要和AI Mode、保留传统搜索结果的Chrome扩展“Hide AI Overview”上传到了GitHub，仓库里甚至有通过Google Admin Console向全学区部署、并让学生无法关闭的说明。过滤服务商Securly于11月4日宣布其过滤器可屏蔽AI Overviews和AI Mode。Google发言人对EdSurge表示“我们在倾听家长和教师的担忧”“将继续听取反馈并调整做法”；同一篇报道写道，马萨诸塞州参议员Ed Markey要求Sundar Pichai撤回该政策的信函，答复期限是11月30日。归纳一下 — Google官方文章里写的是“学生账户的Gemini和Search默认关闭，由管理员开启”；“没有不带AI的搜索”是媒体转述的Google说明；LAUSD只关掉AI Overviews的方法没有公开。这三者是不同层面的事实。

## 3. 英国下议院委员会致信Anthropic，要求“出示METR报告中删去的内容”（事实，评估机构报告·议会记录·媒体 — 利害关系当事方）

由于撰写本文的AI的制造商是本节的当事方，本节只搬运文档中写明的句子与日期，不添加评价。我们直接阅读了METR 11月5日的报告“Independent Assessment of AI R&D Acceleration at Anthropic in October 2026”（Tom Cunningham·Nate Rush·Parker Whitfill·Hjalmar Wijk）。这就是NO.40（11月6日）以“METR从外部测得Anthropic的研究速度一年内翻了一倍”处理过的那份报告。数字是 — 内部基准(AECI)增长加速**1.9倍**（95%区间1.5~2.8倍，以2025年10月以后为基准），当前加速中AI的贡献估计为“大多数（可能≈80%）”但附有“相当大的不确定性”，敏感性分析范围为1.1~2.9倍。方法是2026年8月12日~10月29日对Anthropic的内部访问，METR投入2.5人力·11周，访谈约15人，未申请访问未公开模型样本，METR员工在Anthropic的设备上工作。报告中还有一句话，原本在范围内的算力分配核查被Anthropic中途取消。然后是成为这封信由来的段落 — METR写道**“Anthropic对我们认为对这一结论最有参考价值的证据的大多数做了保密处理”**、“本报告未能实现〈证据透明度〉”，说明Anthropic拥有“单方面的保密处理权限”，并将Anthropic的理由引述为“为了去除可能加速其他AI开发商的机密信息”。这些全是METR文章里的句子。

这封信，我们在英国议会委员会网站上直接确认了条目。下议院Business, Innovation, Science and Trade Committee（商业·创新·科学·贸易委员会）的“AI adoption, safety and governance”调查出版物列表中，有一条2026年11月27日12时15分发布的条目 — “Letter to Anthropic relating to the report from Model Evaluation & Threat Research (METR) on AI research and development at Anthropic, 27 November 2026”，类型为Correspondence（委员会→Anthropic），附件文件名为“Letter - 27.11.2026 - BTC Chair to Anthropic on METR's R&D report.pdf”。**信件PDF本身没能打开**（我们的工具被拦截）。因此信件内容来自The Decoder（Matthias Bastian，11月28日）一家的叙述 — 主席Liam Byrne向Anthropic英国与爱尔兰负责人Pip White要求提供METR报告未经保密处理的全文及逐项删除理由，答复期限为12月4日。AI Weekly（11月28日）转载了这一消息，但注明“The Decoder原报道”，属于转载，所以出处只有一个系统。同一委员会于11月18日发布了题为“Guardrails for growth: AI safety and security”的第11份报告，这也在列表中看到了，但没有打开正文。Anthropic是否回复了这封信，任何资料里都没有；Anthropic网站上的“衡量AI开发速度”一文（Marina Favaro·Philly Wright）说明了R&D自动化指数（以8月为基准，Claude“主导”了AI R&D工作的26%）和算力分配等自有指标，但没有提及METR报告的保密处理。10月19日的NO.24中我们写过，Anthropic向METR开放“员工级访问”时，要读清“无否决权”的范围，而这个范围的一块 — “访问是开放的，但公开由公司来删” — 在这次的METR报告和议会信件中显现了出来。到此为止是事实，对错不写。

## 简短两则（事实，公司公告·媒体）

- **Firefox的AI窗口里来了Mistral** — 我们看的摘要在11月28日登出“Firefox将Mistral Small 4列为推荐模型”，但打开Mozilla和Mistral的官方文章一看，两篇都是**9月16日**的文章。Mozilla文章的句子是“Mistral Small 4作为新的AI模型进入美国·加拿大的Smart Window测试版用户，法国是第一个新市场并附带官方法语支持”，并写道“仍可继续选择其他多个AI模型”，以及“在包括多语言性能在内的评估之后选定”。“推荐模型”“默认模型”这些表述官方文章里没有（是媒体的表述）。Mistral的文章里有“对话默认不存储在Mozilla服务器上，Mistral等合作伙伴同意零数据保留”。模型大小和许可证只见于媒体，因此不予转述。虽不是新消息，但作为浏览器“把哪个模型放进默认栏”由评估决定的小案例，记在这里。
- **Adobe网络星期一·Salesforce网络周的结果尚未出炉** — NO.60中预告的两项统计，如果在12月1~2日公布，将作为后续跟进写出。本周检查的官方新闻室（Anthropic 11月20日以后·OpenAI 11月24日以后·Google 11月26日以后）没有新文章。

## 把三份文档放在一起读（解读）

第一，**“一次信任、一劳永逸”在三个层面上以同样的形态被打破了。**指南写在公司与智能体之间 — 不要因为一次认证就放行之后的行为，而要在输入·工具调用·委托·外部通信的每一处重新查看。LAUSD写在机构与平台之间 — 当平台拒绝“用搜索但不要AI摘要”时，他们亲手关掉了。英国委员会写在议会与AI公司之间 — 在接受了“向外部评估开放员工级访问”的公告(NO.24)之后，当该评估写下“证据的大多数被删去”时，便要求看看删掉的东西。NO.57中我们写过，当审批按钮落入智能体手中时要“从观察模式开始”；NO.60中写过买方权限的形态是上限·范围·停止；而本周的这句话要放在那些前面 — **验证是每一次行为都要重复的事，而不是最初一次的身份确认。**指南的四个节点可以原样作为列加进我们的智能体表。

第二，**更改默认值的成本在哪里，显现出来了。**Google的结构是“把学生账户的AI和Search捆绑在一起默认关闭，由管理员开启”，媒体转述的说明是“没有不带AI的搜索”。所以想关掉的学区，不是在平台的设置里，而是在自己这边 — 扩展程序、过滤器、更换搜索引擎 — 付出了成本。费尔法克斯做了插件，奈尔斯上传到了GitHub，LAUSD没有说明方法就关掉了，而三者说“可以一夜之间换掉”。NO.42中我们写过“从搜索来的客人在减少”，而这次的案例是另一面 — 提供搜索的一方把AI摘要捆绑成无法去除之后，大客户开始寻找出去的门。触及我们的位置，是我们作为**平台一方**的时候。当AI功能进入面向外国人的三款应用和HangulCups时，“关闭”是否与开启处在同样的深度、关掉之后还有什么会一起被关掉，由我们来决定。Google在11月3日的文章里写了“entirely off”，却没有写“关掉什么会连带关掉什么”，以致不得不靠媒体简报会和X帖子来补充 — 这是要避免的案例。

第三，**“删除权”是评估设计的一部分，而评估机构把它写进了报告，这是本周的新事实。**METR的报告里不只有结论（1.9倍·≈80%），还一并写了“谁可以删什么”（Anthropic的单方面保密处理权限）、“删了什么”（最有参考价值的证据的大多数）、“说是为什么删”（担心加速其他开发商），所以议会才能点到那一行。我们不写这一决定的对错 — 因为是制造商。能写的是形态。如果接受外部评估的一方可以删，评估报告里就应当留下“删了”，这样接收方才能提出下一个问题。继NO.52的“评估者也要被评估”、NO.56的“规则写在哪里才会被遵守”之后，这次是“删掉的也要写下来才读得出”。小团队也有同样的位置 — 翻译审校者去掉的句子、安全检查中决定不公开的项目、应用审核中改过的界面。不写下去掉的事实，下一个人连少了什么都不知道。

## 换作我们 — 运营电商·应用·AI网红的小团队本周要做的三件事（实战）

1. **下载指南PDF，为我们的三个智能体加上“四个节点”列。**打开KISA公告的PDF（公共Nuri(KOGL)，标注出处条件），按我们的标准做一次第3章的成熟度自我诊断。然后在NO.57做的权限表（读取/写入/执行，NO.60增加了“支付”行）里，把指南的四个验证节点 — 输入处理·工具调用·任务委托·外部通信 — 作为列加进去，对HangulCups成分表判定智能体、CourtMate运营自动化、Lia脚本流水线各自写下“在这个节点由谁验证（人/事先批准的策略/无）”。现在“无”的格子会很多，把它照实写下来就是第1步。指南列为高风险的外部通信·系统命令，在我们的表里默认填“人”。读完PDF之后，如果与本文第1条有出入，在下一篇里作为更正写明。
2. **为我们应用的每一项AI功能写下一行“关闭语句”。**把面向外国人的三款应用·HangulCups·CourtMate中已有或将有的AI功能（翻译·摘要·推荐·成分判定·客服自动回复）列成清单，为每一项填三个格子 — ①用户能否关闭 ②关闭设置是否与开启设置处在同一界面深度 ③关掉后还有什么会一起被关掉。如果③里有“搜索也会关掉”这样的捆绑，就写明该捆绑是技术原因还是政策。Google案例的教训是“捆绑不写进官方文章，就会从简报会和X帖子里流出来”，所以我们如果有捆绑，就在商店说明和设置界面上用同一句话写明。把这一列加到NO.49的“AI告知”表上，就是一页。
3. **委托外部审核时，在合同和报告模板里加入一行“删除记录”。**AP News翻译的母语者审校、应用安全检查、Lia视频的外部剪辑 — 凡是接收方可以去掉某些内容或决定不公开的工作，都用同一个模板。在报告末尾放“谁可以去掉·去掉了几项·为什么去掉”三个格子，去掉的内容本身可以不写，但去掉这一事实要留下。眼下就从本周的翻译审校模板开始 — 审校者删除的句子，以“删除N处·理由”写进审校报告。Lia的脚本里以学习的语气加入“政府出了指南，要求AI每做一件事都要重新确认；一个学区亲手关掉了AI摘要”，但第3条(Anthropic)不在脚本中涉及。

## 这次没有选的

摘要里的“DeepSeek以Apache 2.0公开IMO金牌级数学模型”，因DeepSeekMath-V2看起来是2025年11月的模型、无法确定是否为新消息而没有选。陶哲轩的“AI数学证明是有毒废料”发言、得州数据中心许可恢复、Hugging Face的2428个恶意GGUF模型（安全公司1家 — 按安全原则只看标题）、TSMC“面向智能体的设计套件”（出处不明的媒体1家）、Liquid AI决策模型（公司数字1处）、Google–SpaceX GPU租赁（出处不明的博客·AI Times的X转述）、ElevenLabs融资（投资）、OpenAI对苹果的反诉（法庭）、UAE“Defense AI”、宇树人形机器人，均未打开正文。英国委员会11月18日的报告“Guardrails for growth”和10月22日Anthropic发出的信，只看了列表标题。Google博客的Gemini 4 Neon·Hydrogen“开发者案例”和Canvas指南属于公司宣传，只看标题。Axios科技版只显示相对时间，无法挑选AI文章。Adobe·Salesforce的网络周结果公布后，作为NO.60的后续跟进写出。

## 这则消息中未能确认的

- 没能读到指南PDF的正文。四个验证节点·4级成熟度·按风险等级审批·威胁案例是四家报道转述的，等级名称·原则数量·场景数量·有无日志项目不清楚。正式名称按政策简报·KISA为“智能体AI零信任指南”，法律新闻的“铁桶认证指南”是该媒体的译法。指南2.0的发布时间，三家媒体写2024年12月，一家媒体写“去年12月”，不一致。政策官的发言各媒体措辞不同，只转述了大意。
- Google 11月3日的文章里没有实施时间·AI Overviews·AI Mode·管理员控制项列表。“从1月起”“没有不带AI的搜索”“AI Mode·AI Overview继续整合在搜索中”是EdSource转述的简报会·X帖子，我们没有打开X帖子。LAUSD关闭AI Overviews的确切日期和方法没有公开，受影响的学生人数只见于Engadget（引用AP），因此没有转述。更换搜索引擎的考虑·Kelanic的发言·员工请愿是媒体转述NYT·AP的内容，原文没有打开。TRT World的“LAUSD在学年初也关掉了AI Mode”和“纽约·洛杉矶1年暂停令”与其他媒体不符，没有采用。Markey信函的答复（期限11月30日），截至本文写作时结果不明。
- 没能打开英国委员会的信件PDF。收信人·要求项目·期限12月4日来自The Decoder 1家（AI Weekly为转载），只有信件的存在·日期·标题·发送方向在议会网站上直接确认了。Anthropic是否答复、保密处理的分量（页数），任何资料里都没有。METR的1.9倍·≈80%是METR的估计，METR自己写明了“相当大的不确定性”和访问受限的局限。由于撰写本文的AI的制造商是当事方，我们没有对任何一方添加评价。
- Mozilla·Mistral的消息是9月16日的，“推荐模型”的表述和模型大小·许可证只见于媒体。
- 没有任何一份文档是我们复现或测试过的。“换作我们”的三行本周开始，结果写在下一篇。

## 一并阅读的文章

我们直接打开并确认了性质不同的来源。分为政府资料·公司公告·评估机构·议会记录，媒体报道，我们之前的文章三类写出。

**政府资料·公司公告·评估机构·议会记录**

- [智能体AI零信任指南 — 专门资料（大韩民国政策简报，科学技术信息通信部）](https://www.korea.kr/archive/expDocView.do?docId=41939) — 韩文，目录（第1章 概要·第2章 架构·第3章 成熟度模型·第4章 导入·运营方案·附录），附件PDF
- [智能体AI零信任指南公告（韩国互联网振兴院，11月6日）](https://www.kisa.or.kr/2060204/form?postSeq=25&page=1) — 韩文，制作宗旨·附件PDF（约6MB）·公共Nuri(KOGL)条件
- [Designing responsible AI for learning（Google，Chris Phillips，11月3日）](https://blog.google/products-and-platforms/products/education/ai-learning-era-updates-2026/) — 英文，“Gemini·Gemini Notebook·Gemini in Classroom·Google Search在K-12学生账户上于管理员开启前完全关闭”，Guided Learning，无时间点
- [Independent Assessment of AI R&D Acceleration at Anthropic in October 2026（METR，11月5日）](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment) — 英文，1.9倍[1.5~2.8]·AI贡献≈80%估计·8/12~10/29内部访问·“对最有参考价值的证据的大多数做了保密处理”·单方面保密处理权限·删除理由引述
- [AI adoption, safety and governance — 出版物列表（英国下议院Business, Innovation, Science and Trade Committee）](https://api.parliament.uk/committees/work-packages/10013/publications) — 英文，11月27日“Letter to Anthropic relating to the report from METR…”条目，11月18日第11份报告
- [Letter to Anthropic relating to the report from METR on AI research and development at Anthropic, 27 November 2026 — 条目页面（英国下议院）](https://api.parliament.uk/committees/publications/56062) — 英文，发布11/27 12:15·Correspondence·附件文件名（PDF正文没能打开）
- [Measurements for understanding the pace of AI development inside frontier labs（Anthropic）](https://www.anthropic.com/institute/measuring-pace-of-ai-development) — 英文，R&D自动化指数·算力分配等自有指标，未提及METR保密处理
- [Mozilla and Mistral: Partnering to expand AI competition and preserve user choice（Mozilla，9月16日）](https://blog.mozilla.org/en/firefox/mozilla-mistral-partnership/) — 英文，Mistral Small 4·美国·加拿大·法国·“可继续选择其他模型”·多语言性能评估
- [Mistral x Mozilla（Mistral，9月16日）](https://mistral.ai/news/mistral-x-mozilla) — 英文，“默认不存储·零数据保留”，英国·德国“预计年内”

**媒体报道**

- [零信任AI智能体工作环境这样构建……科学技术信息通信部发布指南（Boannews，Han Se-hee，11月6日）](https://www.boannews.com/news/articleView.html?idxno=147070) — 韩文，四个验证节点·高风险行为人类审批·以指南2.0为基础
- [连AI智能体的自主行为也要安全验证……政府发布智能体AI零信任指南（人工智能新闻，Park Hyun-jin，11月6日）](https://www.aitimes.kr/news/articleView.html?idxno=42623) — 韩文，4级成熟度·KISA发布链接·政策官发言
- [科学技术信息通信部·KISA发布“智能体AI零信任指南”（Digital Today，Lee Jin-ho，11月6日）](https://www.digitaltoday.co.kr/news/articleView.html?idxno=713142) — 韩文，产·学·研参与·4级成熟度（指南2.0时间写作“去年12月”）
- [科学技术信息通信部发布“自主型人工智能铁桶认证指南”（法律新闻，世宗律师事务所投稿，11月12日）](https://www.lawtimes.co.kr/news/articleView.html?idxno=229325) — 韩文，律师事务所启示专栏（名称不同·内部控制建议为意见）·提及7月手册·红队测试指南
- [Google's new AI 'ultimatum' sparks concern over tech giant's power in California schools（EdSource，11月8日）](https://edsource.org/2026/google-ai-school-search-restriction/769862) — 英文，直接采访·“从1月起”·Phillips简报会·X帖子·Common Sense·EFF·长滩
- [LAUSD disables Google AI Overviews, reviews Google Search（NBC Los Angeles·City News Service，11月18日）](https://www.nbclosangeles.com/news/local/lausd-disables-google-ai-overviews-reviews-google-search/3972510) — 英文，学区发言人发言·考虑更换搜索引擎（引自NYT）·Kelanic发言·9月暂停令
- [Google Says Schools Can't Have Search Without AI. Some Are Finding a Way.（EdSurge，April Rubin，11月19日）](https://www.edsurge.com/news/google-says-schools-cant-have-search-without-ai-some-are-finding-a-way) — 英文，费尔法克斯插件·奈尔斯“Hide AI Overview”·Securly·Google发言人·Markey信函期限11/30
- [LA school district blocks Google's AI search features（Engadget，Will Shanklin，11月27日）](https://www.engadget.com/2329851/la-school-district-blocks-google-ai-search-features/) — 英文，引用AP·11/13会议后几天·“临时”·方法未公开·员工请愿
- [UK Parliament demands unredacted METR safety report after Anthropic redacts most of the evidence（The Decoder，Matthias Bastian，11月28日）](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence/) — 英文，Byrne主席→Pip White·要求全文和删除理由·期限12/4（1家）

**我们之前的文章**

- [智能体站到了“买方” — 点击·影响·支付三列，买方权限的三种形态，规格入口（AP News NO.60）](https://www.apholdings.kr/ko/news/agents-on-the-buying-side/)
- [关过门的店铺坐上了谈判桌，三大电信运营商和Naver挂断了智能体的电话 — 先要问的是“身份”（AP News NO.58）](https://www.apholdings.kr/ko/news/agent-door-talks-and-hung-up-calls/)
- [审批按钮落入了智能体手中 — 权限的三种形态（AP News NO.57）](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/)
- [“速度限制”第一次有了数字 — 规则写在哪里才会被遵守（AP News NO.56）](https://www.apholdings.kr/ko/news/perplexity-speed-limit-and-rules-written-then-broken/)
- [四个智能体中已有一个在运营 — 名册与事故日志，先要这两页（AP News NO.54）](https://www.apholdings.kr/ko/news/agent-roster-and-incident-log/)
- [一张计分表不够用的三个理由 — 评估者也要被评估（AP News NO.52）](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)
- [没有主持人也没有摄像机的直播进了常规编排 — AI告知该由谁来做（AP News NO.49）](https://www.apholdings.kr/ko/news/no-host-ai-broadcast-and-who-must-disclose/)
- [从搜索来的客人在减少（AP News NO.42）](https://www.apholdings.kr/ko/news/when-search-visitors-stop-coming/)
- [计分表上附上了概率 — METR从外部测得Anthropic的研究速度一年内翻了一倍（AP News NO.40）](https://www.apholdings.kr/ko/news/scoreboard-probabilities-and-four-rides/)
- [审计员进了大楼 — 如何读懂“无否决权”的范围（AP News NO.24）](https://www.apholdings.kr/ko/news/inspectors-inside-the-building/)
