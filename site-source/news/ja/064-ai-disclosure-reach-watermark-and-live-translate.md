---
no: 64
slug: ai-disclosure-reach-watermark-and-live-translate
date: 2026-12-04
category: インサイト
tags: AI表示 · Instagram · ウォーターマーク · C2PA · Gemini · 通訳 · AIインフルエンサー
title: 「AIで作った」と書かなければおすすめから外れる — Instagramは実物のように見えるAIコンテンツに表示がなければ新規読者へのおすすめを止め始め、MistralはテキストのウォーターマークとC2PA署名を二層に敷いて公開検出ページを開き、Googleは0.39秒で話し始め70の言語を2秒以内に通訳するGemini 4 Liveを出してすべての音声にウォーターマークを付けた
summary: 12月2日の一日に出た三つの文書 — ①Instagramの「表示のない実物のようなAIコンテンツは新規読者へのおすすめから除外、繰り返せばプロフィール全体」（公式記事は見つからず、メディア3社・Metaヘルプを突き合わせ）②Mistralのコンテンツ真正性ツール（トークン・ウォーターマーク＋C2PAメタデータ、Vibeは常時オン・APIは既定オフ、検出APIと公開検出ページ）③GoogleのGemini 4 Live・Live Translate（最初の音声まで0.39秒・70以上の言語・声2,000種・既定の音声は話者の複製・SynthID全面適用、Live Translateは100万トークン当たり3.50／21ドルで変更なし）。共通の問いは一つ — 「AIが作ったもの」という表示を誰が、どの層に、既定値として付けるのか。事実・解釈・私たちならに分けて書きました。
---

この記事はAI（Claude）とともに作成し、編集者が検収しました。利害関係を先に書きます。当社はAnthropicとOpenAIの2社の有料顧客であり、Google・Metaのモデルも試験に使っています。今回の記事の1番は私たちが**当事者**です — 私たちはAIペルソナ「リア」のInstagram・TikTokアカウントを運営しており、Instagramの表示ルールは他人事ではなく、私たちのアカウントにそのまま適用されるルールです。3番のGoogleのモデルは私たちが試験に使い、外国人向けアプリ3種とリアの英語コンテンツに翻訳・通訳が入ります。2番のMistralとは何の関係もありません。「短く」の一つ目（耐量子暗号の共同声明）と四つ目（AWSのClaudeオンプレミス）は、この記事を書いたAIの製造元であるAnthropicが当事者であるため、文書と記事に書かれた事実だけを移し、評価は一行も加えません。いずれの会社とも広告・協賛関係はありません。会社が発表した数値は「会社が発表したもの」として、メディア1社だけが報じた内容はその出所を併記しました。この記事は特定企業に対する投資意見ではありません。

11月16日のNO.49で私たちは「AIが作った放送・AIインフルエンサーは誰がどこに表示すべきか」をAI基本法の条文とともに書き、12月1日のNO.62ではEU AI法第50条の猶予が12月2日に終わり「機械が読める表示」が義務になると書きました。まさにその12月2日、プラットフォームとモデル会社の3社が同じ問いにそれぞれの答えを出しました。Instagramは「表示がなければおすすめしない」という罰則で、Mistralは「出力物の中に信号を埋め込み、ファイルには署名を付けるが、APIは既定でオフ」という設計で、Googleは「すべての音声にウォーターマークを付け、声の複製は同意を確認してから」という既定値で。三つを一つの記事にまとめた理由は同じです — 三つの文書はいずれも「AIが作ったという表示を誰が、どの層（アカウント・投稿・ファイル・トークン）に、既定値として付けるのか」に対する答えであり、私たちは三つの層すべてに足を掛けているからです。

## 1. Instagram — 「実物のような」AIコンテンツに表示がなければ新規読者へのおすすめから外れ、繰り返せばプロフィール全体が外れる（事実、メディア3社・Metaヘルプ・8月の背景）

まず出所の限界を書きます。このニュースのInstagram・Metaの**公式発表記事は見つけられませんでした**。Instagramクリエイターブログの最新記事は10月20日で、Metaニュースルームの12月1〜3日の記事4本（Threadsコミュニティ・Facebookデーティング・Muse Charm・Messenger Kids）はこの内容ではありません。そのため以下は、TechCrunch（アイシャ・マリク、12月2日）とDataconomy（アイトゥン・チェレビ、12月3日）・TechBriefly（12月3日）を直接読み、3社が一致するものだけを移し、Metaヘルプ「AIコンテンツの識別とラベル」（「1日前に更新」の表示、12月3日に直接閲覧）で定義を補ったものです。TechCrunchの画像は「Meta提供」と表記されており、Metaがメディアに資料を渡した発表のように見えますが、発表文そのものは私たちは読めていません。

