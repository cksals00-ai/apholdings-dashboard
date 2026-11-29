---
no: 60
slug: agents-on-the-buying-side
date: 2026-11-29
category: インサイト
tags: コマース · エージェント · ブラックフライデー · 決済 · MCP
title: エージェントが「買う側」に立った — ブラックフライデー131億ドルの一日にAIが連れてきた客は「68%よく」買ったとAdobeが記し、AWSはエージェントに「予算の入ったセッション」を持たせてソフトウェアを買わせ、Googleは2027年2月からエージェントがWorkspaceに入る門を二つに絞った
summary: 同じ週に出た4つの文書 — Adobeのブラックフライデー集計、Salesforceのサイバーウィーク予測、AWS Marketplaceの「エージェントが買う」発表、Google Workspaceの「エージェントはMCP・CLIのみ」規定 — はすべて「買う側」のエージェントの話ですが、数えているものが互いに異なります。「AIが連れてきた客」「AIが影響を与えた売上」「エージェントが直接払った決済」「エージェントの入口規格」の4つの列を分けて読み、コマース・アプリ・AIインフルエンサーを運営する小さなチームが今週やる3つを記しました。
---

この記事はAI(Claude)とともに作成し、編集者が検収しました。利害関係を先に記します。当社はAnthropicとOpenAIの2社の有料顧客であり、Google・Metaのモデルも試験に使っています。私たち自身が店側です — コマース(Hangul Cups)・コミュニティアプリ(CourtMate)・AIインフルエンサー(Lia)を運営しているため、1番の「AIが連れてきた客」は当社の売上の問題です。3番のGoogle Workspaceは、当社もGmail・Drive・カレンダーをAIツールに接続して使っているため当事者です。この記事に出てくるAdobe・Salesforce・AWSとは広告・協賛関係がありません。会社が発表した数値は「会社発表」として、1媒体のみで出た内容はその出典を併記しました。この記事は特定企業への投資意見ではありません。

前の2本は「売る側」でした — NO.58は店が入ってくるエージェントにまず問うべきものは「身元」だと記し、NO.59は店のエージェントの門が選好・強制・招待の3層だと記しました。今週は反対側、**買う側に立ったエージェント**の文書が4本出ました。ブラックフライデー(11月27日)の翌日にAdobeが出した集計、その前週にSalesforceが出したサイバーウィーク予測、AWSがre:Inventを前に出した「エージェントがソフトウェアを買う」という発表、そしてGoogleが開発者文書に記しておいた「2027年2月1日からエージェントはMCPサーバーかCLIのみ」という規定です。4本は同じ話のように見えますが、数えているものが異なります。その違いから記します。

## 1. ブラックフライデー — Adobeは「AIが連れてきた客」を数え、Salesforceは「AIが影響を与えた売上」を事前に数えた(事実、会社発表・媒体)

Adobeの公式文書2本を直接読みました。9月28日の予測発表文(news.adobe.com)は、11〜12月の米国オンライン売上を2,751億ドル(前年比+6.7%)、ブラックフライデーを129億ドル(+9.2%)、サイバーマンデーを151億ドル(+6.2%)、感謝祭からサイバーマンデーまでの5日間を475億ドル(+7.4%)と予測しました。この文書が「AI流入」を定義する方法がこの記事の鍵です — **「AIツールから米国小売サイトに入ってきたクリック」**であり、シーズン全体で+130%、感謝祭+159%、ブラックフライデー+95%、サイバーマンデー+88%と予測しました。根拠は「米国小売サイト訪問1兆回以上・SKU1億個・18カテゴリー」の直接オンライン取引で、消費者調査は7月に5,000人です(会社発表)。11月25日付のAdobe Digital Insights報告ページ(business.adobe.com)はまだ予測値の版で、「AI流入は8月に+127%」と調査項目「AIアシスタントの助けで買った物は返品する可能性が低い 69%」が追加されていました。

