---
no: 66
slug: human-effort-label-cryptanalysis-off-limits-and-simple-code-first
date: 2026-12-09
category: 洞察
tags: AI 音乐标签 · 使用政策 · 抗量子密码 · Nano Banana 3 · 智能体指南
title: 三个平台用三种方式写下“完全 AI”——TIDAL 自 12 月 9 日起拒收“100% AI”曲目，Suno 以“人的努力”授予徽章却没有写出标准数字，Anthropic 在使用政策中禁止“破解广泛使用的密码的方法”，Hugging Face 同日把 SSH 密钥换成抗量子方案，Google 给新图像模型的所有产出都加上了水印和 C2PA
summary: YouTube 没有写明“完全 AI 音乐”的定义，就把它排除出订阅收益分成，五天后，TIDAL 以“100% AI 生成”作为拒收标准，Suno 以“可验证的最低限度的人类创造力”作为徽章标准——两者都没有数字。Epoch AI 测得人只能分辨出 54% 的最新模型图像。Anthropic 在使用政策中加入了“禁止开发密码攻击”条款（当事方——只转述事实），Hugging Face 于 12 月 9 日把 SSH 主机密钥换成抗量子组合。Google 的 Nano Banana 3 在提供图层和 SVG 输出的同时，给所有图像都加上了 SynthID 和 C2PA。标签、政策、标识，这三份记录按事实、解读、我们会怎么做来划分。
---

本文由 AI（Claude）协助撰写，并经编辑审校。先说明利益关系。我们公司是 Anthropic 和 OpenAI 两家公司的付费客户，也使用 Google、Meta 的模型做测试。本文第 2 部分（使用政策修订）和“简讯三则”的第一条（智能体指南）的当事方，是撰写本文的 AI 的制造商 Anthropic。因此这部分只转述政策和文档中写明的事实，不加一句关于政策是否正确、指南是否优秀的评价。第 1 部分（音乐平台的 AI 标签）中，我们是运营 AI 人设“Lia（我们的 AI 人设）”视频账号的当事方，所以只写规则的适用，不写规则的对错。第 3 部分（Google 图像模型）讲的是我们可以使用的工具，但我们没有试用过，也与 Google 没有广告或赞助关系。按照安全类文章的原则，哪些密码、如何薄弱，任何文档里都没有，我们也不写。公司发布的数字标注为“公司发布的”，仅来自一家媒体的内容同时写明了出处。本文不构成对任何特定企业的投资意见。

12 月 7 日的 NO.65 中，我们写道，YouTube 把“完全 AI 音乐”排除出订阅收益分成，却没有写明“完全”的定义，并以“平台依据什么判断为完全，我们是否知道——目前的答案是不知道”作结。两天之内，两个平台在这个空白处填入了不同的答案——一个是“100% AI 生成”这一拒收标准，一个是“人的努力”这一徽章标准。而同样在 NO.65 的第 1 部分（密码联合声明）之后，又各添了一份“政策”和一个“日期”——模型制造商在使用政策中加入了禁止条款，分发模型的平台则写下了更换自己密钥的日期。第三条消息是图像模型的新版本，我们关注的不是功能，而是“所有产出都带有标识”这一句话。这三条消息都是“谁写下了什么”的记录——定义、禁止、标识。按事实、解读、我们会怎么做来划分。

## 1. “完全 AI”的定义——TIDAL 以“100%”拒收，Suno 以“人的努力”授予徽章，而人只能分辨出 54%（事实，公司发布、独立机构调查、媒体——我们是当事方）

我们直接阅读了 TIDAL 11 月 25 日的公告《AI Music Is Banned》（公司杂志账号）。其中写明的规则是——“自 12 月 9 日起，提交给 TIDAL 的完全 AI 生成曲目将被拒收并从平台删除”，发行商也不能递送此类曲目。定义是“100% AI 生成”“完全使用 AI 工具制作的曲目”，并以 Suno 和 Lyria（Google 的音乐生成模型）为例。例外也只有一句——“借助 AI 工具辅助、但并非仅由 AI 产出的曲目，在平台上是允许的。”判定方法有二——合作伙伴 Ircam Amplify 的 AI 检测技术，以及发行商元数据（写着“仅由 AI 工具生成”的曲目同样拒收）。公司数字也一并给出——过去 90 天递送的曲目中约 43% 被检测为完全 AI 生成，11 月 6 日当天超过 60%，目录中约 2,700 万首曲目（6.3%）被标记为 AI，其中 96% 在最近三个月播放量为 0，因冒用艺人身份已删除 6.5 万首以上。这份公告写明，此前 TIDAL 对此类曲目只做“识别、标注、不计收益”，下一步选择了拒收。也就是说，TIDAL 的“完全”由检测器和元数据来判定，“辅助”则是允许的。