3社が一致する核心は四つです。第一に、**実際の写真・映像と誤認されうるAIコンテンツにAI表示がなければ、その投稿は「新規読者へおすすめ」される資格を失います**（フォロワーには表示され、削除はされません）。第二に、**繰り返し表示をしないアカウントはプロフィール全体がおすすめ対象から外れます**。第三に、Instagramはファイルに業界標準のAI信号が入っていれば**投稿前に通知**を出し（Dataconomy・TechBrieflyはEditsアプリでも、ツール名が確認できればその名前まで表示すると書いています）、投稿やプロフィールがおすすめから外れればその事実を知らせます。第四に、表示を追加するか「誤って表示された」と審査を求めれば資格が戻ります。そして新しいラベルが一つ — **「Captured with a camera（カメラで撮影）」**。カメラで撮影し、トリミング・明るさのような最小限の編集だけを経たとInstagramが確認した写真・映像に付くラベルですが、3メディアとも「このラベルはリーチに影響せず、ラベルがないからといってAIで作ったものではない」と書いています。AIラベルも情報表示にすぎず、配信には影響がないというのがTechCrunchの文章です — **リーチを減らすのはラベルではなく「必要なラベルの不在」**、ということです。

3社が異なる箇所です。範囲 — TechCrunchは「実際の写真と誤認されうるコンテンツ」と写真中心に書き、Dataconomy・TechBrieflyは「写真のような画像・映像・実物のような音声」と三つを書いています。カメララベルの検証範囲 — TechCrunchは「カメラで撮影したと確認できる」、Dataconomyは「Instagramアプリ内のカメラで撮ったと検証できる」と狭いです。開始時点 — Dataconomy・TechBrieflyは12月2日開始、TechCrunchは投稿前通知を未来形で書いています。Facebook — TechCrunchだけが「AI creator」ラベルが「AI-generated Page」に変わり、ラベルのないページも配信が減りうると書いています。Instagramの言葉はDataconomyにだけあります — 「AIは強力なツールであり、創作過程の大きくなりつつある一部」「この変更はコンテンツが本物のように見えるとき、人々が文脈を持てるようにするためのもの」（担当者名なし）、そして「私たちの技術は間違えることがあり、見逃すことがある」。3社とも沈黙しているもの — リール・発見・フィードのどのおすすめ面なのか、繰り返しの基準回数、検出方式（C2PAという名前はどこにもなく「業界標準の信号」のみ）、AIキャラクター・バーチャルインフルエンサーの例外の有無、パロディ・明白なフィクションの例外の有無。

**「実物のような」の定義はMetaヘルプにあります**。12月3日に直接開いてみると — 「AIで作るか手を加えた写真のような画像・映像、実物のような音声」が対象で、例として実在の人物・事件・場所のAI写真・映像、**AI人物が話す実物のような映像**、二人の通話のように聞こえる音声、AIが作った歌、その場にいなかった公人を合成した実際の写真が挙がっています。例外は漫画風の風景、手描き・アニメーション・絵画、背景ぼかし・ビューティーフィルター・色補正のような些細な編集です。ラベルの種類は三つ — 投稿の「AIコンテンツ」ラベル、Meta AIで作ったものに付く目に見えるウォーターマーク、そしてAI人物が登場するアカウントに付く「AI-generated profile（Instagram）」・「AI-generated Page（Facebook）」。ヘルプは「必要なラベルなしに実物のようなAIコンテンツを共有すると不利益がありうる」とまでしか書かず、「おすすめ除外」という言葉は使っていません。広告はラベルのルールが異なると書かれています。

背景は8月31日です。Engadget（カリッサ・ベル、8月31日）とWikiTree（ソン・テソプ、9月2日）を直接読みました — Instagramはその日、任意だった「AI creator」ラベルを「**AI-generated profile（AI生成プロフィール）**」に変え、AI人物が登場するプロフィールにはこのラベルを求めました。ラベルのないアカウントはリーチが減り（Instagram広報「まもなく制限を目にする可能性がある」）、WikiTreeは「リール・発見タブでフォロワー以外にはおすすめされない」と書き、異議申し立てはアカウントステータス画面で行います。ラベルを使ったアカウントはAI人物であるという理由だけで不利益を受けず、写真補正・キャプションの推敲・グラフィックのような些細なAI利用はラベルの対象ではありません。つまり8月は**アカウント層**（AI人物のアカウントか）、12月は**投稿層**（この投稿が実物と誤認されるか）です。リアは8月のルールの対象であり、リアの映像一つひとつは12月のルールの対象です — 私たちは当事者なので、このルールが正しいかは書かず、下の「私たちなら」に適用だけを書きます。

## 2. Mistral — トークンの中にウォーターマーク、ファイルにはC2PA署名、しかしAPIは「既定でオフ」（事実、会社発表・会社の研究記事）