実測は11月28日(土)に出ましたが、**Adobe自身の発表文は見つけられず**、媒体2か所が同じ数字を記しました。Reuters(ジュベリア・タバッスム、ウェイロン・カニンガム、11月28日 — Yahoo FinanceとWHTCに掲載された版を直接読みました)とCMSWire(ドム・ニカストロ、11月28日)です。ブラックフライデーの米国オンライン売上は**131億ドル、前年比+11.1%**(Reutersの一つの版は「11%」)で9月の予測129億ドルを上回り、よく売れたのは電子製品・ゲーム・玩具でした(Adobeデータ、Reutersの記述)。同じ日の実店舗の来店は位置分析会社PassBy集計で−2.2%(約9億3,000万回)でした(Reutersが転載、Adobeの数値ではありません)。AI側の数字はCMSWireが詳しいです — AIチャットサービス・AIブラウザから小売サイトに入ってきたクリックがブラックフライデーに**+100%**(予測95%をやや上回る、2025年ブラックフライデーの成長率は+805%だったとのこと)、AIが連れてきた訪問の**転換率は非AI訪問(ソーシャル・有料検索)より68%高く**、2025年のその差は38%で、訪問あたり売上は+126%(2025年+74%)、滞在時間+84%、訪問あたりページ+43%、直帰−51%、カート追加+61%です。そしてCMSWire自身が記した但し書き — **AdobeはAI流入が全訪問の何%かは公開していません**。Reutersは同じ68%を「チャットボット・AIブラウザ流入が1年前より68%よく転換した」と書きました。「非AI比」(CMSWire)と「前年比」(Reuters)は異なる文です — Adobe原文を開けなかったため、どちらが正確かは確定しません。Forbes(ジョアン・バードン、11月28日)が報じた感謝祭の売上とAI流入の数値は、ほかの媒体で確認できなかったため、ここでは繰り返しません。

Salesforceは**結果ではなく予測**を11月19日に出しました(公式ページ直接)。サイバーウィーク(11月24〜30日)のグローバルオンライン売上3,570億ドル(+6%)・米国840億ドル(+6%)、そのうち**「AIとエージェントが影響を与えた」売上758億ドル = 21%**、2025年の670億ドルから+13%。小売サイトのAI発トラフィック+104%、年末トラフィックの20%は「非人間」、AIが参照したショッパーは転換可能性2倍。消費者調査では「個人エージェントが代わりに購入してくれた経験」8%、「個人エージェントにカード情報を預ける準備ができていない」73%、「ブランドのショッパーエージェントを使ってみた」39%。根拠は「ショッパー15億人・89か国」のショッピング指数に市場の仮定を混ぜた予測です(会社発表)。**「影響を与えた」の定義は2026年のページにありません** — 2025年の結果発表(12月5日、直接)には「AI推薦が注文の20%に影響」という説明があり、2026年は「売上の21%」で分母が異なります。同じ数字をInc.のあるコラム(11月26日)は「AIエージェントが760億ドルを使う」と書き換えましたが、Salesforceの文は「影響を与えた売上」であって「エージェントが買った売上」ではありません(この記事でその表現を使わない理由です)。サイバーウィークの結果はまだ出ていません。

## 2. AWS Marketplace — エージェントに「予算の入ったセッション」を与えてソフトウェアを買わせ、チェックアウトには「人の確認」を残した(事実、会社発表・媒体)

AWS公式ブログ2本(11月19日)を直接読みました。Marketplaceブログ「AWS Marketplace helps humans and agents buy, deploy, and transact」は「re:Invent 2026に合わせて出す機能群」だと記し(イベントの日付は記事にありません)、核心は**AIエージェントが選択された商品をx402プロトコルとAmazon Bedrock AgentCore決済を通じて米ドルで購入し、取引が既存のAWS請求書に合算される**ということです。開発者は「エージェントが取引する前にAgentCore決済で支出上限のガードレールを設定でき」、すべての取引はCloudTrailで監査でき、商品の発見はAgentCore GatewayのMarketplaceコネクタで自動化されます。売る側はMarketplaceに登録し「AWS Marketplace x402 SDK」を組み込む必要があります。同じ記事の「エージェントモード」はチェックアウトエージェント・トラストエージェント(セキュリティ審査、Drata・Vantaと協業)・デプロイエージェントの3つを加えましたが、ここには**「購入が完了する前に人の確認が必要だ」**と記されています。購買ポリシーは金額基準・商品種類別に作り、承認者と順序を決められ、承認者はAWSアカウントなしにメールのワンタイムコードで承認します(Coupa・SAP Ariba連携に言及)。「エクスプレスチェックアウト」はこの日から米国でAWSアカウントなしにメール・ソーシャルログインとクレジットカードで一部ソフトウェアを買えます。顧客数・取引数のような数字はなく、引用された数字はGartnerの「購買サイクル7〜10か月」「発行ライセンスの最大25%が未使用」だけです。