我们直接阅读了 Suno 官方博客 12 月 7 日的文章《Promoting human artistry and a healthy music ecosystem》（联合创始人兼 CEO Mikey Shulman）。文章写道“YouTube 和其他流媒体平台打算把完全 AI 生成的曲目排除出变现”，并表示“认同这一决定的精神”。标准只有一句——“音乐的盈利能力应当完全取决于人的努力和意图，而不是用了什么工具。”并且写道，对于“一个提示词就生成整首低质量歌曲的情况”，“应当要求简单的披露”。预告的功能有两个：“Suno Liner Notes”——一个不公开的只读链接，展示一首歌背后人的贡献和努力，由创作者选择是否分享给其他平台、发行商和合作者；“Human-authored”徽章：创作者可以给具有“可验证的最低限度的人类创造力”的歌曲加上。时间是“未来几周”，没有具体日期。也没有标准数字——“最低限度”是多少、用什么验证、Liner Notes 里包含什么，文章里都没有。The Decoder（Jonathan Kemper，12 月 8 日）把这一点写进了标题（“没有说明如何衡量创造力”），并补充了背景：8 月 Suno 公布了下载上限和“帮助其他平台识别 AI 歌曲的透明度工具”，以及慕尼黑地方法院在德国音乐版权协会 GEMA 的诉讼中作出不利于 Suno 的判决（判决原文我们没有打开）。Suno 的文章没有提到 TIDAL。

把三个平台的“完全”并排来看——YouTube（NO.65）没有定义，“完全 AI 曲目排除出订阅池”；TIDAL 以“100% AI、元数据、检测器”拒收；Suno 以“可验证的最低限度的人类创造力”授予徽章。两条轴不同——TIDAL 看“AI 占多少”，Suno 看“人占多少”。而且三者在这个“多少”上都没有数字。填补这个空白的是检测工具，而关于人这一侧的数字，Epoch AI 在 12 月 3 日给出了。我们直接阅读了《People spot AI-generated images from recent models 54% of the time, close to chance》（Luke Emberson、Amreeta Das）——向 761 名美国成年人询问图像是否为 AI 生成，并同时收集其确信程度。2025 年以后推出的 9 个模型（Midjourney v7、v8.2，Google Nano Banana Pro、2、2.1，OpenAI GPT Image 1.5、2、2.5、2.6）的图像，被正确判为 AI 的比例合计为 54%（2,922 次判断中 1,592 次，90% 置信区间 53%~56%）——抛硬币是 50%。2022 年 Midjourney v1 为 72%，2023 年 v5 为 70%。把真实照片判为照片的比例同样是 54%，并且受访者的平均确信度为 80%，实际正确率却是 55%。这是图像而不是音乐，也只是一个美国样本，但“人看了分不出来”这个数字，与“平台用工具来判定”这一规则出现在同一周。作者写道，2025 年以后模型之间的趋势“微弱且噪声很大”，分析与局限部分的正文在我们拿到的文本中是空的，所以方法的细节我们没有确认。

写明我们与此的关系。我们不制作音乐，但我们是在 YouTube、Instagram、TikTok 上发布 AI 人设视频的当事方。这三条规则仅限于音乐，不直接适用于 Lia 的视频——但“完全”的定义因平台而异、判定通过检测器和元数据进行、预告了创作者自行证明“人的贡献”的工具，这三点都可能以同样的形态出现在视频平台上，所以记在这里。我们不写规则的对错。

## 2. 密码声明的下一格——制造商在使用政策中写下了“禁止”，平台写下了更换密钥的“日期”（事实，公司政策、公司发布、媒体——当事方）

