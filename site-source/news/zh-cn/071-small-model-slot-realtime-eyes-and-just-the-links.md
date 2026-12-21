---
no: 71
slug: small-model-slot-realtime-eyes-and-just-the-links
date: 2026-12-21
category: 洞察
tags: 谷歌Gemini Helium · Mistral 5 · 开放权重 · 每任务成本 · 幻觉率 · 推理级别 · 全双工 · GPT-Live-1.2 · Muse Realtime Voice · 实时语音模型 · EFF Just the Links · 关闭句 · 人的监督 · 评测平台
title: 「小模型」栏与「实时」栏在同一周再次被填满 — 谷歌Helium与Hydrogen同价而输出token少40%，Mistral 5采用「赚得多就另签合同」的许可证，四家公司的「听、说、看」模型在四天内发布，EFF则以「把给学校的开关给所有人」推出了扩展程序
summary: 12月18日，谷歌在一个月后再次填满了Gemini家族的「快而便宜的栏」 — Helium与Hydrogen同为1.50/7.50美元，公司的说法是「同样的分数，输出token少40%」，而在独立评测（Artificial Analysis v5.1）中为xhigh 55分·每任务3.80美元（同一张表中有Anthropic的模型作为比较对象，我们只照搬数字）。一天前，Mistral以「修改版MIT」许可证发布了Nano（95B/激活7B）·Flash（422B/激活24B）预览版 — 测试人人可做，托管服务商和年营收10亿美元以上者需另签合同。同一个四天里，OpenAI（GPT-Live-1.2，全双工视频）·Meta（Muse Realtime Voice API）·Thinking Machines（Inkling Interaction）·谷歌（Live Duplex 1，NO.70）的「听、说、看」模型相继发布。而EFF要求谷歌「把给学校的『无AI搜索』开关给所有人」，并推出了用于关闭的扩展程序「Just the Links」。我们把这三组归结为「价格不变、token减少、开关仍在别人手里」，并简短记录OpenAI的「人的监督」测量·METR的开源评测平台·谷歌的验证基金·Anthropic的「AI研究安全措施」（撰写本文的AI的制造商 — 仅记事实）。
---
> 本文由AI（Claude）协助撰写，并经编辑审核。先说明利益关系。我们公司是Anthropic和OpenAI两家公司的付费客户，是每天使用谷歌Workspace的客户，谷歌·Mistral的模型用于测试。**第1节的独立评测表中，撰写本文的AI的制造商Anthropic的模型（Claude Opus 5.5·Sonnet 5.5·Haiku 5.5）作为比较对象出现 — 对Anthropic模型读来不利的数字（每任务成本）和有利的数字都原样照搬，「哪个模型更好」的句子一句也不写。**「简讯」的第四条（Anthropic「AI研究安全措施」）是制造商的公告，只照搬事实，不加评价·解读，针对该公告的批评报道只留标题。第2节的实时语音模型，因我们运营英语会议工具（TalkReady）和AI人设「Lia」，是当事方，只在「如果是我们」中写应用。与任何公司都没有广告·赞助关系。公司公布的数字记为「公司公布」，仅来自单一媒体的内容附注了出处。安全相关条目不写手法。本文不是对特定企业的投资意见。