技術ブログ「Enable AI agents to pay for AWS Marketplace x402 products with Amazon Bedrock AgentCore payments」が**権限の形**を記しました。AgentCore決済は8月に正式リリースされ、x402・MPP方式の有料API・MCPサーバー・ウェブコンテンツの決済に対応しており、今回「AWS Billing」が決済手段として加わりました — 「ステーブルコインのウォレットもAPIキーもなしに」ドルで払います。流れはこうです(会社文書)。開発者が課題ごとに**支出上限の付いた決済セッション**を作り、セッションIDだけをエージェントに渡す → 販売者APIがHTTP 402と署名付き見積もりを返す → エージェントが決済を要求するとセッション予算の範囲内でのみ承認トークンが出て(約5分有効)、**予算が尽きれば呼び出しは失敗し、課金はない** → 承認販売者リストはAgentCoreポリシーで、買える商品の範囲はPrivate Marketplaceで絞る。リリース時点ではx402の「exact」方式(リクエストあたり固定価格)のみ対応し、販売者ごとの初回購入が契約を作り、以降の使用量は毎月AWS請求書に非同期で載ります。例示コードの既定値はセッション予算0.05ドル・リクエストあたり0.02ドルです。2本を並べると**読み取れる隙間が一つあります** — エージェントモードのチェックアウトは「人の確認が必要」で、x402セッション経路は「予算の範囲内で自律」ですが、自律経路にも購入1件ごとの人の確認があるかはどちらの記事にもありません。正式リリースかプレビューか、どのリージョンかも記されていません。

媒体はこの隙間を別の言葉で呼びました。Fortune(ウェン・シャオ、11月19日の独占、直接)は「人の承認を待たずに購入を**事前承認(pre-authorize)**するエージェント」と書きましたが、この言葉はFortuneの表現でAWSの記事にはありません。AWS Marketplace担当バイスプレジデントのマット・ヤンチシンの言葉は — 「会社がエージェントに特定の商品を買う予算を与え、どの購入を人に回すかの規則を決める」、「ある商品群はエージェントが100%独立して買っても構わないならそうさせよう」、ガードレールは買う側が決める。記事の統計はG2の6月の調査(B2B購買者の39%が「ベンダー選定後のITセキュリティ審査」を最大の遅延に挙げた)で、AWSの数字ではありません。Constellation Research(ラリー・ディグナン、11月19日、直接)はヤンチシンへのインタビューで**「エージェントモードの購入者は6〜7%で転換する」**(AWS幹部の発言、公式記事にはなし)と、トラストエージェントが「ベンダー1,000社以上・約3万5,000件のうち4,500件のリスティング」を扱う(Constellationの記述)と記しました — どちらも1媒体のみです。

## 3. Google Workspace — 2027年2月1日から「エージェントはMCPサーバーかCLIのみ」、1日5,000件、専用OAuthクライアント(事実、会社文書・媒体)