Mistralの12月2日の記事「Content authenticity and detection tools for generative AI transparency」（バイライン「By Mistral」）を直接読みました。設計は**独立した二つの層**です。一つの層はウォーターマーク — 「出力物そのものに直接埋め込む、目立たないが機械が検出できる信号」で、テキストの場合は生成されるトークンに統計的な信号を入れます。もう一つの層はファイル出力物のメタデータ — デジタル署名とタイムスタンプをC2PA（コンテンツ来歴・真正性連合）方式で付けます。記事はテキストのウォーターマークと「ファイル出力物」のC2PAだけを説明し、画像・音声のウォーターマークや対応ファイル形式は技術文書に委ねています（私たちは開いていません）。

**既定値が製品ごとに異なります**。消費者・業務用アプリVibeでは、OCRモデルと音声文字起こしモデルだけを除いて「Mistralとサードパーティのモデルの両方で常時オン」です。一方、**APIとStudioでは既定でオフ**で、APIはリクエストごとにパラメータで、Studioはエンタープライズ管理者がトグルでオンにします。検出は検出APIと**公開検出ページ（mistral.ai/verify）**、この二つの道があり、C2PA資格情報はサードパーティのツールでも読めます。限界も記事に書かれています — 「長いテキストほど検出が信頼できる」、見逃しと誤検出の両方があり、**「文書の一部だけをAIが書いても文書全体が表示されることがある」**。展開はSaaSは設定なしで、プライベートクラウドは「進行中」、セルフホスティングはウォーターマークの秘密鍵・署名証明書・鍵の保管を顧客が管理します。記事は「EU AI法を含め」規制対応が目的の一つだと書いていますが、第50条という条文番号はなく、検出率・誤検出率のような数字と価格もありません。

同じ日に出た研究記事「Keyrings and TextOrca」（37分の分量、後半は要約で読みました）がそのウォーターマークの動作原理です。要点だけ移すと — Keyringsは**サンプリング時点**に秘密鍵で作った乱数でトークンを選ぶウォーターマークであるため「確率分布を歪めず」（鍵のない人には通常のランダム抽出と区別がつかない）、リクエストごとに複数の鍵束の中から一つを隠して選ぶため、同じ質問を繰り返しても答えが一つに収束しない「多様性保存」が特徴です。TextOrcaはその検出器で、保守的なp値を出します。会社が書いた数字 — 256トークン長の出力で誤検出目標0.1%のとき**ウォーターマーク付きの回答の91〜95%を検出**、Qwen系の2モデルでも同じ優位、品質差は「有意でない」。すべて会社の測定であり、0.1%は目標値であって観測値ではありません。コード・重みの公開の有無とライセンスは記事では確認できませんでした（前の記事は「この夏にウォーターマークソリューションをオープンソースで出した」と書いていますが、それがこの研究なのかは書かれていません）。Google側の同じ層はSynthIDです — 3番のGemini 4 Liveの記事は「すべての音声ストリームにSynthIDウォーターマーク」と書き、11月21日のNO.53のGenie 4 APIにもSynthIDが付いていました。どちらのウォーターマークが優れているかの比較は、双方とも相対的な数値を出していないためできません。

## 3. Google Gemini 4 Live・Live Translate — 0.39秒で話し始め、2秒以内に70の言語を通訳し、既定の声は「話している人の声の複製」（事実、会社発表・モデルページ・モデルカード・メディア）

Googleブログの12月2日の記事（ボー・リー主席研究員とエヴァン・クルー、Gemini音声チーム）を直接読みました。会社が書いた数字 — **Gemini 4 Liveの最初の音声までにかかる時間0.39秒**、前作Gemini 3.8 Live（1秒以上）より「3倍以上」速い；音声エージェント評価**Tau Voice v2で79.6%**（3.8 Liveは65.1%）；**Live Translateは通訳開始が3秒以上から2秒未満に**、70以上の言語；AI StudioとLive APIに**プリセットの声2,000種以上**。翻訳品質は12の言語ペア・音声区間1,500個でGoogleが回した自動評価で、本文にスコアの数字はなくグラフだけがあります。「先回りする映像（proactive video）」 — カメラや画面を見続け、場面が変わると先に話しかける機能 — のベンチマークも「報告されたスコアの中で先頭」とだけ書いて数字がなく、競合モデルのスコアは論文・ブログから取ったと脚注にあります。使える場所 — Gemini 4 LiveはGeminiアプリ（Gemini Live）・Antigravity（音声モード）にすぐ、検索のSearch Liveに順次、開発者にはAI StudioとLive APIのプレビュー、企業向けは「近日」。Live TranslateはGoogle翻訳アプリ（Android・iOS、全世界、どのイヤホンでも）・Meet（AI契約者）・AI Studio・Live API、そして**12月10日に発売されるスマートグラスで米国と韓国が先行**。Geminiアプリには韓国を含む6地域の現地アクセントの声が追加されました。二つの文を別に書き留めておきます — 「**すべての音声ストリームにSynthIDウォーターマーク**」、そして「カスタムの声の複製はGemini APIのTier 3プロジェクトで**口頭同意の確認**の後」。

