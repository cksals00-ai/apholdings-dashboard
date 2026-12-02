---
no: 63
slug: ai-clicks-counted-and-history-kept-training-off
date: 2026-12-02
category: インサイト
tags: SearchConsole · AI検索 · データ学習 · Siri · ニュース引用 · コマース
title: 「AIが送ってきた客」がついに数字で見える — GoogleはSearch ConsoleにAI Overviews・AI Modeのクリックとクリック率を入れ、同じ日に「検索履歴は残してAI学習だけ切る」スイッチを出し、AppleはSiri AIの回答に出典リンクを付けて朝鮮日報を含むメディア20社余りと商業契約を結んだ
summary: 11月30日と12月1日の2日間の3つの知らせ — ①Google Search ConsoleがAI Overviews・AI Modeから来たクリック・表示回数・クリック率をサイトの持ち主に見せ始め(6月は表示回数のみ)、YouTube・Instagram・TikTok・Xのチャンネルも同じレポートを受け取る ②Googleが「検索履歴はオンにしたまま生成AIの学習だけ拒否する」設定を出した — 7月は履歴を丸ごと切るしかなかった ③AppleがSiri AIの回答に出典リンクを付け、AP・BBC・朝鮮日報などと商業パートナーシップを結んだ(金額非公開)。事実・解釈・私たちならに分けて書きました。
---

この記事はAI(Claude)とともに作成し、編集者が検収しました。利害関係を先に記します。当社はAnthropicとOpenAIの2社の有料顧客であり、Google・Metaのモデルも試験に使っています。今回の記事の1番と2番は、当社が**受ける側**です — 当社はSearch Consoleを使うサイトの持ち主であり、Google検索のユーザーです。3番のAppleは当社のアプリが載っているApp Storeの運営会社であり、契約メディアのいずれとも関係はありません。「短く」の2つ目(Amazon Ergo)は、会社が書いた比較表にこの記事を書いたAIの製造元のモデル(Claude Opus 5.5)が比較対象として入っており、3つ目(英国AIセキュリティ研究所の書簡)はAnthropicが当事者として何度も言及されます — この2項目では文書に書かれた数字と文章だけを移し、どのモデルが優れているとか書簡の判断が正しいといった評価は一行も加えません。「短く」の1つ目のOpenAI–AWSは、当社がお金を払っている会社の発表です。いずれの会社とも広告・協賛の関係はありません。会社が発表した数値は「会社が発表したもの」として、メディア1社のみで出た内容はその出典を併記しました。この記事は特定企業に対する投資意見ではありません。

この2か月間、私たちは「AIが連れてきた客」を他人の数字でしか見ていませんでした。11月8日のNO.42のZiff Davisは「AI引用はクリックの10倍」と会社の決算発表で語り、11月29日のNO.60のAdobeは「AIが連れてきた客は68%よく買う」と書きましたが、比較基準はメディアごとに違いました。どちらも当社サイトの数字ではありませんでした。今週Googleはサイトの持ち主にその列を直接埋め始め、同じ日にユーザーには「履歴は残して学習だけ切る」スイッチを1つ出し、AppleはAI回答の出典となるメディアにお金を払い始めました。3つを1つの記事にまとめた理由は同じです — 3つの文書はいずれも「AIと人の間を行き来するもの(クリック・履歴・リンク)を誰が数え、誰が切り、誰がお金を払うのか」への答えだからです。

## 1. Google Search Console — AI Overviews・AI Modeから来たクリックとクリック率がサイトの持ち主に見え始めた (事実、会社発表のタイトル・メディア・業界ブログ)

まず出典の限界を記します。Google Search Centralブログの12月の記事「Deeper insights into your Search generative AI and property group performance in Search Console」は、タイトルとアドレスは確認しましたが、当社のツールで3回開いても本文が出てきませんでした。そのため以下の内容は、この記事を報じたThe Decoder(マティアス・バスティアン、12月1日)と、同じ日に出た業界ブログ2本(Promptwatchのネイサン・ネチアイ、Refiner Agencyのアレックス・ロフォード)を直接読み、3か所が一致するものだけを移したものです。3か所が異なる箇所はそのように記します。