Help Net Security(アナマリヤ・ポゴレレツ、11月26日)の「GoogleがWorkspace AIエージェントにMCPまたはCLIアクセスを義務化」という記事を読み、Googleの開発者文書3ページを直接開きました。文書のティア表に日付と文があります — **2027年2月1日：「Google Workspaceデータにアクセスする AIエージェントまたは類似のアクセスツールは、Google Workspace MCPサーバーまたはGoogle Workspace CLIを使用しなければならない」**、同日「Workspace AI Tools Addendum」発効。**2027年4月1日：課金・クォータの執行**、Gmail・カレンダー・DriveのScaledティアのMCP使用は最初のリクエストから課金。ティアは2つです — Standardは無料で「プロジェクトあたり・製品あたり1日5,000件」まで、超えるとクォータの窓が開くまでスロットル。Scaledは請求先アカウントの接続。Googleは「アクティブな開発者の1%未満だけがStandardを超えるだろう」と記しました。この規定が前提とするのは5月1日のWorkspace更新ブログ(直接)の「すべてのエージェントツールに標準化されたティアモデルを導入する」という予告ですが、その記事には2月の義務化はなく、「管理者は今のところ対応不要で、APIアクセスは管理コンソールのセキュリティ > API Controlsで管理する」とだけ記されています。セキュリティ設定文書(11月26日更新、直接)の前提条件は2つ — 「AIベースのエージェント用」と表示した**専用OAuthクライアントID**、そして**「プロンプトと応答で悪意ある内容・プロンプトインジェクションをスクリーニングしなければならない」**という義務(GoogleのModel Armorまたは文書化した自前の解決策)。

Help Net Securityがさらに記したこと — 一般のアプリケーションは既存のREST APIを引き続き使える、最小権限のスコープ、機微な操作の前のユーザー確認、管理者による監査・取り消し、期限付き承認(予定)、元のWorkspaceデータの恒久保存・学習利用の禁止、30日保存要件 — は、私たちが読んだGoogle文書3ページではその文のままには確認できず、記事はこれを「Workspace AI Tools Addendum」に帰属させました。その付属規約(workspace.google.com/terms/ai-tools)は開いていません。「RESTで直接呼び出すエージェントは2月1日からStandardクォータに制限」という文と「監査などの検証を要求しうる」という文は文書後半の要約で見たものなので、但し書きとして置きます。規定に違反するとどうなるかは — クォータのスロットルと課金以外に、アカウント停止のような制裁はどの文書にもありません。

## 短く2つ(事実、媒体・会社データ)

- **「ウォレットを握ったエージェント、責任は誰が」** — Fortuneの論評(シュロミット・ワグマン、ハーバード・ケネディスクールのフェロー・Integria AI創業者、11月21日、直接)は、ChatGPT Wallet(NO.47)のように人が購入1件ごとに承認する構造でも、エージェントが誤った判断をしたときの責任配分が空白だと記し、義務規定・責任配分・「忠実義務」を提案しました。数字は仮想の「旅行予算5,000ドル」だけで、論評です。NO.59で英国の銀行5行が「責任の所在の規則がない」という理由でエージェントを止めたと報じられたその空欄を、買う側から見た記事です。
- **Ramp AI指数** — ramp.com/data(直接)のカードは「10月基準の米国企業のAI導入率56.8%、前月比+1.0%p」です(Ramp顧客の決済データ、テック偏向の但し書きはNO.43・47と同じ)。11月11日付の11月版の記事は今回開いていません。

## 4つの文書を一緒に読むと(解釈)

第一に、**「AIが連れてきた客」「AIが影響を与えた売上」「エージェントが払った決済」は3つの列です**。Adobeの68%・100%・126%はすべて「AIツールから来たクリック」の後に人がした行動で、そのクリックが全体の何%かは非公開です。Salesforceの758億ドルは「影響」で、定義は記されていません。エージェントが直接お金を払ったのはこの中でAWSのx402セッションだけで、そこにはまだ数字がありません。NO.21で「数字を比較する前に数え方から」と記しましたが、今週の3つは数え方が違うだけでなく**数える事象そのものが異なります** — クリック・影響・決済。Inc.のコラムが「影響」を「エージェントが使ったお金」と書き換えたように、この列が混ざると「エージェントコマース760億ドル」のような文になります。私たちの見るところ、Adobeの数字で最も役に立つ部分は68%ではなく「AI流入は非AI(ソーシャル・有料検索)より長く留まり、カートに入れ、買う」という**行動の形**であり、それもReutersとCMSWireが68%の比較基準を異なって記しているので、Adobeの原文が開けたら見直す必要があります。