我们直接阅读了 Anthropic 使用政策（anthropic.com/legal/aup，标注“生效日期 2026 年 12 月 8 日”）。撰写本文的 AI 的制造商是当事方，所以只转述条款。在“通用使用标准”之下有一节“不得开发密码攻击（Do Not Develop Cryptographic Attacks）”，禁止的有两句——“开发破解实际系统中已部署的广泛使用的密码的新的或改进的方法”，以及“开发解决广泛部署的密码赖以保证安全的（数学）问题的新的或改进的技术”。同一节中也有允许的内容——“学习、教授、讲解”密码体系，以及“无关的数学研究”，只要不用于上述目的，就不被禁止。同一天，claude.com 的更新日志中有一条“关于密码分析的使用政策和网络安全防护措施更新”，摘要是“扩大网络安全防护措施……更新使用政策，针对破解广泛使用的密码的新的、改进的方法”——我们拿到的更新日志存档中没有比例、模型名称和适用客户。The Decoder（Matthias Bastian，12 月 8 日）称从更新日志中读到了更多——扩大后的过滤器已应用于 Opus 5.5、Fable 5.2、Mythos 5.2，公司预计影响不到 Opus 会话的 0.006%，适用于包括网络安全验证计划参与者在内的所有客户，被拦截的请求会标记为“cryptanalysis”类别，应用中的加密、非密码类量子算法、修复既有密码代码中的 bug 仍被允许，公司承认“可能会妨碍新密码技术、数论、复杂性理论方面的正当工作”，误报可以通过 Claude Code 的 /feedback 提交。这些细节我们视为一家媒体转述的内容。这项政策是否是 NO.65 联合声明（“增加安全防护措施”）的具体化，政策文档没有引用声明，所以我们不作关联——只记下日期相隔三天这一事实。

同一篇 Decoder 文章还写了两点，我们都不写进正文。一点是《纽约时报》援引匿名消息人士报道称是“某个密码体系”的弱点——声明没有写体系名称（NO.65），这是一家的匿名传言，按安全类文章原则，我们不推测体系。另一点是 Anthropic 的数学家 Levent Alpöge 在 X 上写道“用 Claude 解决了数论中的多个大问题”——文章本身写道，“公开的只有 41 个 Lean 文件的存档，本人说‘有些是垃圾’，滑铁卢大学的分析显示每个文件只写了命题、证明处为空”，所以除了“存在这一主张”之外不多转述（他也是当事方）。

另一边，我们直接阅读了接收模型并使用的一方的举措。Hugging Face 博客 12 月 8 日的文章《Post-quantum SSH on the Hub》（Adrien，XciD）。日期有三个——12 月 3 日应用混合密钥交换 mlkem768x25519-sha256，12 月 7 日起可在账户设置中注册 ssh-mldsa44-ed25519 密钥，以及 12 月 9 日 09:00 UTC 更换 hf.co（Git over SSH）、ssh.hf.space（Spaces）、ssh.hf.jobs（Jobs）三处的主机密钥并加入抗量子主机密钥。算法方面，密钥交换用 ML-KEM-768（NIST FIPS 203）与 X25519 的组合（只要其中一个安全，连接就安全），签名用 ML-DSA-44（FIPS 204）与 Ed25519 的组合（两者都必须验证通过）。同一天起，SHA-1 RSA 签名（ssh-rsa）和 DSA 密钥将被拒绝，Ed25519、ECDSA、RSA（SHA-2 签名，OpenSSH 7.2 之后的默认）密钥保持不变。用户要做的是：看到“远程主机标识已更改”警告时，用 ssh-keygen -R 删除旧条目，并加入文章中给出的新 known_hosts 行；CI 和自动化要在更换之前预先加入新行；ssh-keyscan 的输出未经认证，不要使用；DSA 用户要改用 Ed25519——除 DSA 外不需要新建密钥。HTTPS 访问和访问令牌不受影响。文章给出的理由是，引用了 Anthropic 和 OpenAI 12 月 5 日的联合声明，“NIST 抗量子标准基于不具有同样弱点的另一套数学原理”，两家公司把自家的迁移提前到了 2027 年上半年，“具有密码学意义的量子计算机，大多数估计在 2030 年代”，以及“现在存储、以后解密”的风险。政府声明我们不直接引用。NO.65 中我们把“我们各供应商的迁移说明和日期”列为“需要确认”，而我们使用的一个平台写下了第一个日期——而且不是“到何时为止”，而是“几点更换”。

## 3. Google Nano Banana 3——图层、SVG、8K，以及“所有产出都带 SynthID 和 C2PA”（事实，公司发布、模型卡、媒体）