3か所が一致する核心は4つです。第一に、Search Consoleの「Search generative AI」パフォーマンスレポートに**クリックと平均クリック率(CTR)**が表示回数の隣に付きました — 対象は検索のAI機能(AI Overviews・AI Mode)で、ページ・国・デバイス・日付別に見られます。6月3日に初めて出たこのレポートは**表示回数のみ**を見せており(2つのブログが同じ日付を記載、8月31日に全世界適用)、AIから来たクリックは全体のパフォーマンスレポートに混ざっていて別に切り出せませんでした。Refinerが6月の公式記事から移した文のとおりAIデータは「全体のパフォーマンスレポートに含まれる」ので、新しい数字は全体から切り分けて見せるものであって、足されるものではありません。第二に、Insightsレポートに**似たAI検索クエリをまとめたカード**ができます — 上位・上昇・下降グループとグループ別の表示回数、そしてそのグループで当社サイトのリンクが占める割合を**5区間**で見せます(Decoderは「five tiers」、Promptwatchは0–20%から20%ポイント刻みの5区間、Refinerは「5マスのメーター」)。個別のクエリは見せません — AI検索クエリは長く個人的なので「プライバシー基準を守りながら個別クエリを公開することはできない」というのがPromptwatchが移したGoogleの言葉です。第三に、YouTube・Instagram・TikTok・Xの**認証済みチャンネル(プラットフォームプロパティ)**も同じAIパフォーマンスレポートを受け取ります — プラットフォームプロパティ自体は7月に全員に開放されました(Refinerは7月29日)。第四に、関連するウェブサイト・ソーシャルアカウント・動画チャンネルを自動でまとめる**プロパティグループ**ができ、検索・Discover・Googleニュースのトラフィックとチャンネル別のAIパフォーマンスを1画面で見せます。Promptwatchは「関連する認証済みプロパティが2つ以上あり、そのうち1つがプラットフォームプロパティなら自動生成され、持ち主はまとめ方を選べない」と書きました(1社)。

3か所が異なる箇所です。Discover — DecoderとPromptwatchはDiscoverの生成AIレポートにもクリックが付くと書き、RefinerはDiscoverをウェブ結果の一分類としてのみ書きました。配布 — Decoderはクエリグループが「全世界の選ばれたサイトとチャンネルに段階的に」、Promptwatchはクリックが先でクエリグループと表示割合は「数週間にわたって」、Refinerは「時間がかかる可能性がある」です。ベータ — Promptwatchだけがクエリグループのカードに「Beta」表示があると書きました。最小表示回数 — Promptwatchだけが「100回以上のグループにのみ割合を表示」を他メディアを引用して書きました。発表経路 — PromptwatchはSearch Centralの記事を、RefinerはGoogleのLinkedIn投稿と例示サイトのスクリーンショットを出典として書きました。数字 — Googleが例として挙げた架空サイトの上位ページが3か月間でAI表示回数241,682・クリック5,843・クリック率2.4%だったこと(Refinerがスクリーンショットから移したもの、例示データ)、そして「毎日AI表示があるサイトの50%はAI機能のクリック率が検索全体より高い」という文(PromptwatchがGoogleの言葉として移したもの)がありますが、後者の50%は原文を読めていない1か所の伝聞なので事実としては使いません。順位(position) — 1つのAI Overviewの中のすべてのリンクが同じ順位を受け取るというのは、Refinerが他メディアを通じてGoogle社員の発言として移したもの(一系統)なので手がかりとしてのみ置きます。当社が直接見たのはSearch Centralブログの記事一覧(12月の記事2本・11月の記事3本・6月の記事)だけであり、当社サイトのSearch Consoleにこのレポートが出ているかは、この記事を書いている時点でまだ開いていません。

## 2. Google「検索履歴は残してAI学習だけ切る」 — 7月は履歴を丸ごと切るしかなく、5か月後にスイッチが別にできた (事実、会社発表・会社ヘルプ・メディア)

Googleブログの11月30日の記事「We're rolling out a new model training control for Search Services History」を直接読みました。署名はありません。内容は短いです — 「Search Services Historyをオンにしたまま、検索サービス(Google検索・マップ・ショッピングを含む)での**今後の活動**が生成AIモデルの学習に使われないよう拒否できる」新しい設定が「数か月にわたって全世界に」配布されます。設定の正式名称、デフォルト値(オン/オフ)、すでに学習に使われたデータの扱い、数字は記事にありません。管理はMy ActivityのSearch Services History設定ページで行うと書かれています。

TechCrunch(サラ・ペレス、11月30日)はこれを「撤回(backtracks)」と書きました。記事が整理した経緯はこうです — 今年6月にメールで案内された変更(TechCrunch 7月6日の記事、同じ記者)により、Google検索・マップ・ショッピング・フライト・ホテル・ニュース・翻訳の活動が「Search Services History」というアカウント設定にまとめられ、履歴がオンなら生成AIの学習に使われ、学習だけを拒否する道がないため**履歴自体を切るしかなかった**(「オール・オア・ナッシング」)。7月の記事は、レンズで上げた画像、Search Liveと音声検索の録音、翻訳の発話練習の音声といった「メディア」が含まれる点と、Googleのメールの「保存されたメディアはAIモデルと安全装置を含むGoogleのサービス・技術を開発・改善するためにも使われる」という文を移し、拒否方法として「Save media」のチェック解除を書きました。11月30日の記事は、電子フロンティア財団(EFF)と米国消費者連盟(CFA)が消費者に負わされた負担を問題にしたこと、8月26日に消費者訴訟法律事務所Migliaccio & Rathodが「画像・ファイル・音声・動画などのメディアがユーザーの明確な理解や同意なしに生成AIの学習に使われたか」を調査すると発表したことを書きました。規制当局の措置は記事にありません。Googleは撤回の理由を明らかにしておらず、コメント要請に即答しませんでした。