第二に、**買う側エージェントの権限にも「形」が3つあります — セッション予算・承認販売者・人の確認**。NO.57で売る側(コードリポジトリ)の承認ファイルが「観察モードから、自動マージは警告」と記されていたとすれば、AWSは買う側に同じものを記しました — 予算の入ったセッション(上限)、承認販売者リスト(範囲)、そしてチェックアウトでの人の確認(停止)。3つのうち「停止」が自律経路にもあるかについて文書が空白であることが、今週最も重要な空欄です。MetaのMuse(NO.59)は「購入前に承認を求める」と会社が記し、ChatGPT Wallet(NO.47)は「1件ごとに人の承認」で、AWSは「商品群によっては100%自律でも構わないなら」と幹部が言いました。消費者向けエージェントは停止を既定に、企業調達エージェントは上限を既定に進んでいる途中です — Salesforce調査の「カード情報を預ける準備ができていない73%」が、その違いの消費者側の数字です。

第三に、**プラットフォームがエージェントの入口を規格で絞り始めました**。NO.58で通信3社とNaverはエージェントの電話を「切り」、NO.59でCloudflareは「招待」の層を作りました。Googleは第三の方式です — 切りも招待もせず、**入口を2つ(MCPサーバー・CLI)に定め、入口ごとに専用の身分証(エージェント用OAuthクライアント)と1日5,000件という上限、そして「入ってくる言葉と出ていく言葉をスクリーニングせよ」という義務を付けました**。NO.58で「店がまず問うべきは身元」と記しましたが、Googleはその問いをプラットフォーム規格にした最初の事例です。これは私たちに二つの方向で届きます。私たちがWorkspaceにAIツールをつないで使う「買う側」としては、2027年2月までにそのツールがどの入口から入るかを確認することであり、私たちが店としてエージェントを受け入れるときは「入口2つ・専用の身分証・1日の上限・スクリーニング」が真似する価値のある規格の形です。規定に違反したときの結果が「スロットルと課金」だけであることも記しておく価値があります — 制裁ではなく料金表で入口を絞る方式です。

## 私たちなら — コマース・アプリ・AIインフルエンサーを運営する小さなチームが今週やる3つ(実践)

1. **Hangul Cupsの流入分析に「AI参照」の列を一つ作る**。Adobeが数えたのは「AIツールから来たクリック」なので、私たちも同じものを数えられます — 参照元(referrer)がchatgpt.com・perplexity.ai・gemini.google.com・copilot.microsoft.com・claude.aiのようなAIサービスである訪問を別にまとめ、11月27日〜30日の4日間の訪問数・カート追加・購入を非AI流入(ソーシャル・検索)と並べて記します。標本が数十件なら「標本が小さい」と記し、比率は書きません。0件なら0件と記します — それも数字です。NO.42の「検索から来ていた客」の表と同じシートに列だけ加え、1か月後にAdobeのシーズン決算(1月)と形を比較します。
2. **私たちが「買う側」であるときの規則1枚 — セッション予算・承認販売者・人の確認**。私たちもAPIクレジット・SaaS・外注を買います。AWS文書の形を借りて3行を書きます — ①エージェント(または自動決済)に許す上限は課題あたりいくらか ②事前に承認した販売者リストは何か ③どの品目は金額にかかわらず人が確認するか。NO.57の権限表(読み取り/書き込み/実行)に「決済」の行を追加し、今はすべての決済が「人の確認」の欄にあるという事実をそのまま記します。自律決済を開くときはAWSの例のようにごく小さな上限(リクエストあたり数十ウォン単位)からで、最初の月の失敗件数(予算超過で止まった回数)を記録します — 止まった回数が0なら、上限が高すぎるか使っていないかです。
3. **WorkspaceにつながったAIツールの「入口リスト」を作る**。私たちのGmail・Drive・カレンダーに接続されたAIツールをすべて書き出し(管理コンソールのセキュリティ > API Controlsで確認)、各ツールがWorkspace MCPサーバー・CLI・直接RESTのどの入口から入るかを供給元に一行で尋ねます。2027年2月1日までに回答のないツールはその時点で切る候補として印を付けます。このリストはそのままNO.54の「入ってくるエージェント名簿」になります — Googleが要求する「専用OAuthクライアント・1日の上限・スクリーニング」の3欄を私たちの名簿の列として使えば、後でCourtMate・Hangul Cupsがエージェントを受け入れるときに同じ表を裏返して使えます。Liaの台本には「ブラックフライデーにAIが連れてきた客がよりよく買ったという数字が出たが、その客が全体の何%かは誰も書かなかった」を学ぶトーンで、数値はreportedとしてのみ入れます。

