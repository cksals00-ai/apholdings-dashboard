---
no: 60
slug: agents-on-the-buying-side
date: 2026-11-29
category: 인사이트
tags: 커머스 · 에이전트 · 블랙프라이데이 · 결제 · MCP
title: 에이전트가 「사는 쪽」에 섰다 — 블랙프라이데이 131억 달러의 하루에 AI가 데려온 손님은 「68% 더 잘」 샀다고 어도비가 적었고, AWS는 에이전트에게 「예산이 든 세션」을 쥐여 소프트웨어를 사게 했고, 구글은 2027년 2월부터 에이전트가 워크스페이스에 들어오는 문을 둘로 좁혔다
summary: 같은 주에 나온 네 문서 — 어도비의 블랙프라이데이 집계, 세일즈포스의 사이버 위크 예측, AWS 마켓플레이스의 「에이전트가 사는」 발표, 구글 워크스페이스의 「에이전트는 MCP·CLI로만」 규정 — 는 모두 「사는 쪽」의 에이전트 이야기인데, 세는 것이 서로 다릅니다. 「AI가 데려온 손님」「AI가 영향을 준 매출」「에이전트가 직접 낸 결제」「에이전트의 입구 규격」 네 열을 갈라 읽고, 커머스·앱·AI 인플루언서를 운영하는 작은 팀이 이번 주에 할 세 가지를 적었습니다.
---

이 글은 AI(Claude)와 함께 작성했고 편집자가 검수했습니다. 이해관계를 먼저 적습니다. 우리 회사는 앤트로픽과 OpenAI 두 회사의 유료 고객이고 구글·메타 모델도 시험에 씁니다. 우리 자신이 가게 쪽입니다 — 커머스(한글컵스)·커뮤니티 앱(코트메이트)·AI 인플루언서(리아)를 운영하므로 1번의 「AI가 데려온 손님」은 우리 매출의 문제입니다. 3번의 구글 워크스페이스는 우리도 지메일·드라이브·캘린더를 AI 도구에 연결해 쓰고 있어 당사자입니다. 이 글에 나오는 어도비·세일즈포스·AWS와는 광고·협찬 관계가 없습니다. 회사가 발표한 수치는 「회사가 발표한 것」으로, 매체 한 곳에서만 나온 내용은 그 출처를 함께 적었습니다. 이 글은 특정 기업에 대한 투자 의견이 아닙니다.

지난 두 글은 「파는 쪽」이었습니다 — NO.58은 가게가 들어오는 에이전트에게 먼저 물을 것이 「신원」이라고 적었고, NO.59는 가게의 에이전트 문이 선호·강제·초대의 세 층이라고 적었습니다. 이번 주는 반대편, **사는 쪽에 선 에이전트**의 문서가 넷 나왔습니다. 블랙프라이데이(11월 27일) 다음 날 어도비가 낸 집계, 그 전 주에 세일즈포스가 낸 사이버 위크 예측, AWS가 re:Invent를 앞두고 낸 「에이전트가 소프트웨어를 산다」는 발표, 그리고 구글이 개발자 문서에 적어 둔 「2027년 2월 1일부터 에이전트는 MCP 서버나 CLI로만」이라는 규정입니다. 넷은 같은 이야기처럼 보이지만 세는 것이 다릅니다. 그 차이부터 적습니다.

## 1. 블랙프라이데이 — 어도비는 「AI가 데려온 손님」을 셌고, 세일즈포스는 「AI가 영향을 준 매출」을 미리 셌다 (사실, 회사 발표·매체)

어도비의 공식 문서 둘을 직접 읽었습니다. 9월 28일 예측 발표문(news.adobe.com)은 11~12월 미국 온라인 매출을 2,751억 달러(전년 대비 +6.7%)로, 블랙프라이데이를 129억 달러(+9.2%), 사이버 먼데이를 151억 달러(+6.2%), 추수감사절부터 사이버 먼데이까지 닷새를 475억 달러(+7.4%)로 예측했습니다. 이 문서가 「AI 유입」을 정의하는 방식이 이 글의 열쇠입니다 — **「AI 도구에서 미국 소매 사이트로 들어온 클릭」**이고, 시즌 전체로 +130%, 추수감사절 +159%, 블랙프라이데이 +95%, 사이버 먼데이 +88%를 예측했습니다. 근거는 「미국 소매 사이트 방문 1조 회 이상·SKU 1억 개·18개 카테고리」의 직접 온라인 거래이고, 소비자 설문은 7월에 5,000명입니다(회사 발표). 11월 25일자 어도비 디지털 인사이트 보고 페이지(business.adobe.com)는 아직 예측치 판이었고, 「AI 유입은 8월에 +127%」와 설문 항목 「AI 비서의 도움으로 산 물건은 반품할 가능성이 낮다 69%」가 더 있었습니다.