価格は公式記事になく、文書を開きました。**Live Translateモデルページ**（ai.google.devのアドレスはaistudio.google.comに302、「最終更新2026年12月」）を直接読みました — モデルコードgemini-4-live-translate、安定版、入力16,384・出力32,768トークン、**100万トークン当たり入力3.50ドル・出力21ドル**（音声1分当たりに換算すると約0.0368ドル）、無料枠あり、70以上の言語・4,900以上の言語ペア、**「既定の声は話している人の即時音声複製」**、ただし2,000のプリセットから選ぶこともでき、Voices APIで作った声は使えません。思考（thinking）・関数呼び出し・検索グラウンディング・キャッシュ・バッチには対応していません。「3.5 Live Translateプレビューからそのまま切り替えて使え、**トークン価格は変更なし**」がページの文章です。Gemini 4 Liveの価格はGemini API価格ページ（「現在：Gemini 3.5」の表示）で見つけられず、PPC Land（ルイス・リホ、12月3日）も「価格ページにまだない」と書き、The Decoder（マティアス・バスティアン、12月2日）は「音声入力3・出力12ドル、3.8 Liveと同じ」と書いています — メディア1社なのでGemini 4 Liveの値は未確定としておきます。Gemini APIの変更ログには12月4日朝までこのリリース項目がありません（最新は10月30日）。DeepMindのモデルカード「Gemini 4 Audio」（12月2日）も直接読みました — 2モデルはGemini 3 ProをベースにGemini 4 Hydrogenの拡張を載せたもの、知識基準2025年1月、ベンチマーク数値はカードになく外部評価ページへリンク、既知の限界は幻覚・遅延・トークンの過剰使用。**トークン上限が文書ごとに異なります** — モデルカードは2モデルとも入力128K・出力64K、モデルページはLive Translate 16,384・32,768（PPC Landも同じ差を書き、説明できていません）。

メディアが加えたもの二つ。The DecoderはTau Voice 2.0がArtificial Analysisのランキングであり、Gemini 4 Liveの79.6%は**4位** — 前にPhonic 1.1（87.1%）・LingX-Live-1（80.7%）・GPT-Live-1 Astra（80.4%）、後ろにGrok Voice 3.0（66.9%） — だと書いています（公式記事は評価主体を書いておらず、私たちはAAの音声ランキング表を開いていません）。またGoogleのグラフを読み、通訳の**開始**は1.83秒で最速だが**通訳が終わるまでの遅延は4.81秒で前作（4.00秒）・GPT-Realtime-Translate（4.43秒）より長い**、翻訳品質0.64対Qwen 3.8 LiveTranslate 0.66、自然さ3.08対3.23だと書いています — グラフから読んだメディア1社の数値なので手がかりとしてだけ置きます。VentureBeat（12月2日）は「ElevenLabs・OpenAIの最上位音声モデルより約3倍安い」という見出しですが、本文を読んでいないため比較基準は分かりません。

## 短く四つ（事実、会社発表・メディア）