我们直接阅读了 Google 博客 12 月 8 日的文章《Nano Banana 3》（Bea Alessio、Nicole Segaran，DeepMind）和 DeepMind 模型卡。功能包括——通过点按、涂鸦、提示词选中一个物体并只修改它，把平面图像拆分为背景、物体、文字图层并补全被遮挡的部分，用十六进制色码改色、用字体名称改文字，透明背景，在 API 和 Google Flow 中输出 SVG（文字可编辑），多轮一致性和主体一致性，文字渲染与翻译，默认 1K、2K 并支持 4K、8K 放大，用多张参考图固定风格，基于 Gemini 和网络搜索的“真实世界知识”，画幅比例转换。自 12 月 8 日起提供——Gemini 应用、Google 搜索、Gemini Notebook（18 岁以上），面向 AI Pro、Ultra、AI Pro for Education 订阅者的 Google Pics、Docs、Slides、Drive 和 Flow，Antigravity 和 Gemini API 付费层、AI Studio（付费密钥或订阅），企业版 Gemini、Workspace、Google Ads，以及与 Adobe、Comfy、Figma Weave、虚幻引擎的集成。发布文章中没有基准测试数字。关于标识的句子只有一句——“用 Nano Banana 3 生成或编辑的所有图像都包含不可察觉的 SynthID 水印和 C2PA Content Credentials”，来源确认可通过上传到 Gemini 应用、Google 搜索、Chrome 中的 Gemini 或 SynthID Detector 进行。模型卡写明基础是 Gemini 3.6 Flash，部分扩展功能依赖 Gemini 4 Hydrogen，并列举了局限——1K 下小字模糊、长段落效果不佳，输入与输出之间的角色一致性并不总是完美，遮罩和涂鸦编辑对指令的遵循只是部分的，偶尔左右混淆，高级世界知识、3D 推理、真实感有限，可能出现幻觉。知识截止日期按 3.6 Flash 为 2026 年 3 月，部分领域截至 2025 年 1 月。训练数据写为“与 3.6 Flash 相同”，并转向该模型卡。

价格和对比表是媒体读到的。The Decoder（Bastian，12 月 8 日）转述了 AI Studio 的价格页面——仅限付费 API 层，标准单价与 Nano Banana 2.1 相同，输入每 100 万 token 1.50 美元、文本输出 7.50 美元、图像输出 30 美元，一张图像 1K 为 0.034 美元、2K 为 0.050 美元、4K 为 0.113 美元、8K 为 0.340 美元（批处理减半），SVG 输出没有单独的档位，按 token 单价计费，但“Google Cloud 把每个图层算作一张图像”，搜索接地每月 5,000 次免费后每 1,000 次 14 美元（我们没有打开价格页面——仅一家媒体）。同一篇文章转述的 Google 内部评测（Elo）显示，图层分离为 1,109 对 GPT-Image-2.5 Sunburst 的 997，图层 SVG 为 1,093 对 994，智能体任务为 0.601 对 Nano Banana 2.1 的 0.450、GPT-Image-2.5 的 0.201，而在颜色控制（1,033 对 1,146）和风格化（1,040 对 2.1 的 1,098）上落后，文章还指出对比对象不是最新的 GPT-Image-2.6 而是 2.5——这是公司自己的测量，且是发布文章中没有的表格，所以作为“媒体转述的公司数字”处理。9to5Google（Abner Li，12 月 8 日）写的是 Gemini 应用方面——模板和风格图库，用 @ 提及调用的已保存风格，带有 Restyle、Select、Resize、Erase 工具的编辑器，一次 4 张（AI Pro、Ultra 为 10 张）。

我们在这条消息中看到的不是功能，而是两点。第一，这是 NO.64 的“AI 披露的四层（账号、帖子、文件、token）”中文件层默认值为“开启”的又一个例子——Mistral 的文本水印在 API 中默认关闭（NO.64），而 Google 的 Gemini 4 Live 音频和这次的图像对“所有产出”都开启。第二，这是 Epoch AI 的 54%（第 1 部分）所包含的 Nano Banana Pro、2、2.1 的下一个版本，而“图层分离”和“SVG”是对产出再编辑的功能——文章写道，编辑后的图像也会带上 C2PA——所以对我们来说，“编辑历史是否保留在标识中”是比功能更先要确认的事项。我们没有试用过。

## 简讯三则（事实，公司发布、平台发布——第一条为当事方）