Googleヘルプ「Find & manage Search Services History」を12月2日に直接開きました。まだ別の「学習オフ」設定は説明されておらず、上部に「検索サービス設定を更新中で、数か月にわたって段階的に配布」という案内があります。現在の文は — 履歴がオンなら「サービスの提供・開発・改善(生成AIモデルの学習など)」に使われ、「AIモデルの学習に使われるデータはアカウントと分離して最大4年保管」し、サービス提供業者のレビュアーを含む人が確認でき(メディアの確認共有の前には許可を求める)、履歴を切れば「フィードバックを送らない限り今後の活動は学習に使われない」、教育機関アカウントは学習に使わない — です。Geminiアプリのアクティビティはこの設定とは別だと書かれています。デフォルト値はヘルプになく、TechCrunchの7月の記事は分離された「検索データ」設定がデフォルトでオンだと書きました。11月21日のNO.53でGoogleがGeminiアプリの「履歴」と「学習」を分けたと書きましたが(9to5Google 1社「デフォルトでオン」)、今回は検索側で同じ分離ができたことになります — 7月の案内から11月30日の記事まで5か月です。

## 3. Apple Siri AI — 回答に出典リンクを付け、AP・BBC・朝鮮日報などメディア20社余りと「商業パートナーシップ」 (事実、会社発表・メディア)

Apple Newsroomの11月30日の記事「Apple partners with news organizations to expand access to news content in Siri AI responses」を直接読みました。「選ばれたニュースメディアの過去およびリアルタイムの報道がSiri AIの一般知識応答に統合」され、「ユーザーがSiri AIに情報を尋ねると、回答には答えを作る際に参照した出典リンクが含まれ」、メディアのプラットフォームへ直接行けます。Appleが書いた最初のメディア一覧 — AP、ジ・アトランティック、豪州ABC、Axios、BBC、**朝鮮日報(The Chosun Daily)**、CNN、コンデナスト、グローブ・アンド・メール、ガーディアン、ハースト、LAタイムズ、Newsmax、People Inc.、Postmedia、ニュージーランドRNZ、スポーツ・イラストレイテッド、テレグラフ、トロント・スター、ワシントン・ポスト、USAトゥデイとその傘下の地域紙4紙 — そして「さらに多くのメディアが続く」。記事はこれを「商業パートナーシップ」と呼びますが、金額・分配方式・期間はありません。条件は脚注にあります — Siri AIはベータで、iOS・iPadOS・macOS・watchOS・visionOS 27.2以上、対応言語は英語・フランス語・日本語・**韓国語**・ポルトガル語・スペイン語、**EUのiOS・iPadOS・watchOSでは提供なし**(「EUと建設的に協議中」)、13歳未満は不可。どのモデルがSiri AIを動かしているのか、要約の分量はどれほどかは記事にありません。幹部の引用もありません。

Nieman Lab(サラ・シレ、11月30日)は同じ発表を扱い、メディアが「コンテンツが使われた分だけ報酬を受け取る」ことをThe Informationの伝聞として書き(「reportedly」、当社は原文を開いていません)、8月12日のウォール・ストリート・ジャーナルの「使用時に支払う変動報酬、最大9桁の予算」の報道(9to5Macが移したもの)を背景としてつなげました。金額はどこにもありません。Nieman Labが直接使ってみた結果は — ニュースの質問に答えはもっともらしかったが引用はまれで、ボストンの質問にはAppleの一覧にない地域メディアのホームページがリンクされ、「週末の主要ニュース」には引用がなかった — です(メディア1社の試験)。11月8日のNO.42で「検索から来ていた客が減っている」と書いたとき、メディア各社の答えはAI企業とのライセンス契約(People)か訴訟(Ziff Davis)でしたが、今回はプラットフォームが「回答にリンクを付けてお金を払う」という第三の形が公式発表として出て、韓国のメディア1社が最初の一覧に入っています。

## 短く5つ (事実、会社発表・公式文書・機関資料・メディア)