실측은 11월 28일(토)에 나왔는데, **어도비 자체 발표문은 찾지 못했고** 매체 두 곳이 같은 숫자를 적었습니다. 로이터(주베리아 타바숨·웨일론 커닝햄, 11월 28일 — 야후 파이낸스와 WHTC에 실린 판을 직접 읽음)와 CMSWire(돔 니카스트로, 11월 28일)입니다. 블랙프라이데이 미국 온라인 매출은 **131억 달러, 전년 대비 +11.1%**(로이터 한 판은 「11%」)로 9월 예측 129억 달러를 넘었고, 잘 팔린 것은 전자제품·게임·완구였습니다(어도비 데이터, 로이터 서술). 같은 날 오프라인 매장 방문은 위치 분석 회사 PassBy 집계로 −2.2%(약 9억 3,000만 회)였습니다(로이터가 옮김, 어도비 수치 아님). AI 쪽 숫자는 CMSWire가 자세합니다 — AI 챗 서비스·AI 브라우저에서 소매 사이트로 들어온 클릭이 블랙프라이데이에 **+100%**(예측 95%를 조금 넘음, 2025년 블랙프라이데이의 성장률은 +805%였다고 함), AI가 데려온 방문의 **전환율은 비AI 방문(소셜·유료 검색)보다 68% 높았고** 2025년의 그 격차는 38%였으며, 방문당 매출은 +126%(2025년 +74%), 체류 시간 +84%, 방문당 페이지 +43%, 즉시 이탈 −51%, 장바구니 담기 +61%입니다. 그리고 CMSWire 스스로 적은 단서 — **어도비는 AI 유입이 전체 방문의 몇 %인지는 공개하지 않습니다.** 로이터는 같은 68%를 「챗봇·AI 브라우저 유입이 1년 전보다 68% 더 잘 전환됐다」로 썼습니다. 「비AI 대비」(CMSWire)와 「전년 대비」(로이터)는 다른 문장입니다 — 어도비 원문을 열지 못해 어느 쪽이 정확한지 확정하지 않습니다. 포브스(조앤 버던, 11월 28일)가 적은 추수감사절 매출·AI 유입 숫자는 다른 매체에서 같은 숫자를 확인하지 못해 옮기지 않습니다.

세일즈포스는 **결과가 아니라 예측**을 11월 19일에 냈습니다(공식 페이지 직접). 사이버 위크(11월 24~30일) 글로벌 온라인 매출 3,570억 달러(+6%)·미국 840억 달러(+6%), 그중 **「AI와 에이전트가 영향을 준」 매출 758억 달러 = 21%**, 2025년 670억 달러에서 +13%. 소매 사이트의 AI발 트래픽 +104%, 연말 트래픽의 20%는 「비인간」, AI가 참조한 쇼퍼는 전환 가능성 2배. 소비자 설문으로는 「개인 에이전트가 대신 구매해 준 경험」 8%, 「개인 에이전트에게 카드 정보를 맡길 준비가 안 됐다」 73%, 「브랜드의 쇼퍼 에이전트를 써 봤다」 39%. 근거는 「쇼퍼 15억 명·89개국」의 쇼핑 지수에 시장 가정을 섞은 예측입니다(회사 발표). **「영향을 준」의 정의는 2026년 페이지에 없습니다** — 2025년 결과 발표(12월 5일, 직접)에는 「AI 추천이 주문의 20%에 영향」이라는 설명이 있었고, 2026년은 「매출의 21%」로 분모가 다릅니다. 같은 숫자를 Inc.의 한 칼럼(11월 26일)은 「AI 에이전트가 760억 달러를 쓸 것」으로 옮겼는데, 세일즈포스 문장은 「영향을 준 매출」이지 「에이전트가 산 매출」이 아닙니다(이 글에서 그 표현을 쓰지 않는 이유입니다). 사이버 위크 결과는 아직 나오지 않았습니다.

## 2. AWS 마켓플레이스 — 에이전트에게 「예산이 든 세션」을 주고 소프트웨어를 사게 했고, 체크아웃에는 「사람 확인」을 남겼다 (사실, 회사 발표·매체)