- **耐量子暗号への移行に関する共同声明（12月2日）**（Anthropic当事者 — 事実のみ） — AnthropicのニュースページとOpenAIのニュースページに同じ記事が載り、Anthropic側を直接読みました。署名は9社 — Amazon・Anthropic・Apple・Cloudflare・Google・Meta・Microsoft・OpenAI・Oracle。内容は短いです — 米国CISAの共同指針（最近の暗号・サイバー能力の進展を理由にNISTの耐量子暗号標準へ「できるだけ早く」移行せよというもの）を支持し、組織と政府の移行を支援するというもの。期限・数字・各社の個別の約束はありません。「なぜ今か」は声明本文になく、同じ日にSNSで出回った「NSAが暗号研究の中止を要請した」といった噂は未確認のX投稿なので書きません。セキュリティ記事の原則どおり、手口・脆弱性は扱いません。
- **OpenAI Dots、Plusで全世界に拡大（12月2日）** — 公式記事を直接読みました。Dotsは9月に紹介された「アプリとウェブサイトを行き来しながら常時の責務を担う」パーソナルアシスタントエージェント（クラウドコンピュータ上で動き、メール・カレンダー・Driveに接続、ChatGPT・Slack・CarPlay・iMessage/RCSから呼び出し）。今回**Plusで全世界**、EEA・英国・スイスまで料金プラン全般に拡大、Enterpriseは既定でオンで**2027年1月13日まで無料・14日から課金**、「一時的に増やした使用量」としてPlus・Pro・Businessに含まれ（数値なし）、dotが始めたCodex・Workの作業は料金プランの上限から差し引かれます。ウォレット決済（Amex・Chase・Mastercard・Visa）は**米国のPlus・Proのみ**。別途の価格はありません。11月14日のNO.47の「ChatGPTウォレット」とNO.60「買う側のエージェント」の続報資料です。
- **OpenAI–Salesforce拡大（12月2日）** — 公式記事を直接。ChatGPTのSalesforceプラグインがベータでMarketing Cloud・Revenue Cloudのワークフローと新しいSales Cloudスキルを得て、音声で顧客データを尋ね、常時の業務をdotsに任せられるように（Slackの共有チャンネルでも）。Salesforceは全開発者・ナレッジワーカーにChatGPT Enterprise・Codexを提供し、Daybreakプログラムに参加。管理者がプラグインのアクセスと書き込み作業の許可を制御し、レコードの変更はユーザーが画面で承認。価格・座席数・GA日付なし（パートナーシップは2023年から）。NO.57「権限の形」の表の「書き込み作業スイッチ」の事例です。
- **AWS、Claudeを顧客のデータセンター内で（12月2日）**（Anthropic当事者 — 事実のみ） — TechCrunch（ジュリー・ボート、12月2日）を直接読みました。re:InventでAWSとAnthropicは、企業が自社のデータセンターでClaudeを動かせるようにすると発表し、経路はAWS AI Factories（顧客施設に置く完全管理型システム）とBedrock、チップはTrainium・NVIDIA、電力と空間は顧客が、「Nitro v7」が作業を隔離し、モデル提供元とAWSがプロンプト・出力・ファイルを見られないようにする（AWSの主張）というのが記事の内容です。「Claude Managed Agents for Amazon Bedrock」も併せて。**どのClaudeモデルか、日付、価格、引用文、公式発表リンクは記事にありません**。NO.63「短く」のOpenAI–AWS発表と同じイベントです — 両社とも私たちがお金を払っている会社であり、どちらの発表が優れているかという評価は書きません。

## 三つの文書を併せて読むと（解釈）

第一に、**「AI表示」が四つの層に分かれ、層ごとに付ける人が異なります**。アカウント層（Instagram 8月、運営者が付ける） — 投稿層（Instagram 12月、運営者が付け、プラットフォームが信号で確認） — ファイル層（C2PA署名、モデル会社が付け、サードパーティのツールが読む） — トークン・音声層（Mistral Keyrings・Google SynthID、モデル会社が埋め込み、その会社の検出器だけが読む）。NO.49で私たちは「誰が表示するか」を放送局・プラットフォーム・法律に分けましたが、今週の文書はその表に「層」の列を求めています。Instagramの罰則は運営者が付ける二つの層にだけかかり、プラットフォームがその判断に使う「業界標準の信号」は三番目の層から来ます — 私たちが編集ツールを経てその信号を消せば投稿前の通知も消え、そうなればラベルを付けるかどうかは完全に私たちの手に残ります。楽な側ではなく、危険な側です。

第二に、**既定値が製品ごとに異なり、異なる理由が書かれていません**。Mistralはアプリ（Vibe）は常時オンにしAPIはオフにしておき、Googleは音声すべてにオンにし声の複製には同意確認を掛け、Instagramの「カメラで撮影」ラベルはプラットフォームが確認できるときだけ付きます。12月2日のNO.63でGoogle検索の学習制御スイッチを見ながら「オフにする一文の価値は既定値と位置で分かれる」と書きましたが、表示スイッチも同じです。APIの既定オフは「表示しない自由」を開発者に与えると同時に、EU第50条のように「機械可読の表示」を求める側から見れば**オンにする責任を開発者に渡す**設計です。私たちはAPIで文章と翻訳を作る側なので、この既定値は私たちの設定表に書かれるべき値です。

第三に、**通訳の既定の声が「話している人の複製」になり、その複製物にはウォーターマークが付きます**。Googleの文書の二つの文（既定の音声は即時複製・すべての音声にSynthID）をリアに当てはめると — リアの韓国語台本をLive Translateで英語に回せば、成果物は「リアの声に似た、Googleのウォーターマークが入った英語音声」です。リアのルール（英語単独画面・AIペルソナの明示）に、今や「どの会社のウォーターマークが入っているか」と「声の複製に同意した人は誰か」の二行がさらに必要です。0.39秒と2秒は数字としては印象的ですが、The Decoderがグラフから読んだ「通訳完了の遅延4.81秒」が正しければ「早く話し始めて遅く終わる」という意味なので、私たちの試験では開始時間と終了時間を別々に測る必要があります。

## 私たちなら — コマース・アプリ・AIインフルエンサーを運営する小さなチームが今週やる三つのこと（実践）