- Anthropic《工程师如何把想法做成智能体》（12 月 7 日，claude.com，Abby Sticha，FDE 团队——当事方，只写事实）。这份 28 分钟的指南分 5 个阶段 13 步——确定优先级（选择用途，“是否具有智能体的形态”“是否准备好开发”两道关卡），发现与设计（用途、架构、平台、验收标准），构建、评估、证明可投入运行（原型、评估集、提升评估、生产环境、影子模式），上线审批，维护（部署计划、维护）。转述几句——“在确定性规则就足够的地方，建议使用代码”，常见的失败是“把写下规则后完全确定性的工作做成智能体”，替代方案列举了预测式 ML 模型、优化求解器、一次调用即可完成的分类和摘要。验收标准（准确率目标、致命错误、人工介入点、权限、业务指标）要“在开发之前与审批部门书面达成一致”，并在生产测试之前固定目标；安全审查“应与开发并行，而不是在上线时进行”，“上线前一周才做第一次安全审查”是常见的延误原因；评估要用“以模拟 MCP 服务器承载的生产系统快照”，而不是手工挑选的历史案例，首个原型之后不要再使用合成数据；上线前要确定运营负责人（通常是技术负责人加业务负责人），由其负责运行手册、评估集、提示词、回滚、漂移和单次成本。文中写道，企业通常有“几十到几百个”候选用途。The Decoder（Bastian，12 月 8 日）在同一天做了摘要。我们不写指南的好坏。
- Hugging Face《Harness Adapters for All, Now!》（12 月 7 日，ben burtenshaw、Younes B、Nathan Habib、Lysandre）。NO.57“简讯”中的 harness 适配器（11 月 20 日文章）成了公开软件包——面向 Inkling 2 Mini 的 6 种 LoRA 适配器（Pi、Hermes Agent、Codex CLI、Oh My Pi、OpenCode、DeepSeek Harness），含 GGUF，UltraTerminal 数据集（约 5,000 个任务）和 TRL 训练配方，Qwen4-35B-A3B 适配器“即将推出”。作者测量——Terminal-Bench 2.1（Pi，1 小时）三次中成功一次的比例从 56.2% 升至 70.8%（89 个任务），在 4 小时上限下输出 token 减少 38%、工具调用减少 22%，SWE-bench Pro（Hermes，2 小时）50 个任务中从 36 升至 42；Qwen4 适配器 token 减少 35%~59%，而准确率写为“常常略低且不确定性较大”。适配器训练成本的示例是以 LFM3-1.7B 为基准“约 10 美元”（HF Jobs）。许可证在我们拿到的文本中没有。
- Qwen4-35B-A3B（12 月 4 日，Hugging Face 博客 + 阿里巴巴 Qwen 团队）。约 35B 中每个 token 激活约 3.8B，256 专家 MoE，加上逐层 n-gram 嵌入约 20.5B，合计“约 56B”（Hub 标注 57B），上下文 100 万 token，支持文本、图像、视频输入，许可证 Apache-2.0，GGUF（Q4_K_M、Q6_K、Q8_0）、MLX、vLLM、SGLang 以及 AWS、Google Cloud、戴尔本地部署。正文中没有基准数字，仅以图表与 Qwen3.8-Flash-Next、Qwen3.8-27B、Inkling2 Mini 对比，写道“相近或有时更好”。作为 NO.51 后续“许可证条款栏”，记为 Apache-2.0——本文中 Inkling 2 Mini（上一条）与这两个模型在同一周于 harness、本地运行方面被并列提及，这一点只作为事实保留。

## 三份记录合起来读（解读）

第一，“完全”的定义，一旦由平台写下，就变成了“用什么来判定”的问题——而且判定的不是人，而是工具。YouTube 没有定义，只写了结果（排除出订阅池）；TIDAL 同时写下了“100%”这一定义和“检测器加元数据”这一判定手段；Suno 写下了相反一侧的定义“人的努力”和“创作者自行证明”这一手段。三篇文章里都没有数字，我们认为这不是偶然——一旦把“多少”写成数字，就会有人去凑那个数字，所以平台写工具而不写数字。Epoch AI 的 54% 是显示人的眼睛为何被排除在这种判定之外的数字（图像、仅一个美国样本这些限定不变）。我们读出的结论是，“我们的内容是不是完全 AI”仍然不是由我们来回答的问题——我们能回答的只有两个：“平台的检测器会把我们判定为什么，以及我们把‘人的贡献’记在了哪里”。

第二，声明之后来的是“禁止”和“日期”，写下它们的一方不同。制造模型的一方在使用政策中写下了“这个问题不接受”（当事方，只写事实），分发模型的一方写下了“我们的密钥几点更换”。NO.62 的“我们没有决定的日期日历”中，NO.65 加入了“密码迁移”一行，而最先填进这一行的值不是“2027 年”，而是“12 月 9 日 09:00 UTC”——并且这项变更要求我们做事（known_hosts 一行）。对小团队来说，抗量子迁移首先不是选择算法，而是“在供应商更换密钥的那天，让我们的自动化不要停下来”。政策一侧我们不作评价——只是，使用政策中写下了“学习和讲解可以”与“开发新方法不可以”的界线这一事实，我们视为 NO.57、61 的权限表里多了一行“模型提供方禁止的问题”。