AWS 공식 블로그 두 편(11월 19일)을 직접 읽었습니다. 마켓플레이스 블로그 「AWS Marketplace helps humans and agents buy, deploy, and transact」는 「re:Invent 2026에 맞춰 내는 기능들」이라고 적었고(행사 날짜는 글에 없음), 핵심은 **AI 에이전트가 선택된 상품을 x402 프로토콜과 Amazon Bedrock AgentCore 결제를 통해 미국 달러로 구매하고, 거래가 기존 AWS 청구서에 합산된다**는 것입니다. 개발자는 「에이전트가 거래하기 전에 AgentCore 결제에서 지출 한도 가드레일을 설정할 수 있고」, 모든 거래는 CloudTrail에서 감사할 수 있으며, 상품 발견은 AgentCore Gateway의 마켓플레이스 커넥터로 자동화됩니다. 파는 쪽은 마켓플레이스에 등록하고 「AWS Marketplace x402 SDK」를 붙여야 합니다. 같은 글의 「에이전트 모드」는 체크아웃 에이전트·트러스트 에이전트(보안 심사, Drata·Vanta와 협업)·배포 에이전트 셋을 더했는데, 여기에는 **「구매가 완료되기 전에 사람의 확인이 필요하다」**고 적혀 있습니다. 구매 정책은 금액 기준·상품 종류별로 만들고 승인자와 순서를 정할 수 있으며, 승인자는 AWS 계정 없이 이메일 일회용 코드로 승인합니다(Coupa·SAP Ariba 연동 언급). 「익스프레스 체크아웃」은 이날부터 미국에서 AWS 계정 없이 이메일·소셜 로그인과 신용카드로 일부 소프트웨어를 삽니다. 고객 수·거래 수 같은 숫자는 없고, 인용된 숫자는 가트너의 「구매 주기 7~10개월」「발급 라이선스의 최대 25%가 미사용」뿐입니다.

기술 블로그 「Enable AI agents to pay for AWS Marketplace x402 products with Amazon Bedrock AgentCore payments」가 **권한의 모양**을 적었습니다. AgentCore 결제는 8월에 정식 출시돼 x402·MPP 방식의 유료 API·MCP 서버·웹 콘텐츠 결제를 지원했고, 이번에 「AWS Billing」이 결제 수단으로 더해졌습니다 — 「스테이블코인 지갑도 API 키도 없이」 달러로 냅니다. 흐름은 이렇습니다(회사 문서). 개발자가 과제마다 **지출 한도가 붙은 결제 세션**을 만들어 세션 ID만 에이전트에게 준다 → 판매자 API가 HTTP 402와 서명된 견적을 돌려준다 → 에이전트가 결제를 요청하면 세션 예산 안에서만 승인 토큰이 나오고(약 5분 유효), **예산이 바닥나면 호출이 실패하고 과금은 없다** → 승인 판매자 목록은 AgentCore 정책으로, 살 수 있는 상품 범위는 Private Marketplace로 좁힌다. 출시 시점에는 x402의 「exact」 방식(요청당 고정 가격)만 지원하고, 판매자별 첫 구매가 계약을 만들며 이후 사용량은 매달 AWS 청구서에 비동기로 올라옵니다. 예시 코드의 기본값은 세션 예산 0.05달러·요청당 0.02달러입니다. 두 글을 나란히 놓으면 **읽히는 간격이 하나 있습니다** — 에이전트 모드 체크아웃은 「사람 확인 필요」이고, x402 세션 경로는 「예산 안에서 자율」인데, 자율 경로에도 구매 건별 사람 확인이 있는지는 어느 글에도 없습니다. 정식 출시인지 미리보기인지, 어느 리전인지도 적혀 있지 않습니다.

매체는 이 간격을 다른 말로 불렀습니다. Fortune(웬 샤오, 11월 19일 단독, 직접)은 「사람 승인을 기다리지 않고 구매를 **사전 승인(pre-authorize)**하는 에이전트」라고 썼는데 이 단어는 Fortune의 표현이고 AWS 글에는 없습니다. AWS 마켓플레이스 부사장 맷 얀치신의 말은 — 「회사가 에이전트에게 특정 상품을 살 예산을 주고 어떤 구매를 사람에게 보낼지 규칙을 정한다」, 「어떤 상품군은 에이전트가 100% 독립적으로 사도 괜찮다면 그렇게 두자」, 가드레일은 사는 쪽이 정한다. 기사의 통계는 G2의 6월 설문(B2B 구매자의 39%가 「벤더 선정 뒤 IT 보안 검토」를 가장 큰 지연으로 꼽음)이고 AWS 숫자가 아닙니다. 컨스텔레이션 리서치(래리 디그넌, 11월 19일, 직접)는 얀치신 인터뷰로 **「에이전트 모드 구매자는 6~7%로 전환한다」**(AWS 임원 발언, 공식 글엔 없음)와 트러스트 에이전트가 「벤더 1,000곳 이상·약 3만 5,000개 중 4,500개 리스팅」을 다룬다(컨스텔레이션 서술)고 적었습니다 — 둘 다 매체 1곳입니다.

## 3. 구글 워크스페이스 — 2027년 2월 1일부터 「에이전트는 MCP 서버나 CLI로만」, 하루 5,000건, 전용 OAuth 클라이언트 (사실, 회사 문서·매체)