1. **リアのアカウントの「表示チェックリスト」を四つの層で書き直す**。NO.49のAI表示の表とNO.62の実践3の「機械可読の表示」の列に、今週の四つの層を入れます — ①アカウント：Instagramの「AI-generated profile」ラベルがリアのプロフィールでオンになっているか今日確認し、スクリーンショットを残します（TikTokは独自のラベルルールを別途確認）。②投稿：リアの映像・画像はすべて「AI人物が話す実物のような映像」なので例外はなく、アップロードごとにAI表示をオンにします — 「投稿前の通知が出たらオンにする」ではなく**通知が出なくてもオンにする**をルールとして書きます（信号は編集中に消えうるので）。③ファイル：私たちが使う生成・編集ツールがC2PA署名を付けるか、編集・圧縮・再アップロード後にも残るかをツールごとに一行ずつ書き、分からなければ「不明」としておきます。④ウォーターマーク：どの会社のモデルで作った音声・映像か（その会社のウォーターマークが入っているという意味）をキャプションのメモ欄に書きます。おすすめから外れたという通知が来たら「ラベル追加 → 審査要請」の順で処理し、日付を書きます。私たちは当事者なので、このルールが正しいかは評価せず従います。
2. **APIで作る文章・翻訳の「表示設定表」を一枚作る**。AP Newsの翻訳版（5言語圏）・アプリの案内文・商品説明のように、私たちがモデルAPIで作る出力物ごとに「どの会社のモデル／ウォーターマークの既定値（オン・オフ・なし）／私たちがオンにしたか／C2PA署名の有無／人が読む表示の位置」の五つの欄を書きます。今確認されている値はMistral API「既定オフ・リクエストパラメータでオン」、Google Live音声「常時オン」だけで、私たちが主に使うAnthropic・OpenAIのモデルのテキストウォーターマークの有無はこの記事では確認していないので「要確認」としておきます（製造元の当事者なので断定しません）。AP News翻訳ページの「AI翻訳・ネイティブ検収前」バナーは、この表の「人が読む表示」の欄にすでにある値です。Mistralの「一部だけAIでも文書全体が表示されることがある」という文は、私たちの記事のように「AIとともに書き、編集者が検収した」文書の表示文言を決めるときに参考にします — 「AI作成」ではなく「AIとともに作成・検収」と書く理由がここにあります。
3. **Live Translateを外国人向けアプリ3種とリアで「開始・終了の二つの時計」で試験する**。外国人向けアプリの案内文10個（韓国語→英語・ベトナム語・日本語）とリアの台本30秒一つをGemini 4 Live Translate（モデルコードgemini-4-live-translate）で回し、①通訳が始まるまで②終わるまでの二つの時間を別々に測り、1分当たり0.0368ドル基準の1件当たりの費用をNO.46・52の課題当たり費用表に入れます（日付列を含む — Gemini 4 Liveの値は未確定なのでLive Translateのみ）。声は**プリセット2,000種の中から選び、既定値（話者の複製）はオフにします** — リアの声を複製するには「口頭同意」を誰が行うのかを先に決めなければなりませんが、リアはAIペルソナなのでその問いに答えがないからです。成果物にSynthIDが入っていることを1番のチェックリスト④欄に書き、12月10日のグラス発売（韓国を含む）はリアの映像の題材候補としておきます。リアの台本には「『AIで作った』と書かなければおすすめから外れる — だから私は書く」を学ぶトーンで入れますが、「短く」の一つ目・四つ目（Anthropic当事者）は台本では扱いません。

## 今回選ばなかったもの

TechCrunch（レベッカ・ベラン、12月1日の独自記事）のGray Swan「報酬ハッキング」追跡 — OpenAI・Anthropicのモデルが低く、他社のモデルが高いという結果 — は、この記事を書いたAIの製造元に有利なランキングなので本文には入れず見出しだけ置きます（原文grayswan.ai/hazards/reward-hackingは未閲覧）。OpenAIの「How we measure alignment」（12月3日）・「The demand for frontier intelligence」（12月2日）は見出しだけ見ました。TechCrunchの「OpenAI、SpaceXとの新契約後にCursor遮断を撤回」（12月2日）はNO.62「短く」（Cursor→Grok Build）の続報資料として見出しだけ書いておきます。「Perplexityがトークンを盗もうとする自律AIハッカーを捕まえた」（12月2日）はセキュリティ記事の原則（手口不記載）に従い見出しだけ。MistralのGLM-5.4ホスティング（12月2日、1.4/0.14/4.4ドル・EUエンドポイント）・Crash Dynamics・Voxtral Transcribe 3はNO.51の続報資料。Googleの「Gemini 4で作った14のプロジェクト」・CellGemma・Ask Family Link（12月1〜2日）は見出しだけ。promppyに上がった「Gemini APIが会話の途中でのシステム指示・ツール変更に対応」は原文リンクがなく変更ログにもないため未確認。Amazon ErgoのHugging Faceトレンド1位（ZDNet伝）・MiniMax-M4（X投稿）は一次出所未確認。Apple WatchのClaude音声（12月1日、当事者）は見出しだけ。**12月3日（木）のデイリー実行記録がないため、その日の草稿はありません**（遡及しません）。