第三，标识的默认值正在向“开启”聚拢，下一个问题是“编辑之后还在吗”。把 11 月的 Mistral（API 默认关闭）和 12 月的 Google（音频、图像“所有产出”）并排来看，大公司的消费者产品一侧默认是开启，而图层分离、SVG 这类把产出再拆开编辑的功能越多，“标识是否跟随编辑历史”就越决定标签规则（第 1 部分）的实效——因为 TIDAL 的元数据判定和 Suno 的 Liner Notes，归根结底都依赖“文件里写了什么”。Google 的文章写道 C2PA 也会加在“编辑过的”图像上，而我们没有试用过，所以这是待确认的项目，不是结论。

## 我们会怎么做——经营电商、应用、AI 网红的小团队本周要做的三件事（实战）

1. 在 Lia 内容的“平台栏”表格（NO.65 实战 2）中增加“判定手段”列和“人的贡献记录”行。在披露、推荐、收益三栏旁边，写上“平台用什么判定（检测器 / 元数据 / 创作者申报）”，现在能填的值只有 TIDAL（检测器加元数据，音乐）、Suno（创作者 Liner Notes、徽章，预告中）、YouTube（标签、检测工具，无定义），三个视频平台为“需要确认”。并且，从本周开始为每一支 Lia 视频建立一行“人做了什么”的内部记录（脚本撰写、审校、剪辑、发布决定的负责人和日期）——这样 Suno 的 Liner Notes 之类的工具来到视频一侧时可以原样誊写，即使不来，也能做到不是“我们不主张完全 AI”，而是“记下了哪些是人做的”。说明栏中“AI 人设、AI 生成视频、由人审校脚本和剪辑”这句话保持不变。12 月 9 日（TIDAL 实施）在日期日历中改为“已实施”。
2. 在“我们没有决定的日期”日历的“密码迁移”行中，建立按供应商分列的“密钥更换日”列，并把 Hugging Face 12 月 9 日 09:00 UTC 作为第一个值填入。我们把 Hugging Face 用于下载模型和 Spaces——今天就确认是否有自动化（CI、脚本）通过 SSH 连接 Hub，如果有，就在更换之前加入文章中给出的新 known_hosts 行，旧行之后再删除，不用 ssh-keyscan 代替。仅使用 HTTPS、令牌路径则无事可做，这一点也写进表里。然后，主机托管、CDN、支付公司、应用商店、后端（Supabase 等）各行按 NO.65 的做法，把“有无迁移说明、日期、出处”保持为“需要确认”，但本周为每个供应商各写一行其安全公告页面的地址（不调查手法和漏洞）。政策一侧，在 NO.57 的权限表中建立“模型提供方不接受的问题”行，原样写下政策原句“开发密码攻击、其数学问题的新解法”——我们的工作（电商、应用、视频）中没有这类任务，所以标为“不适用”，应用的加密实现和既有密码代码的 bug 修复，按政策写明允许的内容处理。
3. 更换图像工具之前，用一次测试确认“标识在编辑之后是否仍在”，新建智能体之前，先写一行“用代码能不能做到”。在决定是否把 Nano Banana 3 用于 Lia 缩略图和商品图制作之前，先走一遍生成 → 图层分离 → 修改文字 → 导出，把结果文件上传到 SynthID Detector 和 C2PA 验证工具，把各步骤的文件中标识是否保留、编辑历史里写了什么，记录到 NO.64“标识设置表”的“文件层——图像（Google）”一行中（价格是媒体转述的表格，要直接打开 AI Studio 价格页面来填写）。并且，对本周列为候选的“电商咨询应答机器人”（NO.65 实战 3），不论指南好坏，按我们自己的方式写下 Anthropic 指南的第一道关卡：“把规则写下来后是否是确定性的（物流查询、库存确认、营业时间说明用代码加一次调用）”，只把不是的部分留作智能体候选，并在制定验收标准（准确率、致命错误、人工介入点）之前书面写下。运营负责人由代表决定。

## 本次没有选用的内容

The Decoder 12 月 8 日关于“Suno”的文章，以及同一天《纽约时报》援引匿名消息人士报道的“某个密码体系”的说法，是一家的传言，且按安全类文章原则不放入正文。同一天 Decoder 中 Alpöge 的 X 主张（数论问题若干）和 12 月 6 日“克雷数学研究所：黎曼猜想证明的奖金在人类理解之前暂不发放”，是当事方所属研究者的事，证据不完整，只保留标题。AI Weekly 12 月 8 日提醒中的“ARC-AGI-2 Fields 模型 24%→91%”“GitHub Copilot Fusion 位居编码智能体指数第一”“ORGWorld 18 个中 13 个智能体失败”“免费 Claude Code RCT”都仅来自一份提醒、未阅读原文，后两项对撰写本文的 AI 的制造商有利或属于当事方，所以不写。OpenAI 12 月 8 日《Scaling a coordinated response to critical vulnerabilities》的正文打不开（client_error），只保留标题——打开后将作为 NO.32、54 安全后续资料。Epoch AI 12 月 7 日 EBR-bench（通过练习来学习）、Google Pomelli 宣传视频和 Kaggle 评测过程、9to5Google 的 Antigravity“500 万用户”和 Neon AI 模式、Decoder 的“Sans AI 字体”（防抓取——NO.37 后续资料）、AI 裁员统计、Cohere Transcribe 2 只保留标题。Anthropic 新闻室 12 月 8 日“Announcements”条目看不到标题，没能打开。CNBC 已是第 5 次 client_error，没有打开。