Help Net Security(아나마리야 포고렐레츠, 11월 26일)의 「구글이 워크스페이스 AI 에이전트에 MCP 또는 CLI 접근을 의무화」 기사를 읽고, 구글 개발자 문서 세 쪽을 직접 열었습니다. 문서의 티어 표에 날짜와 문장이 있습니다 — **2027년 2월 1일: 「Google Workspace 데이터에 접근하는 AI 에이전트 또는 유사한 접근 도구는 Google Workspace MCP 서버 또는 Google Workspace CLI를 사용해야 한다」**, 같은 날 「Workspace AI Tools Addendum」 발효. **2027년 4월 1일: 과금·쿼터 집행**, Gmail·캘린더·드라이브의 Scaled 티어 MCP 사용은 첫 요청부터 과금. 티어는 둘입니다 — Standard는 무료이고 「프로젝트당·제품당 하루 5,000건」까지, 넘으면 쿼터 창이 열릴 때까지 스로틀. Scaled는 결제 계정 연결. 구글은 「활성 개발자의 1% 미만만 Standard를 넘을 것」이라고 적었습니다. 이 규정이 전제하는 것은 5월 1일 Workspace 업데이트 블로그(직접)의 「모든 에이전트 도구에 표준화된 티어 모델을 도입한다」는 예고인데, 그 글에는 2월 의무화가 없고 「관리자는 지금 조치가 필요 없으며, API 접근은 관리 콘솔 보안 > API Controls에서 관리한다」고만 적혀 있습니다. 보안 설정 문서(11월 26일 갱신, 직접)의 전제 조건은 둘 — 「AI 기반 에이전트용」이라고 표시한 **전용 OAuth 클라이언트 ID**, 그리고 **「프롬프트와 응답에서 악성 내용·프롬프트 인젝션을 스크리닝해야 한다」**는 의무(구글의 Model Armor 또는 문서화한 자체 해법).

Help Net Security가 더 적은 것 — 일반 애플리케이션은 기존 REST API를 계속 쓸 수 있다, 최소 권한 범위, 민감한 작업 전 사용자 확인, 관리자의 감사·회수, 시한부 승인(예정), 원본 워크스페이스 데이터의 영구 보관·학습 사용 금지, 30일 보존 요건 — 은 우리가 읽은 구글 문서 세 쪽에서 그 문장 그대로는 확인하지 못했고, 기사는 이를 「Workspace AI Tools Addendum」에 귀속했습니다. 그 부속 약관(workspace.google.com/terms/ai-tools)은 열지 않았습니다. 「REST로 직접 호출하는 에이전트는 2월 1일부터 Standard 쿼터로 제한」이라는 문장과 「감사 등 검증을 요구할 수 있다」는 문장은 문서 뒷부분 요약에서 본 것이라 단서로 둡니다. 규정을 어기면 어떻게 되는지는 — 쿼터 스로틀과 과금 외에 계정 정지 같은 제재는 어느 문서에도 없습니다.

## 짧게 둘 (사실, 매체·회사 데이터)

- **「지갑을 쥔 에이전트, 책임은 누가」** — Fortune의 논평(슐로밋 와그먼, 하버드 케네디스쿨 펠로·Integria AI 창업자, 11월 21일, 직접)은 ChatGPT Wallet(NO.47)처럼 사람이 구매 건마다 승인하는 구조에서도, 에이전트가 잘못 판단했을 때의 책임 배분이 비어 있다고 적고 의무 규정·책임 배분·「충성 의무」를 제안했습니다. 숫자는 가상의 「여행 예산 5,000달러」뿐이고 논평입니다. NO.59에서 영국 은행 다섯 곳이 「책임 소재 규칙이 없다」는 이유로 에이전트를 막았다고 보도됐던 그 빈칸을, 사는 쪽에서 본 글입니다.
- **램프 AI 지수** — ramp.com/data(직접)의 카드는 「10월 기준 미국 기업의 AI 도입률 56.8%, 전월 대비 +1.0%p」입니다(램프 고객의 결제 데이터, 테크 편향 단서는 NO.43·47과 같음). 11월 11일자 11월판 글은 이번에 열지 않았습니다.

## 네 문서를 함께 읽으면 (해석)

첫째, **「AI가 데려온 손님」「AI가 영향을 준 매출」「에이전트가 낸 결제」는 세 열입니다.** 어도비의 68%·100%·126%는 모두 「AI 도구에서 온 클릭」 뒤에 사람이 한 행동이고, 그 클릭이 전체의 몇 %인지는 비공개입니다. 세일즈포스의 758억 달러는 「영향」이고 정의는 적혀 있지 않습니다. 에이전트가 직접 돈을 낸 것은 이 중 AWS의 x402 세션뿐인데, 거기에는 아직 숫자가 없습니다. NO.21에서 「숫자를 비교하기 전에 셈법부터」라고 적었는데, 이번 주 셋은 셈법이 다를 뿐 아니라 **세는 사건 자체가 다릅니다** — 클릭·영향·결제. Inc. 칼럼이 「영향」을 「에이전트가 쓴 돈」으로 옮긴 것처럼, 이 열이 섞이면 「에이전트 커머스 760억 달러」 같은 문장이 됩니다. 우리가 보기엔 어도비 숫자의 가장 쓸모 있는 부분은 68%가 아니라 「AI 유입은 비AI(소셜·유료 검색)보다 머물고 담고 산다」는 **행동의 모양**이고, 그것도 로이터와 CMSWire가 68%의 비교 기준을 다르게 적었으니 어도비 원문이 열리면 다시 봐야 합니다.