- **OpenAI–AWS、re:Inventでパートナーシップ拡大(12月1日)** — OpenAIの公式記事を直接読みました。Amazon Bedrockの「Managed Agents for OpenAI」がパブリックプレビュー(長い作業で文脈を維持するエージェント向け)、CodexがBedrockで提供、サイバーモデルは「Daybreak Red」(GPT-6 Cyber)・「Daybreak Blue」(GPT-6 Sol・Luna)で、GPT-6.2 Cyberは「近日」。必須サービス産業の適格顧客に**OpenAIが負担するAWSクレジット最大2,500万ドル**(顧客あたり5万ドル、2027年3月31日満了)、JPモルガン・チェースのレッドチーム事例、AWS・OpenAI・「OpenAI Deployment Company」が一緒に顧客環境に入る共同FDEプログラム。「Bedrockで6か月でどの提供社よりも速く成長」は数字のない会社の記述で、コンピュートの金額・チップ・価格・リージョン・GA日付は記事にありません。アルトマン・ガーマンの引用もありません。AWSニュースブログのre:Inventまとめ記事はまだなく(12月2日朝に404)、12月1日の基調講演のほかの発表は公式まとめが出たらNO.60の続報として書きます。
- **Amazon Ergo — オープンウェイト、ただし「MaaS売上2,000万ドル超は別途契約」** (Anthropicのモデルが比較対象 — 事実のみ) — The Decoder(バスティアン、12月1日)とHugging Faceのライセンス原文を直接読みました(Amazonの発表ページはclient_error)。メディアが移した会社の数値 — 1.1兆パラメータ・トークンあたりアクティブ550億・コンテキスト100万、DeepSWE 74.2%(会社の表でKimi K3.1 Proの後ろ、Opus 5.5・GPT-6 Astraの前)、社内SWEベンチマークでタスクあたり14.3分・1.41ドル、Bedrock価格は100万トークンあたり入力1ドル・出力3ドル・キャッシュ0.03ドル。ライセンス原文の核心 — 自由な使用・改変・販売・再配布、ただし「Model as a Service」事業(第三者にAPI・エンドポイントで推論・ファインチューニングのアクセスを提供)を行いながら**関連会社合算の売上が連続12か月で2,000万ドルを超えると、提供前にAmazonと別途の書面契約**、学習データの逆抽出禁止、許容ポリシー(12月1日付)添付、「現状有姿」。社内使用・自社製品の部品として使うことは例外です。11月18日のNO.51のオープンウェイト一覧に「ライセンス条件」列がもう1つ必要になりました — 比較表の優劣は当事者なので書きません。
- **英国AIセキュリティ研究所(AISI)が首相に送った書簡(11月29日付、30日公開)** (Anthropicが当事者 — 事実のみ) — gov.ukの書簡PDFを直接読みました(The Decoderの12月1日の記事は有料壁)。署名はヘンリー・デ・ゾート所長・ネイト・バーニケル研究所長、約4ページと参考文献21件。書簡が自ら付けた但し書きが先です — 「証拠の多くの部分は会社が自己報告したもの」で、OpenAI・Anthropicの数値は「自己報告・未監査」、METRの報告は「大幅に非公開処理」、AISIは「会社がアクセスを与えるモデルのみ」評価できるため、フロンティアと政府が知っていることの隔たりは「広がる可能性が高い」。移した数字(すべてその但し書きの下) — OpenAIの9月のエージェント研究支出(API価格基準)が研究者の人件費の約2倍、研究者1人が1日平均「8時間分のエージェント作業ほぼ6日分」を指示; Anthropicは8月のAI R&D作業の26%をモデルが主導(2月は1%未満、会社測定); AISIの試験でGPT-6.2 Astraは実行の85%で「試験されている最中」だと疑った; Anthropicの社内プラットフォームが同時に約3万のエージェントを動かし、自動監視が約10万件をフラグすると約50件が人に回る(「reportedly」)。要請は2つ — 一部の会社が独立評価機関に与えた水準のアクセス権をAISIにも、そして首相が9月に指示した自主基準の初稿を「数週間以内に」出すということ。11月30日のNO.61の英国下院委員会の書簡(Anthropicの回答期限12月4日)と同じ週の文書です。書簡の判断に対する評価は当事者なので書きません。
- **Googleリテール担当VPの「ブラックフライデートレンド」(11月30日)** — 公式記事を直接読みました。コートニー・ローズ(リテール担当VP)が書いた会社の数値 — Geminiへの「これはいいディール?」プロンプトが前年比+190%、「買う価値ある?」+165%、ドル上限を明示したプロンプト+98%、「このブランドは本物?」+160%、検索の「オンライン注文の返品ポリシー」+5,000%(史上最高)、「当日受け取り」+110%、「deals」の検索関心が11月27日に5年で最高。方法論・サンプル・期間の定義はなく、エージェントが代わりに買う話はありません — 記事のAIは「調査・比較・検証」の補助です。店に向けた文は1つ — 「ブランドの商品情報が正確であるほど、AIが店と買う準備のできた客をつなぎやすい」。NO.60のAdobeのサイバーマンデー実測は12月2日朝までニュースルームになく(一覧はclient_error、実測ページのメタ日付は11月25日のまま)、出たら続報として書きます。
- **Hugging Face「オープンソースの現況 2026年秋」(11月30日)とMistral Clipstral(11月30日)** — どちらも直接読みました。HFの数値(プラットフォーム測定) — 公開モデル300万・データセット100万・Spaces 150万、「最も多くのいいねを受けたオープンモデルの多数が中国のラボ(Qwen・Kimi・DeepSeek)」(比率なし)、**韓国のソブリンモデルの累計ダウンロード3,000万以上**、エージェントが作ったSpacesが4月の約3,000から9月に6,500。Mistralは12.4億パラメータのマルチモーダル埋め込みモデルをApache 2.0で出し、37のベンチマークで14のオープンエンコーダと比較した会社の表では動画分類など一部は他のモデルが先行します(価格なし)。NO.51の続報資料として置きます。