## 这条消息中没能确认的内容

- TIDAL 的 Ircam Amplify 检测器以什么为标准判定“100%”、误判的处理流程、43%、60%、2,700 万、96%、6.5 万的统计方法，公告中都没有。12 月 9 日的实际实施及之后的变化没能确认（本文写于实施当天上午的韩国时间）。Suno 的“可验证的最低限度”的标准、验证方法、Liner Notes 的项目、发布日期，文章中都没有，8 月透明度工具的内容和慕尼黑判决原文没有打开（Decoder 的叙述）。Suno 与 YouTube、TIDAL 之间是否有协议，任何一篇文章里都没有。
- Epoch AI 调查的图像选取方法、受访者招募、“分析”和“局限”部分正文，在我们拿到的文本中是空的。没有针对音乐和视频的同类调查。
- Anthropic 使用政策的具体适用细节（应用过滤器的模型、0.006%、含 CVP、“cryptanalysis”类别、误报反馈）是 The Decoder 从更新日志中转述的，我们存档的更新日志里只看到摘要。政策对应 12 月 5 日声明的哪一句，政策没有写。因为是当事方，所以没有评价。
- Hugging Face 文章中写的“OpenSSH 10.0/10.1/10.6”的支持时间是文章的叙述，没有打开 OpenSSH 发行说明。更换是否按计划在 09:00 UTC 完成，没能确认。
- Nano Banana 3 的价格和内部 Elo 表，是 The Decoder 从 AI Studio 价格页面和 Google 资料中转述的，发布文章中既没有价格也没有基准测试。编辑后的图像的 C2PA 中“编辑历史”如何记录，因为没有试用，不知道。模型卡中“部分扩展功能依赖 Gemini 4 Hydrogen”指的是哪些功能，卡中没有写。Adobe、Figma 集成的实际提供时间没能确认。
- Anthropic 指南中的“几十到几百个”是公司的叙述，没有转述客户名称和成效数字。Hugging Face 适配器的数字是作者测量，许可证在拿到的文本中没有。Qwen4 的基准值只在图表中，所以没有转述。
- 没有任何一项是我们复现或测试过的。“我们会怎么做”的三行从本周开始，结果写在下一篇文章里。

## 延伸阅读

我们直接打开并确认了性质不同的来源。分为公司发布与官方文档、独立机构调查、媒体报道、我们之前的文章。

**公司发布与官方文档**