둘째, **사는 쪽 에이전트의 권한도 「모양」이 셋입니다 — 세션 예산·승인 판매자·사람 확인.** NO.57에서 파는 쪽(코드 저장소)의 승인 파일이 「관찰 모드부터, 자동 병합 경고」로 적혔다면, AWS는 사는 쪽에 같은 것을 적었습니다 — 예산이 든 세션(상한), 승인 판매자 목록(범위), 그리고 체크아웃의 사람 확인(멈춤). 세 개 중 「멈춤」이 자율 경로에도 있는지 문서가 비어 있는 것이 이번 주 가장 중요한 빈칸입니다. 메타의 Muse(NO.59)는 「구매 전 승인을 요청한다」고 회사가 적었고, ChatGPT Wallet(NO.47)은 「건마다 사람 승인」이고, AWS는 「상품군에 따라 100% 자율도 괜찮다면」이라고 임원이 말했습니다. 소비자 에이전트는 멈춤을 기본으로, 기업 조달 에이전트는 상한을 기본으로 가는 중입니다 — 세일즈포스 설문의 「카드 정보를 맡길 준비가 안 됐다 73%」가 그 차이의 소비자 쪽 숫자입니다.

셋째, **플랫폼이 에이전트의 입구를 규격으로 좁히기 시작했습니다.** NO.58에서 통신 3사와 네이버는 에이전트의 전화를 「끊었고」, NO.59에서 클라우드플레어는 「초대」 층을 만들었습니다. 구글은 셋째 방식입니다 — 끊지도 초대하지도 않고 **입구를 둘(MCP 서버·CLI)로 정하고, 입구마다 전용 신분증(에이전트용 OAuth 클라이언트)과 하루 5,000건이라는 한도, 그리고 「들어오는 말과 나가는 말을 스크리닝하라」는 의무를 붙였습니다.** NO.58에서 「가게가 먼저 물을 것은 신원」이라고 적었는데, 구글은 그 질문을 플랫폼 규격으로 만든 첫 사례입니다. 이것이 우리에게 두 방향으로 닿습니다. 우리가 워크스페이스에 AI 도구를 붙여 쓰는 「사는 쪽」으로서는 2027년 2월 전에 그 도구들이 어느 입구로 들어가는지 확인할 일이고, 우리가 가게로서 에이전트를 받을 때는 「입구 둘·전용 신분증·일일 한도·스크리닝」이 베낄 만한 규격의 모양입니다. 규정을 어겼을 때의 결과가 「스로틀과 과금」뿐이라는 것도 적어 둘 만합니다 — 제재가 아니라 요금표로 입구를 좁히는 방식입니다.

## 우리라면 — 커머스·앱·AI 인플루언서를 운영하는 작은 팀이 이번 주에 할 세 가지 (실전)

1. **한글컵스 유입 분석에 「AI 참조」 열을 하나 만든다.** 어도비가 센 것은 「AI 도구에서 온 클릭」이니 우리도 같은 것을 셀 수 있습니다 — 참조 주소(referrer)가 chatgpt.com·perplexity.ai·gemini.google.com·copilot.microsoft.com·claude.ai 같은 AI 서비스인 방문을 따로 묶고, 11월 27일~30일 나흘의 방문 수·장바구니 담기·구매를 비AI 유입(소셜·검색)과 나란히 적습니다. 표본이 수십 건이면 「표본 작음」이라고 적고 비율을 쓰지 않습니다. 0건이면 0건이라고 적습니다 — 그것도 숫자입니다. NO.42의 「검색에서 오던 손님」 표와 같은 시트에 열만 더하고, 한 달 뒤 어도비의 시즌 결산(1월)과 모양을 비교합니다.
2. **우리가 「사는 쪽」일 때의 규칙 한 장 — 세션 예산·승인 판매자·사람 확인.** 우리도 API 크레딧·SaaS·외주를 삽니다. AWS 문서의 모양을 빌려 세 줄을 적습니다 — ①에이전트(또는 자동 결제)에 허용하는 상한은 과제당 얼마인가 ②미리 승인한 판매자 목록은 무엇인가 ③어떤 품목은 금액과 무관하게 사람이 확인하는가. NO.57의 권한 표(읽기/쓰기/실행)에 「결제」 행을 추가하고, 지금은 모든 결제가 「사람 확인」 칸에 있다는 사실을 그대로 적습니다. 자율 결제를 열 때는 AWS 예시처럼 아주 작은 상한(요청당 수십 원 단위)부터이고, 첫 달의 실패 건수(예산 초과로 멈춘 횟수)를 기록합니다 — 멈춘 횟수가 0이면 상한이 너무 높거나 쓰지 않은 것입니다.
3. **워크스페이스에 붙은 AI 도구의 「입구 목록」을 만든다.** 우리 지메일·드라이브·캘린더에 연결된 AI 도구를 전부 적고(관리 콘솔 보안 > API Controls에서 확인), 각 도구가 Workspace MCP 서버·CLI·직접 REST 중 어느 입구로 들어오는지 공급사에 한 줄 묻습니다. 2027년 2월 1일 전까지 답이 없는 도구는 그때 끊을 후보로 표시합니다. 이 목록은 그대로 NO.54의 「들어오는 에이전트 명부」가 됩니다 — 구글이 요구하는 「전용 OAuth 클라이언트·일일 한도·스크리닝」 세 칸을 우리 명부의 열로 쓰면, 나중에 코트메이트·한글컵스가 에이전트를 받을 때 같은 표를 뒤집어 쓸 수 있습니다. 리아 대본에는 「블랙프라이데이에 AI가 데려온 손님이 더 잘 샀다는 숫자가 나왔는데, 그 손님이 전체의 몇 %인지는 아무도 적지 않았다」를 배우는 톤으로, 수치는 reported로만 넣습니다.