## 今回選ばなかったもの

OpenAIのニュースルームは11月24日の科学記事2本(GPT-6のタンパク質設計・Astraの系外惑星探索)以降新しい記事がなく、Anthropicのニュースルームは11月20日以降ありません。GoogleブログのGemini 4 Neon・Hydrogen「ビルダー事例」の記事とCanvas・フォトの案内は会社の広報なので見出しだけ見ました。FortuneのGoDaddy論評(「エージェントの身元にはネームサービスが必要」、11月19日)とAT&T COOの「エージェントがトラフィックをアップロード側に変える」(11月17日、OpenVault第2四半期の世帯アップロード+19.2%)はNO.58「身元」とインフラの後続資料として置きます。Help Net Securityのセキュリティ記事6本(SailPoint 2027展望・CREST・Norton–Claude・ARTEXなど)はセキュリティ原則どおり見出しだけ見て、Reutersの「スイス政府、AIエージェントが関与した攻撃5件」(11月26日)も見出しだけです(reuters.comは開けません)。Techzineの「公開コードがAIベンチマークを歪めうる」(エージェントが公開コードでより良い成績)は原論文が開ければNO.52・59のスコア表の後続資料です。SAP人員削減報道(内部者の伝聞)・NVIDIAチップ密輸報道・カナダのコンピュートファンド・Next.inkのCPU推論試験(Olala)・Signalのエージェント読み取り遮断(NO.53後続資料)は本文を開いていません。Salesforceのサイバーウィーク結果とAdobeのサイバーマンデー集計は12月1〜2日に出れば後続として記します。

## このニュースで確認できなかったこと

- Adobeのブラックフライデー2026実測発表文の原文は見つけられませんでした。131億ドル・+11.1%・AI流入+100%・転換68%はReutersとCMSWireの2媒体がAdobeデータとして伝えたもので、**68%の比較基準(非AI比か前年比か)は2媒体が異なって記しており、確定しません**。AI流入が全訪問の何%かはAdobeが公開していません。Forbesが報じた感謝祭の数値はほかの出典で確認できなかったため、本文から外しました。Adobeの「AIの助けで買った物の返品可能性」調査は11月25日のページ(69%)とCMSWire(「約3分の1低い」、11月の1,000人調査)で数字・標本が異なり、どちらも本文の根拠には使いませんでした。
- Salesforceの758億ドル・21%は予測で、「影響を与えた」の定義がありません。2025年の「注文の20%」と2026年の「売上の21%」は分母が異なります。サイバーウィークの結果はまだありません。
- AWS発表の正式リリースか否か・リージョン・re:Inventの日付は公式記事2本にありません。x402の自律経路に購入1件ごとの人の確認があるかもありません。「事前承認」はFortuneの表現で、「転換6〜7%」「ベンダー1,000社・4,500リスティング」はConstellation 1媒体のみです。G2の39%・Gartnerの7〜10か月はそれぞれその機関の数字で、原資料は開いていません。
- Googleの「一般アプリはREST継続可能」「30日保存」「機微な操作の前のユーザー確認」はHelp Net Securityの記述で、私たちが読んだGoogle文書3ページでは同じ文を見つけられませんでした。Workspace AI Tools Addendumの本文と、Help Netが引用したGoogle Cloudブログの記事は開いていません。「REST直接呼び出しはStandardクォータに制限」「監査要求の可能性」は文書の要約部で見たものです。
- どの会社の数字も私たちが再現したものはありません。「私たちなら」の3行は今週始め、結果は次の記事に記します。