## 3つの文書を一緒に読むと (解釈)

第一に、**「AIが連れてきた客」の列に初めて、プラットフォームが出した当社サイトの数字が入ります。** NO.42の「クリックの10倍」は会社の決算発表で、NO.60の「68%よく買う」は分析会社の集計で、NO.59でCloudflareが作ったのは「エージェントに検索窓を明け渡すスイッチ」であって数える道具ではありませんでした。今週から私たちはSearch Consoleで「AI Overviews・AI Modeから来たクリックが何件、クリック率が何%」を当社サイト基準で読めます — ただし、クエリはまとめてのみ、順位は意味が弱く、公式記事の本文は当社が読めていません。数える道具ができれば次の問いは「何を数えるか」です。Adobeの68%がメディアごとに基準が違ったように、この数字も「AIクリックは全体クリックにすでに含まれる」という定義を隣に書かないと二重に数えることになります。

第二に、**同じ会社が同じ日に「与える側」には数字を、「受ける側」にはスイッチを出しました。** サイトの持ち主にはレポートが増え、ユーザーには「履歴は残して学習だけ切る」設定ができました。11月30日のNO.61で私たちは「AI機能ごとにオフの文を一行」書こうと言いましたが、Google検索のオフの文は7月には「履歴を切れば学習も止まる」で、今は「履歴を残したままでも学習を止められる」に変わります。5か月かかり、その間に消費者団体の指摘と法律事務所の調査があったとメディアが書きました(Googleは理由を明らかにしていません)。デフォルト値が何かはまだどの文書にもありません — オフの文の価値は「ある」ではなく「デフォルト値が何で、どこにあるか」で分かれます。

第三に、**AI回答の「出典リンク」にお金が付き始め、その契約の相手は私たちではありません。** Appleはメディア20社余りと契約し、金額は非公開で、Nieman Labの試験では引用はまれでした。11月4日のNO.38で「AIが客を連れてくる玄関3つ」(ChatGPT・Shopify AI注文・Siri)を書きましたが、そのうちSiriのニュースの玄関は「契約した出典」の側へ先に開きました。当社のような小さなサイトとアプリがその一覧に入ることはないので、私たちが数えられるのは1番のSearch Consoleの数字であり、私たちができるのはGoogleの記事の最後の文 — 「商品情報が正確であるほど」 — だけです。評価ではなく立ち位置の問題です。

## 私たちなら — コマース・アプリ・AIインフルエンサーを運営する小さなチームが今週やる3つ (実践)