## 이번에 고르지 않은 것

OpenAI 뉴스룸은 11월 24일 과학 글 둘(GPT-6의 단백질 설계·Astra의 외계행성 탐색) 이후 새 글이 없고, 앤트로픽 뉴스룸은 11월 20일 이후 없습니다. 구글 블로그의 Gemini 4 Neon·Hydrogen 「빌더 사례」 글과 Canvas·포토 안내는 회사 홍보라 제목만 봤습니다. Fortune의 GoDaddy 논평(「에이전트 신원에 네임 서비스가 필요」, 11월 19일)과 AT&T COO의 「에이전트가 트래픽을 업로드 쪽으로 바꾼다」(11월 17일, OpenVault 2분기 가구 업로드 +19.2%)는 NO.58 「신원」과 인프라 후속 자료로 둡니다. Help Net Security의 보안 글 여섯(SailPoint 2027 전망·CREST·노턴–Claude·ARTEX 등)은 보안 원칙대로 제목만 봤고, 로이터의 「스위스 정부, AI 에이전트가 관여한 공격 5건」(11월 26일)도 제목만입니다(reuters.com은 열리지 않음). Techzine의 「공개 코드가 AI 벤치마크를 왜곡할 수 있다」(에이전트가 공개 코드에서 더 잘함)는 원논문이 열리면 NO.52·59의 점수표 후속 자료입니다. SAP 감원 보도(내부자 전언)·엔비디아 칩 밀수 보도·캐나다 컴퓨트 펀드·Next.ink의 CPU 추론 시험(Olala)·시그널의 에이전트 읽기 차단(NO.53 후속 자료)은 본문을 열지 않았습니다. 세일즈포스 사이버 위크 결과와 어도비 사이버 먼데이 집계는 12월 1~2일에 나오면 후속으로 적습니다.

## 이 소식에서 확인하지 못한 것

- 어도비의 블랙프라이데이 2026 실측 발표문 원문은 찾지 못했습니다. 131억 달러·+11.1%·AI 유입 +100%·전환 68%는 로이터와 CMSWire 두 매체가 어도비 데이터로 옮긴 것이고, **68%의 비교 기준(비AI 대비 vs 전년 대비)은 두 매체가 다르게 적어 확정하지 않습니다.** AI 유입이 전체 방문의 몇 %인지는 어도비가 공개하지 않습니다. 포브스가 적은 추수감사절 숫자는 다른 출처로 확인하지 못해 본문에서 뺐습니다. 어도비의 「AI 도움으로 산 물건의 반품 가능성」 설문은 11월 25일 페이지(69%)와 CMSWire(「약 3분의 1 낮다」, 11월 1,000명 설문)의 숫자·표본이 달라 어느 쪽도 본문의 근거로 쓰지 않았습니다.
- 세일즈포스의 758억 달러·21%는 예측이고 「영향을 준」의 정의가 없습니다. 2025년 「주문의 20%」와 2026년 「매출의 21%」는 분모가 다릅니다. 사이버 위크 결과는 아직 없습니다.
- AWS 발표의 정식 출시 여부·리전·re:Invent 날짜는 두 공식 글에 없습니다. x402 자율 경로에 구매 건별 사람 확인이 있는지도 없습니다. 「사전 승인」은 Fortune의 표현이고, 「전환 6~7%」「벤더 1,000곳·4,500 리스팅」은 컨스텔레이션 1곳입니다. G2 39%·가트너 7~10개월은 각각 그 기관의 숫자이고 원자료는 열지 않았습니다.
- 구글의 「일반 앱은 REST 계속 가능」「30일 보존」「민감 작업 전 사용자 확인」은 Help Net Security의 서술이고, 우리가 읽은 구글 문서 세 쪽에서 같은 문장을 찾지 못했습니다. Workspace AI Tools Addendum 본문과, Help Net이 인용한 구글 클라우드 블로그 글은 열지 않았습니다. 「REST 직접 호출은 Standard 쿼터로 제한」「감사 요구 가능」은 문서 요약부에서 본 것입니다.
- 어느 회사의 숫자도 우리가 재현한 것은 없습니다. 「우리라면」의 세 줄은 이번 주에 시작하고 결과는 다음 글에 적습니다.