## 一緒に読んだ記事

性格の異なる出典を直接開いて確認しました。会社発表・公式文書、媒体報道、私たちの以前の記事に分けて記します。

**[会社発表・公式文書]**

- [Adobe: U.S. Holiday Shopping Season to Hit Record $275.1 Billion Online, Rising 6.7% YoY](https://news.adobe.com/news/2026/09/adobe-us-holiday-shopping-season-to-hit-record) (Adobe、9月28日) — 英文、シーズン・ブラックフライデー・サイバーマンデー予測、「AIツールから来たクリック」の定義と+130%/+95%予測、根拠(1兆回訪問・1億SKU)
- [2026 Holiday Shopping Trends, Statistics & Actuals](https://business.adobe.com/resources/holiday-shopping-report.html) (Adobe Digital Insights、11月25日版) — 英文、8月のAI流入+127%、調査69%、まだ予測値の版
- [Salesforce Data: Record Cyber Week Expected to Deliver $75.8B in AI-Driven Sales](https://www.salesforce.com/news/stories/cyber-week-ai-sales-2026/) (Salesforce、11月19日) — 英文、3,570億・758億(21%)・+104%・調査8%/73%/39%・根拠15億ショッパー
- [Salesforce Data: AI and Agents Propel Cyber Week to Record $336.6B in Global Spend](https://www.salesforce.com/news/press-releases/2025/12/05/cyber-week-ai-agents-sales/) (Salesforce、2025年12月5日) — 英文、2025年実測3,366億・670億・「注文の20%」(比較用)
- [AWS Marketplace helps humans and agents buy, deploy, and transact](https://aws.amazon.com/blogs/awsmarketplace/aws-marketplace-helps-humans-and-agents-buy-deploy-and-transact/) (AWS、11月19日) — 英文、x402・AgentCore決済・AWS請求書・支出上限ガードレール・エージェントモード「人の確認が必要」・承認ポリシー・エクスプレスチェックアウト
- [Enable AI agents to pay for AWS Marketplace x402 products with Amazon Bedrock AgentCore payments](https://aws.amazon.com/blogs/machine-learning/enable-ai-agents-to-pay-for-aws-marketplace-x402-products-with-amazon-bedrock-agentcore-payments/) (AWS、11月19日) — 英文、決済セッション・支出上限・予算枯渇時の失敗・トークン約5分・承認販売者・Private Marketplace・exact方式
- [Google Workspace standardized tiering model for agent tools and APIs](https://developers.google.com/workspace/guides/quota-usage-tiers) (Google Developers) — 英文、2027-02-01「MCPサーバーまたはCLI」の文・Addendum・2027-04-01課金・Standard 1日5,000件・「1%未満」
- [Agent tools and security updates for Workspace developers](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html) (Google Workspace Updates、5月1日) — 英文、「標準化されたティアモデル」予告・管理者の対応不要・API Controls
- [Configure security for Google Workspace MCP servers](https://developers.google.com/workspace/guides/configure-mcp-security) (Google Developers、11月26日更新) — 英文、「AIベースのエージェント用」OAuthクライアント・プロンプトインジェクションのスクリーニング義務・Model Armor
- [Ramp Economics Lab — データページ](https://ramp.com/data) (Ramp) — 英文、10月基準のAI導入率56.8%・+1.0%pカード

**[媒体報道]**

- [US Black Friday online spend rises 11% to a new high of $13.1 billion](https://whtc.com/2026/11/28/black-friday-online-shopping-rises-to-13-1-billion-in-the-us-adobe-analytics-data-shows/) (Reuters、WHTC掲載版、11月28日) — 英文、131億・予測を上回る・「1年前より68%よく転換」・PassBy −2.2%・サイバーマンデー151億
- [US Black Friday online spend rises 11% to a new high of $13.1 billion](https://finance.yahoo.com/markets/articles/black-friday-online-shopping-rises-140859722.html) (Reuters、Yahoo Finance掲載版、11月28日) — 英文、+11.1%・BNPLサイバーマンデー10.9億予測
- [Adobe Black Friday Data Shows Chatbot Shoppers Outbuy Everyone Else](https://www.cmswire.com/digital-experience/who-won-black-friday-conversions-ai-in-a-landslide/) (CMSWire、11月28日) — 英文、AI流入+100%・「非AI比68%」・訪問あたり売上+126%・カート+61%・「AI比率は非公開」
- [Black Friday Isn't Dead, But Definitely Different As AI And Online Grow](https://www.forbes.com/sites/joanverdon/2026/11/28/black-friday-isnt-dead-but-definitely-different-as-ai-and-online-grow/) (Forbes、11月28日) — 英文、感謝祭の数値(ほかで未確認、本文では不使用)
- [Exclusive: AWS Marketplace head on letting AI agents shop for software](https://fortune.com/2026/11/19/aws-marketplace-rolls-out-ai-agents-to-shop-for-software-autonomously/) (Fortune、11月19日) — 英文、ヤンチシン発言・「事前承認」(媒体の表現)・G2 39%
- [AWS Marketplace adds bevy of agentic commerce agents, removes approval friction for purchases](https://www.constellationr.com/insights/news/aws-marketplace-adds-bevy-agentic-commerce-agents-removes-approval-friction-purchases) (Constellation Research、11月19日) — 英文、「転換6〜7%」・ベンダー1,000社・4,500リスティング(1媒体のみ)
- [Google mandates MCP or CLI access for Workspace AI agents starting February 2027](https://www.helpnetsecurity.com/2026/11/26/google-ai-agent-security-requirements/) (Help Net Security、11月26日) — 英文、一般アプリのREST維持・専用OAuth・30日保存(記事の記述)
- [Your AI agent has a wallet. Who answers for its decisions?](https://www.fortune.com/2026/11/21/chatgpt-wallet-ai-agents-payments-liability-mandates/) (Fortune論評、11月21日) — 英文、責任配分・「忠実義務」の提案
- [AI Agents Could Spend $76 Billion This Cyber Week. They Can't See Your Brand.](https://www.inc.com/michael-tasner/ai-agents-76-billion-black-friday-brand-visibility/91443182) (Inc.コラム、11月26日) — 英文、「影響」を「エージェント支出」と書き換えた事例(反例として引用)

**[私たちの以前の記事]**

- [週間AIニュース — Metaのエージェントは英国の店15か所の名前を発表文に記して入り、店のエージェントの門は3層である](https://www.apholdings.kr/ko/news/weekly-2026-11-28/) (AP News NO.59)
- [門を閉ざしていた店が交渉のテーブルに着き、通信3社とNaverはエージェントの電話を切った — まず問うべきは「身元」](https://www.apholdings.kr/ko/news/agent-door-talks-and-hung-up-calls/) (AP News NO.58)
- [承認ボタンがエージェントの手に渡った — 権限の形3つ](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/) (AP News NO.57)
- [エージェントが決済ボタンの前まで来た — 店が決めるべきは門の種類4つのうち1つだ](https://www.apholdings.kr/ko/news/agent-doors-checkout-and-handback/) (AP News NO.55)
- [エージェントは4つに1つがすでに運用中なのに — 名簿と事故日誌、2枚が先だ](https://www.apholdings.kr/ko/news/agent-roster-and-incident-log/) (AP News NO.54)
- [週間AIニュース — Googleは5日間でモデル3つと検索を変え、OpenAIはエージェントにウォレットを握らせ、Unitedは「客のエージェント」を門の外に立たせた](https://www.apholdings.kr/ko/news/weekly-2026-11-14/) (AP News NO.47)
- [客は自分のエージェントを連れてこられない — Amazon・Airbnb・Ramp](https://www.apholdings.kr/ko/news/every-platform-builds-its-own-agent/) (AP News NO.43)
- [検索から来ていた客が減っている](https://www.apholdings.kr/ko/news/when-search-visitors-stop-coming/) (AP News NO.42)
- [数字を比較する前に数え方から](https://www.apholdings.kr/ko/news/count-before-you-compare/) (AP News NO.21)