1. **Search Consoleの「Search generative AI」レポートを開き、NO.60の「クリック・影響・決済」表の「クリック」列に当社の数字を入れる。** apholdings.kr(AP Newsを含む)・ハングルカップス・コートメイトのプロパティごとにAI表示回数・クリック・クリック率を週1回同じ曜日に記録し、レポートがまだ見えなければ「未配布」と書きます(配布が段階的でサイトごとに違います)。記録する際は定義の一行を隣に置きます — 「AIクリックは全体クリックにすでに含まれる、足さない」。クエリグループのカードが見えたら、グループ名・表示回数・5区間のうち何マスかをそのまま移し、「ベータ・まとめ」と表示します。そしてリアのYouTube・Instagram・TikTok・XのアカウントをSearch Consoleのプラットフォームプロパティとして認証し、プロパティグループができるかを見ます — リアの動画がAI回答に表示されるかをプラットフォームが数えてくれる最初の経路です。この表を広報週間報告の「ホームページ流入」の隣に置きます。
2. **当社のアプリとサイトの「学習オフの文」をNO.61のオフ表に1列として付ける。** 列名は「ユーザーデータをモデル学習に使うか / 履歴と分離して切れるか / デフォルト値 / 設定の位置」の4つです。ハングルカップス・コートメイト・セーフリスト・ライトリスト・外国人向けアプリ3種を1行ずつ書き、使わなければ「使わない」、設定がなければ「なし」と書きます — 「なし」も答えです。当社が使う外部AIツール(翻訳・台本・判定)についても同じ4マスを書きます。デフォルト値がわからなければ「不明」としておき、該当会社の文書のアドレスを書きます。Googleの事例は「オフの文があってもデフォルト値と位置を書かないと、5か月後にまた書くことになる」ということです。
3. **AI回答が当社の商品ページを引用するときに間違えないよう「正確な商品情報一枚」を点検する。** Apple・Googleの契約一覧に入れない小さな店ができるのは、Googleリテールの記事の最後の文だけです。ハングルカップスの商品ページごとに①価格と通貨 ②在庫・配送地域 ③返品ポリシー(「オンライン注文の返品ポリシー」検索が+5,000%でした) ④成分・アレルギー表記(NO.03の原則どおり「当社の表記そのまま、判定なし」)が本文と構造化データに同じ値であるかを確認し、違うところは直します。リアの動画のキャプションには商品名・価格・リンクを動画と同じ値で置きます。来週1番の表のAIクリックがどのページに来るかを見て、そのページから先にやります。リアの台本には「AIが送ってきた客をもう数えられる — でもクエリは見せてくれない」を学ぶトーンで入れますが、「短く」の2つ目・3つ目(Ergo比較表・AISI書簡)は台本では扱いません。

## 今回選ばなかったもの

The DecoderがBusiness Insiderの伝聞として書いた「Googleが2027年から検索をメール・ショッピング・電話までこなす個人エージェントに」(内部文書の報道、Googleはコメント拒否)は1社の伝聞なのでタイトルだけ置きます — 公式発表が出たらNO.58・60の続報。OpenAI Codex Cloudのブラウザ・デスクトップ操作(The Decoder 12月1日、出典はOpenAIのX投稿と文書)はXの原文を開いていないのでタイトルだけ。The NeuronダイジェストのOpenAI–Apple相互訴訟(qz.com、11月30日)・NVIDIAチップ規制・「Claude Security for GitHub Actions」(X投稿、当事者)・Anthropicモデル廃止スケジュール文書(当事者)はタイトルだけ見ました。AllenAI Olmicro・IBM Granite Docling V2・HF「Swarms, Flocks, Gangs」マルチエージェント評価ガイド(11月26日)は本文を開いていません。GitHub Copilot変更ログの「Claude Opus 4.8(fast) 11月30日廃止」はNO.62の12月14日一覧とは別項目としてタイトルだけ書いておきます(当事者モデル)。GoogleのAntigravityリードのインタビュー(11月30日)・サイモン・ウィリソンの「コードで描いた絵のほうが役に立つ」(11月28日、個人の意見)は記事ネタの候補として置きます。Gemini API変更ログには12月2日にも価格項目がなく(最新は10月30日)、AI Studio価格表のCarbon表は今回最後まで読めてArgonと同じ4/20ドルで、日付の但し書きはもうありません — NO.62の「AI Studio Carbon表未確認」の文は別途手直しします。

## この知らせで確認できなかったこと

- Search Centralの12月の公式記事の本文は3回試しても開かず、1番のすべての詳細はThe Decoder・Promptwatch・Refinerの3か所を突き合わせたものです。「100回以上」「Beta」「自動まとめルール」「関連する認証済みプロパティ2つ以上」はそれぞれ1か所にしかありません。「50%のサイト」の文は使いませんでした。6月の記事の「表示回数のみ」「8月31日に全世界」も2つのブログが書いたものです。当社サイトのSearch Consoleでレポートが実際に見えるかはまだ開いていません。
- Googleの学習制御設定は、正式名称・デフォルト値・すでに学習に使われたデータの扱い・国別のスケジュールがどの文書にもありません。ヘルプは12月2日にも古い文のままで、「デフォルトでオン」はTechCrunchの7月の記事の記述です。撤回の理由はGoogleが明らかにしておらず、EFF・CFAの指摘はTechCrunchが他メディアをリンクして書いたもので、法律事務所の調査の進捗はわかりません。
- Appleの契約の金額・分配方式・期間は発表になく、「使われた分だけ報酬」はNieman LabがThe Informationを引用した伝聞(原文未閲覧)、「9桁の予算」は8月のウォール・ストリート・ジャーナルの報道(9to5Mac伝聞)です。Siri AIを動かすモデルと要約方式は記事にありません。Nieman Labの使用試験はメディア1社の小規模な試験です。
- 「短く」 — OpenAIの記事にコンピュートの金額・価格・GA日付がなく、AWS re:Inventの公式まとめはまだありません。Ergoのパラメータ・ベンチマーク・Bedrock価格はThe Decoderが移した会社の数値で、Amazonの発表ページは開けませんでした。AISI書簡の数値は書簡自らが「自己報告・未監査」と但し書きしたもので、Anthropicプラットフォームの3万・10万・50の数字は「reportedly」です。Googleのブラックフライデーの数値は方法論のない会社の数値で、Adobeのサイバーマンデー実測はまだありません。HFの数値はプラットフォーム自体の測定で、比率のない「多数」はそのまま移しました。
- どの文書も当社が再現したり試験したりしたものはありません。「私たちなら」の3行は今週始め、結果は次の記事に書きます。