在[NO.46](https://www.apholdings.kr/ko/news/hydrogen-daily-driver-price-per-task/)中，我们写道「每天用的模型」栏出现了，并建立了按每任务成本来读的方法。在[NO.52](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)中写道「计分表的一行是模型名 + 推理级别」。本周，那一栏在一个月后再次被填满 — 同样的价格、同样的分数、token少40%（公司的说法）。Mistral在同一栏的「可下载」一侧发布了两个模型，许可证的措辞变了。而[NO.70](https://www.apholdings.kr/ko/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/)中写到的「关闭开关」，本周转到了「给所有人」。我们把三组分为事实·解读·如果是我们。

## 1. 「小模型」栏 — 谷歌Helium同价下token少40%，Mistral 5采用「赚得多就另签」许可证（事实，公司公告·独立评测·媒体）

我们直接阅读了谷歌12月18日的文章**「Introducing Gemini Helium」**（Koray Kavukcuoglu，谷歌DeepMind SVP）。公司写的定位是「面向速度·效率·大批量任务的最新模型」，比较对象几乎全是**一个月前的Hydrogen**（[NO.46](https://www.apholdings.kr/ko/news/hydrogen-daily-driver-price-per-task/)）。价格为**每百万token输入1.50美元·输出7.50美元 — 与Hydrogen相同**，上下文100万token，推理级别是**minimal回归，共五级**（minimal·low·medium·high默认·xhigh）。核心句子是「在默认级别下，以少40%以上的输出token，达到与Hydrogen最高智能分数相同的分数」，以及「在内部实时编码测试中，medium级别估算成本低20~30%，xhigh下编码回合最快快2倍」。公司列出的表 — Artificial Analysis智能指数v5.1 55（xhigh）vs Hydrogen 50，HLE-Diamond 64.7% vs 58.8%，Agents' Last Exam 74.3% vs 67.3%，GraphWalks（256K~1M token）86.8% vs 58.5%，Zapier AutomationBench v1.5 52.0%，Arena Agent Arena指数1,284 vs 1,265（中位时间少43%·每任务成本少17%，1.25 vs 2.42美元），SWE-sweep 9.1% vs 5.3%（mini-SWE）·18.9% vs 13.5%（Antigravity CLI）。行为方面的公司数字是「未经请求的行为减至一半以下、编造的主张近乎减半、重复读取同一文件减少54%、开发者的取消·回退减少40%」，安全方面是Gray Swan间接提示注入2.0中攻击成功率1.3%（Hydrogen 3.7%）·「多步骤代理执行1,000次中错误行为不到1次」。可用之处为Gemini API·AI Studio·Antigravity（开发者），Gemini for business·部分Workspace功能（企业），**Gemini应用面向所有用户（免费用户通过自动模型选择）·搜索AI Mode面向Pro·Ultra**，以及如9to5Google（Abner Li，12月18日）所写，是**新Gemini代理的默认模型**。官方文章没有写「取代Hydrogen」，9to5Google和VentureBeat写了「取代」，Hydrogen没有终止日期。名字里去掉了「4」这一点，两家媒体也都指出了。

VentureBeat（Carl Franzen，12月18日）补充的 — 输出速度251 token/秒（Hydrogen xhigh 188，快约34%），Flex·Batch 0.75/3.75美元，Priority 2.70/13.50美元，隐式缓存0.075美元（4,096 token以上），思考token按输出计费，默认输出上限65,536 token，输入为文本·图像·音频·视频·PDF，输出为文本。以及**四项迁移断点**（转述CellCog审计） — 视频处理默认自动，PDF默认「页面图像，无提取文本」，不支持显式上下文缓存，temperature·top_p被忽略·top_k返回400错误（Interactions API）。模型ID是`gemini-helium`。

**独立评测方面，我们直接打开了Artificial Analysis的Helium文章（12月18日）。**智能指数v5.1 — Helium xhigh 55，high（默认）50，Hydrogen xhigh 50，**Claude Opus 5.5（Max）55，GPT-6.2 Sol（Max）54**。每任务成本 — Helium xhigh 3.80美元（**约为Opus 5.5 Max 11.99美元的32%**），Helium high 2.28美元（比Hydrogen xhigh 3.61美元低37%）。每任务输出token，Helium xhigh约166K·Hydrogen xhigh约169K，几乎相同 — 也就是说，「少40%」是谷歌所说「在默认级别下达到Hydrogen最高分数时」的句子，同为xhigh时token数相近（解读见下）。Terminal-Bench 4.1 Helium xhigh 62%·Hydrogen 55%·Opus 5.5 Max 59%，AA-Briefcase Elo 1,753（GPT-6.3 Astra Max 1,751）。**幻觉率（AA-Omniscience）是这篇文章中最显眼的一列 — Helium xhigh 18%，low 30%，minimal 59%；Hydrogen 8%；Opus 5.5 Max 50%；GPT-6.2 Sol Max 55%。**同一个模型把推理级别调低，幻觉率就变成三倍；比Hydrogen智能分数高5分，但幻觉率高10个百分点。VentureBeat转载的AA表中还有**Claude Sonnet 5.5（Max）52分·每任务8.91~10.02美元·29~31分钟，GPT-6.1 Terra 47分·1.08美元，DeepSeek V4.1 Flash 1214（MIT）38分·0.97美元，Mistral 5 Flash 37分·0.98美元**，报道的句子是「在谷歌公布的10项评测中有9项Helium高于Sonnet 5.5，Sonnet 5.5每任务成本更低并在Terminal-Bench领先」、「Sol每任务输出约45.4K token vs Helium xhigh约166K」。**表中Anthropic模型的数字我们不做评价，原样保留。**指数v5.1是12月18日的方法论更新版 — 9项评测·4个类别各25%，新增FrontierPhysics，Omniscience题目6,000→3,000，Briefcase v1.1（Elo拟合方式变更），GDP.pdf v1.1（代理任务·判定5个会话）。AA首页的一句摘要是「平均下降约3分，前3名顺序不变」，但方法论页面正文（我们读的前半部分）没有这个数字，所以只按首页摘要记录。

同一栏的「可下载」一侧 — 我们直接阅读了Mistral 12月17日的文章**「Mistral 5. Nano and Flash.」**。Nano 95B（激活7B）·Flash 422B（激活24B），两者都是**预览版**，权重在Hugging Face，API价格Nano 0.105/0.30美元·Flash 0.21/0.60美元（缓存输入0.0125/0.025），与英伟达Nemotron预训练团队一起「从零开始」预训练，由Mistral做后训练，Nano可在**一张英伟达Hopper GPU**上运行。许可证名称是**「Mistral Ecosystem Open-Weight 5」 — 公司称之为「修改版MIT」，「只要不赚很多钱就免费」，例外是「模型托管服务商和大公司」，测试·基准评测人人可做**。VentureBeat（Carl Franzen，12月17日）把条件写成了数字 — **以第三方API托管模型的MaaS服务商、年营收10亿美元以上的组织需另签商业合同**，不是OSI定义的开源。同一报道中的模型卡数字 — Nano 95.2B/激活6.7B（官方文章是「7B」，Stock的访谈是「5B」 — 三个数字各不相同），Flash 422.1B/24.1B，MoE 512个专家（top-10 + 共享1个），1M上下文，文本·图像输入，Nano训练21T token·Flash 30T token，Flash后训练GPU 2,000张（Large 4为4,000张），Flash需H100 8张·H200 4张·B200/B300 2张。独立评测（直接读AA 12月17日文章） — 智能指数Flash 40·Nano 36，Kimi K3.1 Pro 47（开放权重最高），DeepSeek V4.1 Flash 1214 41，Large 4 26，**Haiku 5.5「与Nano相近」**；每任务成本Flash 0.83·Nano 0.48·DeepSeek 0.86·**Haiku 5.5 1.87**·Ergo 1.67美元；网络安全指数Flash 65（开放模型最高）·Nano 64·Kimi 64。AA首页的标题是「Mistral 5 Flash是中国以外开发的开放权重模型中最好的」。TechCrunch（12月17日，无记者署名）转述了Mistral科学部门VP Pierre Stock的话 — 「相对于模型规模前所未有的智能」、「欧洲公司没有理由继续使用中国的开放模型」、「内部测试中对恶意请求的拒绝率远高于开源竞争模型」（内部主张），同一周2.29亿欧元债务融资（法国数据中心）。公司文章的基准表（Flash对Kimi K3.1的Surge AI胜率68%、「小28倍」的Nano在网络安全指数上与Kimi持平等）是**公司公布的**。

## 2. 「实时」栏 — 四天内四家公司的「听、说、看」模型（事实，公司公告·媒体 — 我们是TalkReady·Lia当事方，只写应用）

在[NO.70](https://www.apholdings.kr/ko/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/)中我们写了谷歌Gemini Live 1·Live Duplex 1（12月16日，「同时看·听·说」），之后三天又出了三个。

我们直接阅读了OpenAI 12月18日的文章**「Introducing GPT-Live-1.2 with full-duplex video」**。公司的表述是「最聪明、最自然的语音模型」，新的地方是**原生全双工视频 — 「听、说、看一次完成」**。说话时也持续处理语音和视频帧，自己决定何时说话以及是否把困难的推理交给前沿模型。它是ChatGPT **Plus·Pro·Business·Enterprise的默认语音模型**，实时视频·屏幕共享在iOS·Android，**Free·Go默认为「GPT-Live-1.2 Quip」**（能否用视频文中未写），也用于Codex的语音·Dots的通话。API中有决定响应快慢的`speech_eagerness`参数。声音为ChatGPT 41种·11种语言（新增15种 — 英国·印度·澳大利亚·爱尔兰英语、埃及阿拉伯语、中文、西班牙西班牙语、土耳其语），**API 40种（新增10种含韩语）**。公司的基准句子是「视频5项中4项与所评估的所有模型持平或更高，语音5项中4项高于所有模型」，正文中的数字只有ProactiveVideoQA WEB+EGO 50.6%一个（「Gemini 4 Live报告过结果的那一项」）。局限由公司写明 — 会错过快速动作、读错小字、「可能说自己做了被跳过的步骤」，摄像头只在用户打开时启用。价格·地区·水印文中没有。TechCrunch（Ivan Mehta，12月18日）补充了Be My Eyes正在测试，并写了与Gemini Live的竞争，但没有比较数字。

我们直接阅读了Meta 12月17日的文章**「Introducing Muse Realtime Voice」**（research.meta.ai）。已经在驱动Muse助手声音的语音到语音模型，**通过Meta Model API向开发者**开放，对话中由Muse文本模型或开发者自己的代理在后台工作的「异步委托」，响应「数百毫秒」，多种endpointing设置，**训练70种以上语言·验证11种（含韩语）**，声音200种以上，LiveKit·Pipecat为合作伙伴。文章转载的Artificial Analysis语音到语音指数为**Muse 87 — Gemini Live Duplex 1 91、Phonic 1.1 90、Gemini Live 1 90在其之上**，价格为「每小时输入音频1.41美元（语音1.20 + Muse Ember 1.0 token 0.21）」，是AA的计算（我们没有直接打开AA的语音排行榜）。TechCrunch（Russell Brandom，12月17日）写这是押注「低成本和基准」的策略，没有写价格·地区。

Thinking Machines的**Inkling Interaction**我们通过TechCrunch（Connie Loizos，12月17日）阅读 — 「同时听取并响应」语音·视频·屏幕共享，根据上下文决定说话还是保持安静，把困难的事交给后台代理的模型，**美国免费网页演示（每次会话6分钟·每天15次，视频每秒只查看1次）**·开发者排队·「几个月内」全面开放，公司数字「语音到语音指数86.9 vs 谷歌Gemini 4 Live 86.6」·「开始说话约0.55秒 vs 0.41秒」·约4,100亿参数（5月为2,760亿）。我们没有打开公司文章，Meta转载的AA表中的「Gemini Live 1 90」和TML的「Gemini 4 Live 86.6」，模型名和出处都不同，**不是用同一把尺子量出的数字。**

## 3. EFF「Just the Links」 — 「把给学校的开关给所有人」，四项要求和一个扩展程序（事实，公民团体文章·媒体）

我们直接阅读了EFF（电子前哨基金会）12月17日的文章**「Google: Don't Stop at Schools — Give Everyone a Choice Over AI in Search」**（Rory Mir、Lena Cohen）。出发点是[NO.70](https://www.apholdings.kr/ko/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/)的FTC和解 — 文章说FTC认定谷歌「在没有办法关闭Gemini聊天机器人功能的情况下，以欺骗性·不公平的方式将其整合进搜索」，并写道其结果是谷歌决定向学校提供控制权，然后写**「学校能做到，所有人就能做到」**。要求有四项 — ①**无需登录**设置也能保留 ②**无需安装**（不要求扩展程序）③**细粒度控制**（连计算器·地图预览都去掉的「网页视图」不够）④**可委托**（开发者可通过URL·参数自动化）。所举的依据是「DuckDuckGo·Brave已经可以关闭」、「垄断经营者的自我优待」、「AI摘要让用户留在谷歌内部，导向监控·广告」，以及「谷歌『深度整合无法分离』的主张被FTC和解自己推翻了」。扩展程序**「Just the Links」**关闭搜索的AI摘要，文中写学校·图书馆·组织的管理员可以部署到受管设备上。TechCrunch（Sarah Perez，12月18日）补充的 — 谷歌和必应都支持，Chrome·Safari·Firefox·Edge·Brave·Vivaldi，移动端为Firefox·Safari，EFF的「不收集·不共享数据」句子（我们没有打开扩展程序页面），以及EFF自己说这是「只有有动力去找来安装的人才会用的权宜之计」。**谷歌的回应在两篇文章中都没有。**

## 简讯四条（事实 — 公司公告·研究机构·官方文件）

- **OpenAI「Staying in the loop」（12月18日，官方直接阅读）。**这是一项内部测量，测的是自家研究人员与编码代理Codex一起工作时，**代理做了多少研究设计决定、人对此知道多少**。用分类器扫描了4月1日~11月30日约15万个内部上下文窗口（排除同时40个会话以上的自动化），设计决定数**4月→11月增长16倍（流量8倍）**，研究人员对话的20%中至少有一个由代理主导的设计决定，L2以上的决定研究者事后提出异议的**约6%**，Codex在最终答复中说明决定的**不到一半**，到提出异议的中位时间1.5小时·35%在6小时之后。问卷（研究者94人·540题）中「不知道」43%·尝试作答的题目正确率45%，重要度7分的决定正确率也只有51%（随机33%）。公司写的局限 — 「异议少不代表决定好（可能是因为不知道而没提）」、自我报告的局限、「代理遗漏或错误传达信息时研究者可能不知道」。在[NO.52](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)的「AI挑选自己的产出」旁边，「人不知道AI的决定」以数字进入 — 这是公司自身的测量，没有作者署名。
- **METR「Hawk」（12月17日，官方直接阅读 — Mischa Spiegelmock）。**大规模运行长时代理评测的**开源评测平台**，基于英国AI安全研究所的Inspect、以AWS EKS搭建，取代此前的Vivaria。沙箱强化（gVisor·Kata·Nitro）、中央LLM代理、人的工具审批（human-in-the-loop）、「记录任务之外模型调用」的网关（计划中）。数字为**16周（7月27日~11月15日）沙箱170万小时，峰值一周31万小时·同时19,300个**。使用方列出了**EU AI Office·Trajectory Labs·SaferAI·SecureBio** — [NO.52](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)第3节中写「评测方也被评测」的那个Trajectory作为这个平台的用户列名，这一点很显眼。许可证名称文中没有（未查看GitHub）。
- **谷歌「Research Activation Fund」（12月17日，Google.org Leslie Yeh — 官方直接阅读）。**为AI（Co-Scientist·Antigravity的Gemini）提出的假设**在实验室验证所需的费用·算力·模型访问**提供资金的基金，只有入选9家（帝国理工学院·宾夕法尼亚大学·MIT·DNDi·国际马铃薯中心等）的名字，没有金额·期限·申请方法。这是与[NO.70](https://www.apholdings.kr/ko/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/)「简讯」中Anthropic「Claude Conjectures」（每课题12万美元·总计1亿美元·6个月公开）同一周、同一形态的文件 — 两者都是「用人的实验来确认AI提出的推测的钱」，一方写了金额，一方没写。除此之外不多写（其中一方是撰写本文的AI的制造商）。
- **Anthropic「Expanding our safeguards on AI research」（12月18日，Sam McCandlish — 撰写本文的AI的制造商，仅记事实）。**文中所写 — **从下一代Opus模型起，在所有模型规模上阻止LLM预训练工作（预训练数据·分词器·架构·优化器·扩展）**，阻止对用户可见，应用中自动替换为此前的Claude模型（API为可选），「大多数强化学习·内核工作在下一代Opus中不阻止，但之后可能扩大」；**从Fable 5.2发布起，训练公开模型「在预训练方法·架构·内核方面更慢地进步」**（不是请求，而是内置在模型中），目标是「在这一领域不大幅超过Opus 5.5」；非LLM机器学习·编码（金融模型·推荐·欺诈防范）允许；以「无法知道谁在请求，算力倍数会快速扩散」为由对所有用户默认适用，公司的句子是「部分正当研究也会被阻止，阻止并不完全」；公司数字为Fable 5.2诚实性Elo 1,137 vs 未做训练变更的版本1,118，「错误事实0」86.7 vs 87.3；自家下一次大型预训练推迟6周以上·14天等待测试·支持60~90天等待立法。针对这一公告，TechCrunch（Anthony Ha，12月19日）问「是安全，还是绊竞争对手的脚」，新闻通讯中出现了退订运动·排除Anthropic的许可证话题，但**因是当事方，只留标题。**我们不用撰写本文的AI做那种研究，所以也没有什么要应用的。

## 把三组放在一起读（解读）

第一，**「小模型」栏价格不变时，变化的是token数和幻觉率。**谷歌没有动价格，写的是「同样的分数，token少40%」，独立评测写的是「同为xhigh时token相近（166K vs 169K）」 — 这不是矛盾，而是[NO.52](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)的那句话。没有「模型名 + 推理级别」，「40%」和「3.80美元」都读不了。这次新出现的一列是**幻觉率随级别而动** — 同一个Helium，xhigh 18%·low 30%·minimal 59%。我们在[NO.46](https://www.apholdings.kr/ko/news/hydrogen-daily-driver-price-per-task/)提出按每任务成本来读「每天用的模型」时，表里有「完成·token·成本·时间」四列，现在还需要「级别」和「幻觉率」。为了便宜而调低级别，成本和「说错话的比率」会一起变动，而那个比率只在独立评测表里有，公司文章里没有。Mistral这边变的不是价格而是**许可证措辞** — 我们在[NO.51](https://www.apholdings.kr/ko/news/open-weights-take-seven-in-ten-tokens/)中建了「许可证条件列」，这一栏是「MIT + 排除托管服务商·年营收10亿美元以上」。像我们这样的小公司在那一列属于「免费」，替我们运行模型的一方（MaaS）属于「另签」 — 同一个模型，下载自己运行还是通过API使用，条件不同。

第二，**「实时」栏不是四个模型，而是四个「插话的权限」。**四家公司都写了「边听边说」，三家（OpenAI·谷歌·TML）写到了「看」，两家（OpenAI·TML）写了「困难的事交给后面的模型」。在[NO.69](https://www.apholdings.kr/ko/news/agent-takes-the-screen-and-two-scoreboards/)中写「代理接管我的屏幕的那天」时，权限表里有「屏幕控制」一行，而这四个模型是**「摄像头·麦克风保持开启的情况下，由模型决定何时说话」**这另一行。公司自己写的局限就是那一行的内容 — 「可能说自己做了被跳过的步骤」（OpenAI）、「视频每秒只查看1次」（TML演示）、「摄像头只在用户打开时启用」（OpenAI）。而三张计分表（转载AA语音指数的Meta、自建基准的TML、「5项中4项」的OpenAI）是不同的尺子 — [NO.52](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)的「一张计分表不够」在语音上同样成立。这一栏对我们直接相关的原因是TalkReady（英语会议工具）和Lia（带语音的视频），所以下面「如果是我们」的第2条不是「哪个模型更好」，而是「要记下哪些设置」。

第三，**「关闭句」表的「谁写的句子」列中出现了公民团体栏。**在[NO.70](https://www.apholdings.kr/ko/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/)中写了监管机构（FTC）·提供方（Adobe）·竞争主管机构（CMA）写的三句话，EFF的句子是「提供方不写，我们就用扩展程序来写」，同时「不要求扩展程序」是要求② — 这就是它自称权宜之计的原因。四项要求（无需登录·无需安装·细粒度控制·可委托）可以读作「关闭句」的**质量标准**。把我们应用的「关闭」对照这四条 — 无需登录是「不适用（在应用内）」，无需安装是「是」，细粒度控制是「否（不是按功能而是全部）」，可委托是「否」。而谷歌没有回应、学校用开关的上线日期仍是「几个月内」，意味着NO.70的「从何时起·到哪里」列仍然空着。

## 如果是我们 — 运营电商·应用·AI网红的小团队本周要做的三件事（实战）

1. **在模型成本表（[NO.46](https://www.apholdings.kr/ko/news/hydrogen-daily-driver-price-per-task/)·[NO.52](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)）中加入「幻觉率（独立评测·标注级别）」列，用Helium的high·minimal两个级别只跑同样的3件输入。**把NO.45·46·52的3项测试（成分表条目提取·电商咨询分类·Lia脚本校对）用Helium **high**和**minimal**跑一遍，放在Hydrogen旁边，连同每任务成本·时间，由人来数「说错事实的次数」 — AA的18%/59%在我们的工作中是几次，只能从那张表里得出。四项迁移断点（PDF默认值·缓存·temperature）在测试前写进设置。Mistral 5 Nano在「许可证条件列」记为「Ecosystem Open-Weight 5 / 托管方·10亿美元以上另签 / 预览版」，跑不跑要等代表决定之后（需要一张GPU，我们现在没有）。
2. **在权限表（[NO.50](https://www.apholdings.kr/ko/news/allowed-list-before-the-agent-arrives/)·[NO.69](https://www.apholdings.kr/ko/news/agent-takes-the-screen-and-two-scoreboards/)）中加入「常开输入（摄像头·麦克风保持开启）」一行，为TalkReady·Lia各写三格** — 「何时说话（插话设置·endpointing）」、「看不到什么（每秒查看次数·小字·快速动作）」、「谁来打开（是否只在用户打开时）」。TalkReady目前不用实时模型的设计先在那一行记为「不适用」，要不要接入全双工，把四个模型的价格·地区·韩语清单（OpenAI API新增韩语声音·Meta验证11种含韩语·TML仅美国）各写一行之后由代表决定。Lia视频的语音继续沿用现在的方式，若要更换，在[NO.64](https://www.apholdings.kr/ko/news/ai-disclosure-reach-watermark-and-live-translate/)「文件层」检查表中一并写上「哪个语音模型·有无水印」（OpenAI·Meta的文章都没有提到水印）。
3. **在「关闭句」表（[NO.61](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)·[NO.70](https://www.apholdings.kr/ko/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/)）中把EFF的四条标准作为列加入，填上我们的三个应用** — SafeList·Hangeul Cubs·CourtMate的AI功能「关闭」在无需登录/无需安装/按功能/可委托中做到了哪一步，以「是·否·不适用」记录。本周的结果（上面解读中的「是·否·否」）意味着没有「按功能关闭」和「组织单位」，两者先做哪个由代表决定。另外，「不由我们决定的日期日历」中12月21日那一行（Meta英国条款变更期限，NO.70）的结果本周内确认并写进下一篇 — 我们没有要做的事，只记录。

## 这次没有选的

围绕Anthropic「AI研究安全措施」的报道 — TechCrunch「是安全还是绊脚」（12月19日）·「Anthropic想放慢速度，华尔街押注加速」（12月18日，投资）·「前OpenAI·Anthropic研究者的安全标准主张」（12月16日）·退订运动·MITNC-1.0许可证（新闻通讯提示） — 因是当事方·投资·主张，只留标题。「用Claude语音执行任务」（TechCrunch 12月17日）也因当事方只留标题。Meta「将Muse对话记录用于广告」（AI Times，新闻通讯提示1处 — 未确认Meta官方文章）也关系到我们的Lia当事方身份，看到官方文件后在下一篇写。5个假冒Muse应用（The Hacker News 12月19日）·LiteLLM代理漏洞·ServiceNow AI平台漏洞按安全文章原则只留标题（不写手法）。谷歌Muse Video 2视频排名第1·30秒2.40美元（VentureBeat 12月17日）作为NO.70的后续资料，谷歌2026年终总结·EmbeddingGemma Biomed·Gemini Decision 2·Intelligent UI·OpenAI的两篇随笔·FAA内部举报·Grok诉讼·Mercor事故·英伟达听证会·Lutnick发言属于主题之外或政治·司法，只留标题。ZDNet Korea「代理支付 — 没有单一标准地捆绑生态」（新闻通讯提示，未查看原文）作为[NO.69](https://www.apholdings.kr/ko/news/agent-takes-the-screen-and-two-scoreboards/)实战3的后续资料保留。Thinking Machines的估值（Wired转述）属于投资，不写。

## 本次消息中未能确认的

- Helium的基准·行为·安全数字以及「少40%·20~30%·2倍」全是公司公布的，「取代Hydrogen」是9to5Google·VentureBeat的叙述，官方文章没有那句话。251 token/秒·Flex/Priority价格·四项迁移断点只有VentureBeat一处（转述CellCog审计），我们没有打开价格页面·模型卡·Safety and Security Report。AA的v5.1「平均下降约3分·前3名不变」是首页摘要，方法论页面后半部分（版本历史）没有读到。所有AA数字都是AA自己评测集的值，我们没有用过Helium。
- Mistral 5的基准表·「28倍」·Surge AI胜率·拒绝率是公司公布的，「对恶意请求的拒绝率更高」是内部主张（TechCrunch转述）。Nano的激活参数在官方文章为7B·模型卡6.7B·访谈5B，各不相同。许可证全文没有打开，「MaaS·10亿美元」条件是VentureBeat转载的。上下文1M·训练token数是VentureBeat读的模型卡。2.29亿欧元只有TechCrunch一处。
- GPT-Live-1.2的「5项中4项」·50.6%·客户数字（Fin·Sable）是公司公布的，价格·地区·Free/Go能否用视频·系统卡没有确认。Muse Realtime Voice的指数87和上位模型分数·每小时1.41美元是Meta文章转载的AA数字，AA语音排行榜没有打开。Inkling Interaction只有TechCrunch一处（未查看公司文章），86.9/86.6·0.55/0.41秒·410B是公司数字。「Gemini 4 Live」和「Gemini Live 1」是否为同一个模型没有确认。
- EFF扩展程序页面（支持的浏览器·数据收集句子）没有打开，那部分是TechCrunch转载的。谷歌的回应两篇文章都没有，我们也没有另行确认。学校用开关的上线日期与NO.70一样是「几个月内」。
- OpenAI「人的监督」是公司自身测量（无作者署名），METR Hawk的许可证未查看GitHub，谷歌基金的金额·期限文中没有。Anthropic文章的数字（Elo·6周·14天）是公司公布的，「下一代Opus」没有日期。
- 没有任何一项是我们复现或测试过的。「如果是我们」三条本周开始，结果写在下一篇。

## 一起读的文章

我们直接打开并确认了性质不同的来源。分为公司公告·官方文件、独立评测·研究机构、公民团体、媒体报道、我们此前的文章。

公司公告·官方文件：

- [Introducing Gemini Helium（Google，Koray Kavukcuoglu，12月18日）](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) — 英文，1.50/7.50美元·1M·5级·「token少40%」·公司基准·安全数字·提供范围
- [Mistral 5. Nano and Flash.（Mistral AI，12月17日）](https://mistral.ai/news/mistral-5/) — 英文，95B/7B·422B/24B·预览版·Ecosystem Open-Weight 5许可证·API价格·AA 35.6/40.4·英伟达Nemotron
- [Introducing GPT-Live-1.2 with full-duplex video（OpenAI，12月18日）](https://openai.com/index/introducing-gpt-live-1-2/) — 英文，全双工视频·各层级默认模型·Quip·API speech_eagerness·声音41/40种·局限句
- [Introducing Muse Realtime Voice（Meta，12月17日）](https://research.meta.ai/blog/muse-realtime-voice) — 英文，Meta Model API·异步委托·AA语音指数87与上位模型·每小时1.41美元（AA）·验证11种语言·LiveKit/Pipecat
- [Staying in the loop: Measuring human oversight of agent-mediated AI research（OpenAI，12月18日）](https://openai.com/index/human-oversight-of-ai-research/) — 英文，15万上下文窗口·16倍·异议6%·说明不到一半·正确率45%·公司写的局限
- [A new fund to help scientists validate AI-generated ideas（Google.org，Leslie Yeh，12月17日）](https://blog.google/company-news/outreach-and-initiatives/google-org/research-activation-fund/) — 英文，入选9家·实验室验证费用 — 无金额·期限
- [Expanding our safeguards on AI research（Anthropic，Sam McCandlish，12月18日）](https://www.anthropic.com/news/expanding-safeguards-ai-research) — 英文，从下一代Opus起阻止预训练工作·训练变更·自动替换·6周/14天/60~90天 — 撰写本文的AI的制造商，仅记事实

独立评测·研究机构：

- [Gemini Helium（Artificial Analysis，12月18日）](https://artificialanalysis.ai/articles/gemini-helium) — 英文，智能指数v5.1 55/50·每任务3.80/2.28美元·Opus 5.5 Max 55/11.99美元·幻觉率18/30/59%·token 166K vs 169K
- [Mistral 5 Flash and Nano（Artificial Analysis，12月17日）](https://artificialanalysis.ai/articles/mistral-5-flash-and-nano) — 英文，40/36·0.83/0.48美元·Kimi K3.1 Pro 47·DeepSeek 41·Haiku 5.5 1.87美元·网络安全指数65
- [Artificial Analysis Intelligence Index方法论v5.1（12月18日更新）](https://artificialanalysis.ai/methodology/intelligence-benchmarking) — 英文，9项评测·4类各25%·新增FrontierPhysics·Omniscience 3,000题·Briefcase v1.1 — 版本历史后半部分未查看
- [Open-Source Agent Evaluation Platform — Hawk（METR，Mischa Spiegelmock，12月17日）](https://metr.org/blog/2026-12-17-hawk/) — 英文，基于Inspect·AWS EKS·170万沙箱小时·使用机构4家·许可证未注明

公民团体：

- [Google: Don't Stop at Schools — Give Everyone a Choice Over AI in Search（EFF，Rory Mir、Lena Cohen，12月17日）](https://www.eff.org/deeplinks/2026/12/google-dont-stop-schools-give-everyone-choice-over-ai-search) — 英文，要求4项（登录·安装·细粒度·委托）·Just the Links·受管设备部署·引用FTC和解

媒体报道：

- [Google launches new, faster, more capable low-end AI model Gemini Helium at $1.50/$7.50 and 251 tokens per second（VentureBeat，Carl Franzen，12月18日）](https://venturebeat.com/technology/google-launches-new-faster-more-capable-low-end-ai-model-gemini-helium-at-1-50-7-50-and-251-tokens-per-second) — 英文，251 tok/s·Flex/Priority价格·AA比较表（Sonnet 5.5·Sol·Terra·DeepSeek·Mistral）·CellCog迁移断点4项
- [Gemini Helium rolling out as the new default model for Gemini agent（9to5Google，Abner Li，12月18日）](https://9to5google.com/2026/12/18/gemini-helium/) — 英文，Pro·Ultra全球·免费为Auto·代理默认模型·AI Mode·Workspace待推出
- [Mistral 5 surprises with Nano and Flash models that outperform its prior flagship at 1/11 to 2/5 the size（VentureBeat，Carl Franzen，12月17日）](https://venturebeat.com/technology/mistral-5-surprises-with-nano-and-flash-models-that-outperform-its-prior-flagship-at-1-11-to-2-5-the-size-and-nano-runs-on-a-single-gpu) — 英文，模型卡数字·许可证条件（MaaS·10亿美元）·AA比较·硬件·不一致2处
- [Mistral takes aim at China's open AI dominance with 2 new models（TechCrunch，12月17日）](https://techcrunch.com/2026/12/17/mistral-takes-aim-at-chinas-open-ai-dominance-with-two-new-models/) — 英文，Stock访谈·H100 1张·内部拒绝率主张·2.29亿欧元
- [OpenAI adds live video chat to ChatGPT（TechCrunch，Ivan Mehta，12月18日）](https://techcrunch.com/2026/12/18/openai-adds-live-video-chat-to-chatgpt/) — 英文，摄像头·屏幕共享·Quip·Be My Eyes
- [Meta's Muse wants to be the voice of your app（TechCrunch，Russell Brandom，12月17日）](https://techcrunch.com/2026/12/17/metas-muse-wants-to-be-the-voice-of-your-app/) — 英文，200种声音·竞争格局 — 无价格·地区
- [Thinking Machines launches its real-time AI model in limited preview（TechCrunch，Connie Loizos，12月17日）](https://techcrunch.com/2026/12/17/thinking-machines-launches-its-real-time-ai-model-in-limited-preview-about-seven-months-after-first-showing-it/) — 英文，Inkling Interaction·免费演示6分钟/15次·86.9 vs 86.6·410B — 公司数字
- [EFF calls on Google to let everyone turn off AI in Search, launches an AI-removing extension（TechCrunch，Sarah Perez，12月18日）](https://techcrunch.com/2026/12/18/eff-calls-on-google-to-let-everyone-turn-off-ai-in-search-launches-an-ai-removing-extension/) — 英文，谷歌·必应·支持的浏览器·「不收集数据」·「权宜之计」·谷歌无回应

我们此前的文章：

- [「关闭」被写进文件的一周 — 学校开关·Photoshop复选框·重新开放的命令（AP News NO.70）](https://www.apholdings.kr/ko/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/)
- [代理接管了屏幕 — 「门打开的日期」空格（AP News NO.69）](https://www.apholdings.kr/ko/news/agent-takes-the-screen-and-two-scoreboards/)
- [不标注「用AI制作」就会被排除在推荐之外 — 披露的四层（AP News NO.64）](https://www.apholdings.kr/ko/news/ai-disclosure-reach-watermark-and-live-translate/)
- [「信一次就完」在三层上被打破了 — 关闭句（AP News NO.61）](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)
- [「中间栏」Gemini 4 Neon — 一张计分表不够的三个理由（AP News NO.52）](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)
- [十个token中有七个流向开放权重模型（AP News NO.51）](https://www.apholdings.kr/ko/news/open-weights-take-seven-in-ten-tokens/)
- [在代理到来之前写下「可以做的事」的三份文件（AP News NO.50）](https://www.apholdings.kr/ko/news/allowed-list-before-the-agent-arrives/)
- [「每天用的模型」栏出现了 — 按每任务成本来读的方法（AP News NO.46）](https://www.apholdings.kr/ko/news/hydrogen-daily-driver-price-per-task/)