## 함께 읽은 글

성격이 다른 출처를 직접 열어 확인했습니다. 회사 발표·공식 문서, 매체 보도, 우리 이전 글을 나눠 적습니다.

**[회사 발표·공식 문서]**

- [Adobe: U.S. Holiday Shopping Season to Hit Record $275.1 Billion Online, Rising 6.7% YoY](https://news.adobe.com/news/2026/09/adobe-us-holiday-shopping-season-to-hit-record) (Adobe, 9월 28일) — 영문, 시즌·블랙프라이데이·사이버 먼데이 예측, 「AI 도구에서 온 클릭」 정의와 +130%/+95% 예측, 근거(1조 회 방문·1억 SKU)
- [2026 Holiday Shopping Trends, Statistics & Actuals](https://business.adobe.com/resources/holiday-shopping-report.html) (Adobe Digital Insights, 11월 25일 판) — 영문, 8월 AI 유입 +127%, 설문 69%, 아직 예측치 판
- [Salesforce Data: Record Cyber Week Expected to Deliver $75.8B in AI-Driven Sales](https://www.salesforce.com/news/stories/cyber-week-ai-sales-2026/) (Salesforce, 11월 19일) — 영문, 3,570억·758억(21%)·+104%·설문 8%/73%/39%·근거 15억 쇼퍼
- [Salesforce Data: AI and Agents Propel Cyber Week to Record $336.6B in Global Spend](https://www.salesforce.com/news/press-releases/2025/12/05/cyber-week-ai-agents-sales/) (Salesforce, 2025년 12월 5일) — 영문, 2025년 실측 3,366억·670억·「주문의 20%」(비교용)
- [AWS Marketplace helps humans and agents buy, deploy, and transact](https://aws.amazon.com/blogs/awsmarketplace/aws-marketplace-helps-humans-and-agents-buy-deploy-and-transact/) (AWS, 11월 19일) — 영문, x402·AgentCore 결제·AWS 청구서·지출 한도 가드레일·에이전트 모드 「사람 확인 필요」·승인 정책·익스프레스 체크아웃
- [Enable AI agents to pay for AWS Marketplace x402 products with Amazon Bedrock AgentCore payments](https://aws.amazon.com/blogs/machine-learning/enable-ai-agents-to-pay-for-aws-marketplace-x402-products-with-amazon-bedrock-agentcore-payments/) (AWS, 11월 19일) — 영문, 결제 세션·지출 한도·예산 소진 시 실패·토큰 약 5분·승인 판매자·Private Marketplace·exact 방식
- [Google Workspace standardized tiering model for agent tools and APIs](https://developers.google.com/workspace/guides/quota-usage-tiers) (Google Developers) — 영문, 2027-02-01 「MCP 서버 또는 CLI」 문장·Addendum·2027-04-01 과금·Standard 일 5,000건·「1% 미만」
- [Agent tools and security updates for Workspace developers](https://workspaceupdates.googleblog.com/2026/05/agent-tools-and-security-updates-for-workspace-developers.html) (Google Workspace Updates, 5월 1일) — 영문, 「표준화된 티어 모델」 예고·관리자 조치 불필요·API Controls
- [Configure security for Google Workspace MCP servers](https://developers.google.com/workspace/guides/configure-mcp-security) (Google Developers, 11월 26일 갱신) — 영문, 「AI 기반 에이전트용」 OAuth 클라이언트·프롬프트 인젝션 스크리닝 의무·Model Armor
- [Ramp Economics Lab — 데이터 페이지](https://ramp.com/data) (Ramp) — 영문, 10월 기준 AI 도입률 56.8%·+1.0%p 카드

**[매체 보도]**

- [US Black Friday online spend rises 11% to a new high of $13.1 billion](https://whtc.com/2026/11/28/black-friday-online-shopping-rises-to-13-1-billion-in-the-us-adobe-analytics-data-shows/) (Reuters, WHTC 게재판, 11월 28일) — 영문, 131억·예측 상회·「1년 전보다 68% 더 잘 전환」·PassBy −2.2%·사이버 먼데이 151억
- [US Black Friday online spend rises 11% to a new high of $13.1 billion](https://finance.yahoo.com/markets/articles/black-friday-online-shopping-rises-140859722.html) (Reuters, 야후 파이낸스 게재판, 11월 28일) — 영문, +11.1%·BNPL 사이버 먼데이 10.9억 예측
- [Adobe Black Friday Data Shows Chatbot Shoppers Outbuy Everyone Else](https://www.cmswire.com/digital-experience/who-won-black-friday-conversions-ai-in-a-landslide/) (CMSWire, 11월 28일) — 영문, AI 유입 +100%·「비AI 대비 68%」·방문당 매출 +126%·장바구니 +61%·「AI 비중 비공개」
- [Black Friday Isn't Dead, But Definitely Different As AI And Online Grow](https://www.forbes.com/sites/joanverdon/2026/11/28/black-friday-isnt-dead-but-definitely-different-as-ai-and-online-grow/) (Forbes, 11월 28일) — 영문, 추수감사절 숫자(다른 출처 미확인이라 본문 미사용)
- [Exclusive: AWS Marketplace head on letting AI agents shop for software](https://fortune.com/2026/11/19/aws-marketplace-rolls-out-ai-agents-to-shop-for-software-autonomously/) (Fortune, 11월 19일) — 영문, 얀치신 발언·「사전 승인」(매체 표현)·G2 39%
- [AWS Marketplace adds bevy of agentic commerce agents, removes approval friction for purchases](https://www.constellationr.com/insights/news/aws-marketplace-adds-bevy-agentic-commerce-agents-removes-approval-friction-purchases) (Constellation Research, 11월 19일) — 영문, 「전환 6~7%」·벤더 1,000곳·4,500 리스팅(1곳)
- [Google mandates MCP or CLI access for Workspace AI agents starting February 2027](https://www.helpnetsecurity.com/2026/11/26/google-ai-agent-security-requirements/) (Help Net Security, 11월 26일) — 영문, 일반 앱 REST 유지·전용 OAuth·30일 보존(기사 서술)
- [Your AI agent has a wallet. Who answers for its decisions?](https://www.fortune.com/2026/11/21/chatgpt-wallet-ai-agents-payments-liability-mandates/) (Fortune 논평, 11월 21일) — 영문, 책임 배분·「충성 의무」 제안
- [AI Agents Could Spend $76 Billion This Cyber Week. They Can't See Your Brand.](https://www.inc.com/michael-tasner/ai-agents-76-billion-black-friday-brand-visibility/91443182) (Inc. 칼럼, 11월 26일) — 영문, 「영향」을 「에이전트 지출」로 옮긴 사례(반례로 인용)

**[우리 이전 글]**

- [주간 AI 소식 — 메타의 에이전트는 영국 가게 15곳의 이름을 발표문에 적고 들어갔고, 가게의 에이전트 문은 세 층이다](https://www.apholdings.kr/ko/news/weekly-2026-11-28/) (AP News NO.59)
- [문을 닫았던 가게가 협상 테이블에 앉았고, 통신 3사와 네이버는 에이전트의 전화를 끊었다 — 먼저 물을 것은 「신원」](https://www.apholdings.kr/ko/news/agent-door-talks-and-hung-up-calls/) (AP News NO.58)
- [승인 버튼이 에이전트 손에 들어왔다 — 권한의 모양 셋](https://www.apholdings.kr/ko/news/approve-button-and-the-shape-of-permission/) (AP News NO.57)
- [에이전트가 결제 버튼 앞까지 왔다 — 가게가 정할 것은 문의 종류 넷 중 하나다](https://www.apholdings.kr/ko/news/agent-doors-checkout-and-handback/) (AP News NO.55)
- [에이전트는 넷에 하나가 이미 운영 중인데 — 명부와 사고 일지, 두 장이 먼저다](https://www.apholdings.kr/ko/news/agent-roster-and-incident-log/) (AP News NO.54)
- [주간 AI 소식 — 구글은 닷새 동안 모델 셋과 검색을 바꿨고, OpenAI는 에이전트에게 지갑을 쥐여 줬고, 유나이티드는 「손님의 에이전트」를 문 밖에 세웠다](https://www.apholdings.kr/ko/news/weekly-2026-11-14/) (AP News NO.47)
- [손님은 자기 에이전트를 데려오지 못한다 — 아마존·에어비앤비·램프](https://www.apholdings.kr/ko/news/every-platform-builds-its-own-agent/) (AP News NO.43)
- [검색에서 오던 손님이 줄고 있다](https://www.apholdings.kr/ko/news/when-search-visitors-stop-coming/) (AP News NO.42)
- [숫자를 비교하기 전에 셈법부터](https://www.apholdings.kr/ko/news/count-before-you-compare/) (AP News NO.21)