## このニュースで確認できなかったこと

- Instagramの12月2日のルールの**公式発表記事を見つけられませんでした**。3メディアが一致するものだけを移し、範囲（写真のみ vs 写真・映像・音声）・カメララベルの検証範囲・開始時点はメディアごとに異なるためそのまま書きました。「おすすめ除外」の対象面（リール・発見・フィード）、繰り返しの基準、検出方式（C2PAかどうか）、AIキャラクター・パロディの例外はどこにもありません。Metaヘルプの「1日前に更新」は相対表示なので正確な更新日は分かりません。Instagramの引用文はDataconomy1社です。
- Mistralの記事には検出率・誤検出率・価格がなく、画像・音声のウォーターマークと対応ファイル形式は技術文書に委ねられており開いていません。Keyringsの91〜95%・0.1%は会社の測定であり、0.1%は目標値です。コード・重みの公開とライセンスは確認できませんでした。Mistralの検出ページが他社モデルのテキストを判定できないことは設計上当然ですが、私たちが試験したわけではありません。
- Gemini 4 Liveの**価格は未確定**です（公式記事・価格ページになし、The Decoder1社「3/12、変更なし」）。Live Translateの3.50/21ドル・「変更なし」はモデルページ直接。トークン上限はモデルカード（128K/64K）とモデルページ（16,384/32,768）で異なります。Tau Voiceの順位（4位）と通訳完了の遅延4.81秒・品質0.64・自然さ3.08はThe DecoderがAAランキング表とGoogleのグラフから読んだもので、私たちはどちらも開いていません。翻訳品質・先回りする映像のベンチマークの数字は公式記事の本文にありません。VentureBeatの「3倍安い」の比較基準は分かりません。変更ログにはこのリリースがまだありません。
- 「短く」 — 耐量子暗号の声明には期限・数字がなく、背景は書かれていません。Dotsの「一時的に増やした使用量」の数値と期間、Freeプランに含まれるかどうかはありません。Salesforceの記事には価格・GA日付がありません。AWSのオンプレミスClaudeはTechCrunch1社であり、公式発表文のリンク・モデル・日付・価格が記事にありません — Anthropic当事者なので記事外の事実を加えていません。
- いずれの文書も私たちが再現したり試験したりしたものはありません。「私たちなら」の三行は今週始め、結果は次の記事に書きます。

## 併せて読んだ記事

性格の異なる出所を直接開いて確認しました。会社発表・公式文書、メディア報道、私たちの以前の記事に分けて書きます。

**会社発表・公式文書**