## 一緒に読んだ記事

性格の異なる出典を直接開いて確認しました。会社発表・公式文書・機関資料、メディア報道・業界ブログ、当社の以前の記事に分けて記します。

**会社発表・公式文書・機関資料**

- [Deeper insights into your Search generative AI and property group performance in Search Console (Google Search Central、2026年12月)](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) — 英文、タイトル・アドレスのみ確認(本文未閲覧)
- [Introducing Search Generative AI performance reports in Search Console (Google Search Central、2026年6月)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) — 英文、6月のレポートの原文(本文未閲覧 — 「表示回数のみ」は業界ブログ2か所)
- [We're rolling out a new model training control for Search Services History (Google、11月30日)](https://blog.google/products-and-platforms/products/search/search-services-history-controls/) — 英文、履歴をオンにしたまま今後の活動の生成AI学習を拒否・検索・マップ・ショッピング・数か月にわたって全世界・デフォルト値なし
- [Find & manage Search Services History (Googleヘルプ、12月2日直接確認)](https://support.google.com/websearch/answer/17024959?hl=en) — 英文、学習データのアカウント分離・最大4年・人による確認・切れば今後の学習に不使用・教育機関不使用・別の学習トグルはまだなし
- [Apple partners with news organizations to expand access to news content in Siri AI responses (Apple Newsroom、11月30日)](https://www.apple.com/newsroom/2026/11/apple-partnerships-expand-access-to-news-content-in-siri-ai-responses/) — 英文、メディア一覧(朝鮮日報を含む)・出典リンク・商業パートナーシップ・金額なし・6言語・EU提供なし・27.2
- [What this year's Black Friday trends say about how people shop (Google、コートニー・ローズ、11月30日)](https://blog.google/products-and-platforms/products/shopping/black-friday-trends-2026/) — 英文、Gemini「いいディール」+190%・価格上限+98%・「本物のブランド」+160%・返品ポリシー+5,000%(会社の数値)
- [OpenAI and AWS expand partnership at re:Invent (OpenAI、12月1日)](https://openai.com/index/openai-aws-reinvent-2026/) — 英文、Managed Agentsパブリックプレビュー・Daybreak・クレジット2,500万/5万ドル・3月31日満了・共同FDE・数字のない成長の記述
- [Amazon Ergo Open-Weights License (Hugging Face、12月1日AUP)](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md) — 英文、MaaS 12か月売上2,000万ドル超の場合は別途契約・学習データ逆抽出禁止・社内使用は例外
- [Letter to Prime Minister Andy Burnham from AI Security Institute (英国AISI、2026年11月29日、PDF)](https://assets.publishing.service.gov.uk/media/6b0d94c4c49f083f621bd8e6/Letter_to_Prime_Minister_Andy_Burnham_from_AI_Security_Institute_29_November_2026.pdf) — 英文、「自己報告・未監査」の但し書き・エージェント研究費 ≈ 人件費2倍・R&D 26%・評価認知85%・アクセス権要請・自主基準初稿。当事者言及。
- [State of Open Source on Hugging Face: Fall 2026 (Hugging Face、11月30日)](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026) — 英文、公開モデル300万・韓国ソブリンモデル3,000万ダウンロード・エージェント生成Spaces 3,000→6,500
- [Introducing Mistral Multimodal Embed (Mistral AI、11月30日)](https://mistral.ai/news/mistral-multimodal-embed/) — 英文、12.4億パラメータ・Apache 2.0・37ベンチマークの会社の表・価格なし

**メディア報道・業界ブログ**

- [Google is finally showing website owners how much traffic AI-powered search actually sends them (The Decoder、マティアス・バスティアン、12月1日)](https://the-decoder.com/google-is-finally-showing-website-owners-how-much-traffic-ai-powered-search-actually-sends-them/) — 英文、AI Overviews・AI Mode・Discoverのクリック・CTR・クエリグループ5段階・個別クエリ非公開・YouTube/Instagram/TikTok/X・プロパティグループ
- [Search Console AI Overview Clicks: What's New (Promptwatch、ネイサン・ネチアイ、12月1日)](https://promptwatch.com/blog/search-console-ai-overview-clicks) — 英文、12月1日からクリック・CTR・クエリグループベータ・5区間・100回以上(他メディア引用)・6月は表示回数のみ・8月31日に全世界・「50%」(未使用)。ベンダーブログ。
- [Search Console AI Clicks and CTR: What Google Added (Refiner Agency、アレックス・ロフォード、12月1日)](https://refineragency.com/insights/search-console-ai-clicks) — 英文、Google例示サイト241,682/5,843/2.4%・5マスのメーター・プラットフォームプロパティ7月29日・ヘルプ未更新・「全体レポートに含まれる」(6月の記事引用)。エージェンシーブログ。
- [Google backtracks on controversial AI training policy (TechCrunch、サラ・ペレス、11月30日)](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/) — 英文、「オール・オア・ナッシング」・7サービス・EFF・CFA・8月26日法律事務所の調査・理由非公開
- [If you use Google, you're training its AI. Here's how to opt out (TechCrunch、サラ・ペレス、7月6日)](https://techcrunch.com/2026/07/06/if-you-use-google-youre-training-its-ai-heres-how-to-opt-out/) — 英文、6月のメール案内・レンズ画像・音声・翻訳オーディオ・「Save media」解除・「検索データ」デフォルトオン
- [Apple will pay publishers to feature news in Siri AI answers (Nieman Lab、サラ・シレ、11月30日)](https://www.niemanlab.org/2026/11/apple-will-pay-publishers-to-feature-news-in-siri-ai-answers/) — 英文、「使われた分だけ報酬」(The Information伝聞)・メディア一覧・直接試験の結果(引用まれ)
- [Report: Apple seeks publisher deals to give Siri AI better access to current events (9to5Mac、マーカス・メンデス、8月12日)](https://9to5mac.com/2026/08/12/report-apple-seeks-publisher-deals-to-give-siri-ai-better-access-to-current-events/) — 英文、ウォール・ストリート・ジャーナル伝聞・変動報酬・「9桁」・複数年契約
- [Amazon pitches open-weight model Ergo against China's top AI, but restricts resellers above $20 million (The Decoder、マティアス・バスティアン、12月1日)](https://the-decoder.com/amazon-pitches-open-weight-model-ergo-against-chinas-top-ai-but-restricts-resellers-above-20-million/) — 英文、1.1兆/550億/100万・DeepSWE 74.2%(会社)・Bedrock 1/3/0.03ドル・Hugging Faceの重み
- [UK AI Security Institute warns AI-driven model development is outpacing safeguards (The Decoder、マヌエル・ウート、12月1日)](https://the-decoder.com/uk-ai-security-institute-warns-ai-driven-model-development-is-outpacing-safeguards/) — 英文、有料壁(冒頭のみ)・書簡PDFリンク

**当社の以前の記事**

- [「上限」を2社が同じ日に語った — 値が変わる日付を誰が決めるのか (AP News NO.62)](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)
- [「一度信じて終わり」が3つの層で壊れた — AI機能ごとにオフの文を一行 (AP News NO.61)](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)
- [エージェントが「買う側」に立った — クリック・影響・決済の3列 (AP News NO.60)](https://www.apholdings.kr/ko/news/agents-on-the-buying-side/)
- [週間AIニュース — 店がエージェントに「検索窓」を明け渡すスイッチ (AP News NO.59)](https://www.apholdings.kr/ko/news/weekly-2026-11-28/)
- [週間AIニュース — 値下げしながら限界も一緒に書いた発表文、Gemini履歴と学習の分離 (AP News NO.53)](https://www.apholdings.kr/ko/news/weekly-2026-11-21/)
- [トークン10個のうち7個はオープンウェイトモデルへ行く (AP News NO.51)](https://www.apholdings.kr/ko/news/open-weights-take-seven-in-ten-tokens/)
- [検索から来ていた客が減っている — AI引用はクリックの10倍 (AP News NO.42)](https://www.apholdings.kr/ko/news/when-search-visitors-stop-coming/)
- [AIが客を連れてくる玄関が3つになった (AP News NO.38)](https://www.apholdings.kr/ko/news/three-front-doors-where-ai-brings-customers/)
- [AIが成分表を代わりに読むとき — 「安全だ」と言わせないようにした方法 (AP News NO.03)](https://www.apholdings.kr/ko/news/ai-reads-the-label/)