- [AI Music Is Banned (TIDAL，11 月 25 日)](https://tidal.com/magazine/article/ai-music-is-banned/1-99745) — 英文，自 12/9 起拒收并删除“100% AI 生成”，允许 AI 辅助，Ircam Amplify 检测加元数据，43%、2,700 万（公司数字）
- [Promoting human artistry and a healthy music ecosystem (Suno，Mikey Shulman，12 月 7 日)](https://suno.com/blog/promoting-human-artistry-and-a-healthy-music-ecosystem) — 英文，Liner Notes、Human-authored 徽章（无标准数字）、“人的努力和意图”、“一个提示词的作品需披露”
- [Anthropic Usage Policy — Do Not Develop Cryptographic Attacks (12 月 8 日生效)](https://www.anthropic.com/legal/aup) — 英文，禁止的两句、允许的内容（学习、讲解、无关的数学研究）。当事方。
- [Claude changelog — Updates to our Usage Policy and cyber safeguards for cryptanalysis (12 月 8 日)](https://claude.com/changelog) — 英文，条目摘要（我们的存档中没有比例、模型名称）。当事方。
- [Post-quantum SSH on the Hub (Hugging Face，XciD，12 月 8 日)](https://huggingface.co/blog/ssh-post-quantum) — 英文，12/9 09:00 UTC 更换主机密钥，ML-KEM-768+X25519，ML-DSA-44+Ed25519，拒绝 ssh-rsa SHA-1 和 DSA，要做的事
- [Nano Banana 3 (Google，Bea Alessio、Nicole Segaran，12 月 8 日)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — 英文，图层、SVG、8K，提供范围，“所有图像带 SynthID 和 C2PA”
- [Nano Banana 3 model card (Google DeepMind，12 月 8 日)](https://deepmind.google/models/model-cards/nano-banana-3/) — 英文，基于 3.6 Flash，部分依赖 4 Hydrogen，局限列表，知识截止
- [How Anthropic's engineers turn ideas into AI agents (claude.com，Abby Sticha，12 月 7 日)](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents) — 英文，5 个阶段 13 步，“确定性的就用代码”，验收标准，安全审查并行，影子模式，负责人。当事方。
- [Harness Adapters for All, Now! (Hugging Face，12 月 7 日)](https://huggingface.co/blog/harness-adapters-for-all) — 英文，Inkling 2 Mini 适配器 6 种，UltraTerminal，作者测量 56.2→70.8%
- [Welcome Qwen 4: Cutting-edge intelligence on-device (Hugging Face、Qwen，12 月 4 日)](https://huggingface.co/blog/qwen4) — 英文，Qwen4-35B-A3B，Apache-2.0，1M 上下文，部署路径

**独立机构调查**

- [People spot AI-generated images from recent models 54% of the time, close to chance (Epoch AI，Luke Emberson、Amreeta Das，12 月 3 日)](https://epoch.ai/data-insights/ai-image-detection-accuracy) — 英文，761 人，12 个模型，54%（90% CI 53~56），真实照片 54%，确信度 80%

**媒体报道**

- [Suno wants to label AI music by human effort but won't explain how it measures creativity (The Decoder，Jonathan Kemper，12 月 8 日)](https://the-decoder.com/suno-wants-to-label-ai-music-by-human-effort-but-wont-explain-how-it-measures-creativity/) — 英文，Suno 发布内容摘要，8 月的工具，GEMA 判决背景
- [Anthropic bans cryptanalysis with Claude as its own mathematician claims breakthroughs in number theory (The Decoder，Matthias Bastian，12 月 8 日)](https://the-decoder.com/anthropic-bans-cryptanalysis-with-claude-as-its-own-mathematician-claims-breakthroughs-in-number-theory/) — 英文，更新日志细节（0.006%、模型、CVP），Alpöge 的主张（证据不完整），NYT 匿名传言（未采用）
- [Google takes aim at Photoshop with its new Nano Banana 3 image model (The Decoder，Matthias Bastian，12 月 8 日)](https://the-decoder.com/google-takes-aim-at-photoshop-with-its-new-nano-banana-3-image-model/) — 英文，API 价格表，内部 Elo（对比 GPT-Image-2.5），集成列表
- [Google rolling out Nano Banana 3 with precise control, new Gemini app image editor (9to5Google，Abner Li，12 月 8 日)](https://9to5google.com/2026/12/08/nano-banana-3-launch/) — 英文，应用编辑器，4 张/10 张
- [Anthropic tells companies to check whether simple code will do before building an AI agent (The Decoder，Matthias Bastian，12 月 8 日)](https://the-decoder.com/anthropic-tells-companies-to-check-whether-simple-code-will-do-before-building-an-ai-agent/) — 英文，指南摘要

**我们之前的文章**

- [两家公司用同一句话写下“AI 发现的弱点”——YouTube“完全 AI”、密码声明 (AP News NO.65)](https://www.apholdings.kr/ko/news/crypto-weakness-fully-ai-music-one-part-of-one-model/)
- [不写“用 AI 制作”就会被排除出推荐——披露的四层、标识设置表 (AP News NO.64)](https://www.apholdings.kr/ko/news/ai-disclosure-reach-watermark-and-live-translate/)
- [两家公司在同一天谈到了“上限”——我们没有决定的日期日历 (AP News NO.62)](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)
- [“信任一次就结束”在三个层面上被打破——关闭句 (AP News NO.61)](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)
- [批准按钮到了智能体手里——权限的三种形态、harness 适配器 (AP News NO.57)](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/)
- [十个 token 中有七个流向开放权重模型——许可证条款栏 (AP News NO.51)](https://www.apholdings.kr/ko/news/open-weights-take-seven-in-ten-tokens/)
- [没有主持人也没有摄像机的节目正式编排播出——谁该披露 (AP News NO.49)](https://www.apholdings.kr/ko/news/no-host-ai-broadcast-and-who-must-disclose/)
- [用一行 robots.txt 声明“不得用于 AI 训练” (AP News NO.37)](https://www.apholdings.kr/ko/news/one-robots-line-against-ai-training/)