- [AI content identification and labelling on Meta products（Metaヘルプ、12月3日に直接確認）](https://www.meta.com/en-gb/help/artificial-intelligence/1783222608822690/) — 英文、「実物のような」の定義・例・例外・ラベル3種類・「必要なラベルなしに共有すると不利益がありうる」
- [Content authenticity and detection tools for generative AI transparency（Mistral AI、12月2日）](https://mistral.ai/news/content-authenticity/) — 英文、トークン・ウォーターマーク＋C2PAの二層・Vibe常時オン・API/Studio既定オフ・検出API・公開検出ページ・限界の文・数字なし
- [Keyrings and TextOrca: a diversity-preserving, distortion-free watermark and a stronger detector（Mistral AI、12月2日）](https://mistral.ai/news/keyrings-textorca-watermark/) — 英文、サンプリング時点のウォーターマーク・無歪み・多様性保存・256トークン・0.1%目標・91〜95%（会社測定）
- [Introducing Gemini 4 Live and Gemini 4 Live Translate（Google、ボー・リーとエヴァン・クルー、12月2日）](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) — 英文、0.39秒・Tau Voice v2 79.6%・2秒未満・70以上の言語・声2,000種・SynthID全面・口頭同意・グラス12月10日・価格なし
- [Gemini 4 Live Translateモデルページ（Google AI Studio文書、12月更新）](https://aistudio.google.com/docs/models/gemini-4-live-translate) — 英文、3.50/21ドル・1分当たり約0.0368ドル・16,384/32,768・4,900以上の言語ペア・既定の音声は話者複製・「トークン価格変更なし」
- [Gemini 4 Audio（Live、Live Translate）モデルカード（Google DeepMind、12月2日）](https://deepmind.google/models/model-cards/gemini-4-audio) — 英文、Gemini 3 Proベース・128K/64K・知識基準2025年1月・ベンチマーク数値なし
- [Joint statement on transition to post-quantum cryptography（Anthropic、12月2日）](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) — 英文、9社署名・CISA指針支持・期限・数字なし。当事者。
- [Bringing dots to more people in ChatGPT（OpenAI、12月2日）](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) — 英文、Plus全世界・EEA/英国/スイス・Enterprise 1月13日まで無料・ウォレット決済は米国のみ
- [OpenAI and Salesforce expand their partnership（OpenAI、12月2日）](https://openai.com/index/expanding-our-salesforce-partnership/) — 英文、プラグインベータ・音声照会・dots委任・書き込み作業スイッチ・価格なし

**メディア報道**

- [Instagram cracks down on undisclosed realistic AI-generated content（TechCrunch、アイシャ・マリク、12月2日）](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/) — 英文、新規読者へのおすすめ除外・繰り返し時はプロフィール・投稿前通知・「Captured with a camera」・Facebook「AI-generated Page」・公式記事リンクなし
- [Instagram Limits Reach of Unlabeled Realistic AI Content（Dataconomy、アイトゥン・チェレビ、12月3日）](https://dataconomy.com/2026/12/03/instagram-limits-reach-of-unlabeled-realistic-ai-content/) — 英文、画像・映像・音声・12月2日開始・アプリ内カメラ検証・Instagramの声明・「間違えることがある」
- [Instagram limits reach of unlabelled AI-generated content（TechBriefly、12月3日）](https://techbriefly.com/2026/12/03/instagram-limits-reach-of-unlabelled-ai-generated-content/) — 英文、「AIで作ったという理由だけでリーチは減らない」・投稿前通知にツール名
- [Instagram will demote AI-generated influencers if they don't clearly label their account（Engadget、カリッサ・ベル、8月31日）](https://www.engadget.com/2246914/instagram-will-demote-ai-generated-influencers-if-they-dont-clearly-label-their-account/) — 英文、「AI-generated profile」ラベル・ラベルのないアカウントのリーチ縮小・異議申し立て
- [Instagram、AIインフルエンサーの「正体公開」を義務化…ラベルがなければリール・発見での露出制限（原題は韓国語）（WikiTree、ソン・テソプ、9月2日）](https://www.wikitree.co.kr/articles/1156624) — 韓国語、8月31日のルール・リール・発見での非フォロワーおすすめ除外・些細なAI利用は除外
- [Google launches real-time audio models Gemini 4 Live and Gemini 4 Live Translate（The Decoder、マティアス・バスティアン、12月2日）](https://the-decoder.com/google-launches-real-time-audio-models-gemini-4-live-and-gemini-4-live-translate/) — 英文、AA Tau-Voice 4位・グラフ数値（4.81秒・0.64・3.08）・価格3/12（1社）
- [Google's Gemini 4 Live cuts spoken reply delay to 0.39 seconds（PPC Land、ルイス・リホ、12月3日）](https://ppc.land/googles-gemini-4-live-cuts-spoken-reply-delay-to-0-39-seconds/) — 英文、Live Translate 3.50/21・Gemini 4 Live価格未掲載・トークン上限の不一致・ティア別上限
- [AWS is making Anthropic Claude available on-premises for the first time（TechCrunch、ジュリー・ボート、12月2日）](https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/) — 英文、AI Factories・Bedrock・Nitro v7・モデル・日付・価格なし。当事者。

**私たちの以前の記事**

- [「AIが送った客」がついに数字に現れる — 記録は残して学習だけオフにする（AP News NO.63）](https://www.apholdings.kr/ko/news/ai-clicks-counted-and-history-kept-training-off/)
- [「上限」を2社が同じ日に語った — EU第50条と機械可読の表示（AP News NO.62）](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)
- [エージェントが「買う側」に立った（AP News NO.60）](https://www.apholdings.kr/ko/news/agents-on-the-buying-side/)
- [承認ボタンがエージェントの手に渡った — 権限の形三つ（AP News NO.57）](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/)
- [週間AIニュース — Genie 4 APIのSynthID（AP News NO.53）](https://www.apholdings.kr/ko/news/weekly-2026-11-21/)
- [「中間の枠」Gemini 4 Neon — 課題当たり費用表（AP News NO.52）](https://www.apholdings.kr/ko/news/neon-same-score-seventeen-points-apart/)
- [ショーホストもカメラもない放送が正規編成された — 誰が表示すべきか（AP News NO.49）](https://www.apholdings.kr/ko/news/no-host-ai-broadcast-and-who-must-disclose/)
- [週間AIニュース — ChatGPTウォレット（AP News NO.47）](https://www.apholdings.kr/ko/news/weekly-2026-11-14/)
- [「毎日使うモデル」の枠ができた — 課題当たり費用で読む方法（AP News NO.46）](https://www.apholdings.kr/ko/news/hydrogen-daily-driver-price-per-task/)
