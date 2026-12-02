---
no: 63
slug: ai-clicks-counted-and-history-kept-training-off
date: 2026-12-02
category: 인사이트
tags: SearchConsole · AI검색 · 데이터학습 · Siri · 뉴스인용 · 커머스
title: 「AI가 보낸 손님」이 드디어 숫자로 찍힌다 — 구글은 Search Console에 AI 요약·AI 모드의 클릭과 클릭률을 넣었고, 같은 날 「검색 기록은 두고 AI 학습만 끄는」 스위치를 냈고, 애플은 Siri AI 답변에 출처 링크를 달며 조선일보를 포함한 매체 20여 곳과 상업 계약을 맺었다
summary: 11월 30일과 12월 1일 이틀의 세 소식 — ①구글 Search Console이 AI 요약·AI 모드에서 온 클릭·노출·클릭률을 사이트 주인에게 보여 주기 시작했고(6월엔 노출만), 유튜브·인스타그램·틱톡·X 채널도 같은 보고를 받는다 ②구글이 「검색 기록은 켜 둔 채 생성형 AI 학습만 거부」하는 설정을 냈다 — 7월엔 기록을 통째로 꺼야 했다 ③애플이 Siri AI 답변에 출처 링크를 달고 AP·BBC·조선일보 등과 상업 파트너십을 맺었다(금액 비공개). 사실·해석·우리라면으로 나눠 적었습니다.
---

이 글은 AI(Claude)와 함께 작성했고 편집자가 검수했습니다. 이해관계를 먼저 적습니다. 우리 회사는 앤트로픽과 OpenAI 두 회사의 유료 고객이고, 구글·메타 모델도 시험에 씁니다. 이번 글의 1번과 2번은 우리가 **받는 쪽**입니다 — 우리는 Search Console을 쓰는 사이트 주인이자 구글 검색의 사용자입니다. 3번의 애플은 우리 앱이 올라가 있는 앱스토어의 운영사이고, 계약 매체 어느 곳과도 관계가 없습니다. 「짧게」의 둘째(아마존 Ergo)는 회사가 적은 비교표에 이 글을 쓴 AI의 제조사 모델(Claude Opus 5.5)이 비교 상대로 들어 있고, 셋째(영국 AI 보안연구소 편지)는 앤트로픽이 당사자로 여러 번 언급됩니다 — 두 항목에서는 문서에 적힌 숫자와 문장만 옮기고 어느 모델이 낫다거나 편지의 판단이 옳다는 평가는 한 줄도 보태지 않습니다. 「짧게」의 첫째 OpenAI–AWS는 우리가 돈을 내는 회사의 발표입니다. 어느 회사와도 광고·협찬 관계가 없습니다. 회사가 발표한 수치는 「회사가 발표한 것」으로, 매체 한 곳에서만 나온 내용은 그 출처를 함께 적었습니다. 이 글은 특정 기업에 대한 투자 의견이 아닙니다.

지난 두 달 동안 우리는 「AI가 데려온 손님」을 남의 숫자로만 봤습니다. 11월 8일 NO.42의 지프 데이비스는 「AI 인용은 클릭의 10배」라고 회사 실적 발표에서 말했고, 11월 29일 NO.60의 어도비는 「AI가 데려온 손님은 68% 더 잘 산다」고 적었는데 비교 기준은 매체마다 달랐습니다. 둘 다 우리 사이트의 숫자가 아니었습니다. 이번 주 구글은 사이트 주인에게 그 열을 직접 채워 주기 시작했고, 같은 날 사용자에게는 「기록은 두고 학습만 끄는」 스위치를 하나 냈고, 애플은 AI 답변의 출처가 되는 매체에 돈을 내기 시작했습니다. 셋을 한 글에 묶은 이유는 같습니다 — 세 문서 모두 「AI와 사람 사이를 오가는 것(클릭·기록·링크)을 누가 세고, 누가 끄고, 누가 돈을 내나」에 대한 답이기 때문입니다.

## 1. 구글 Search Console — AI 요약·AI 모드에서 온 클릭과 클릭률이 사이트 주인에게 보이기 시작했다 (사실, 회사 발표 제목·매체·업계 블로그)

먼저 출처의 한계를 적습니다. 구글 Search Central 블로그의 12월 글 「Deeper insights into your Search generative AI and property group performance in Search Console」은 제목과 주소는 확인했지만, 우리 도구가 세 번 열어도 본문이 나오지 않았습니다. 그래서 아래 내용은 이 글을 보도한 The Decoder(마티아스 바스티안, 12월 1일)와, 같은 날 나온 업계 블로그 둘(Promptwatch의 네이선 네치아이, Refiner Agency의 알렉스 로퍼드)을 직접 읽고 세 곳이 일치하는 것만 옮긴 것입니다. 세 곳이 다른 대목은 그렇게 적습니다.

세 곳이 일치하는 핵심은 넷입니다. 첫째, Search Console의 「Search generative AI」 성과 보고에 **클릭과 평균 클릭률(CTR)**이 노출 수 옆에 붙었습니다 — 대상은 검색의 AI 기능(AI 요약·AI 모드)이고, 페이지·국가·기기·날짜별로 볼 수 있습니다. 6월 3일 처음 나온 이 보고는 **노출만** 보여 줬고(두 블로그가 같은 날짜를 적음, 8월 31일 전 세계 적용), AI에서 온 클릭은 전체 성과 보고에 섞여 있어 따로 뗄 수 없었습니다. Refiner가 6월 공식 글에서 옮긴 문장대로 AI 데이터는 「전체 성과 보고에 포함」돼 있으므로, 새 숫자는 전체에서 쪼개 보여 주는 것이지 더해지는 것이 아닙니다. 둘째, Insights 보고에 **비슷한 AI 검색 질의를 묶은 카드**가 생깁니다 — 상위·상승·하락 그룹과 그룹별 노출 수, 그리고 그 그룹에서 우리 사이트 링크가 차지하는 비중을 **다섯 구간**으로 보여 줍니다(Decoder는 「five tiers」, Promptwatch는 0–20%부터 20%포인트 구간 다섯, Refiner는 「다섯 칸 미터」). 개별 질의는 보여 주지 않습니다 — AI 검색 질의는 길고 개인적이라 「개인정보 기준을 지키면서 개별 질의를 노출할 수 없다」는 것이 Promptwatch가 옮긴 구글의 말입니다. 셋째, 유튜브·인스타그램·틱톡·X의 **인증된 채널(플랫폼 속성)**도 같은 AI 성과 보고를 받습니다 — 플랫폼 속성 자체는 7월에 모두에게 열렸습니다(Refiner는 7월 29일). 넷째, 관련된 웹사이트·소셜 계정·영상 채널을 자동으로 묶는 **속성 그룹**이 생겨, 검색·디스커버·구글 뉴스 트래픽과 채널별 AI 성과를 한 화면에 보여 줍니다. Promptwatch는 「관련 인증 속성이 둘 이상이고 그중 하나가 플랫폼 속성이면 자동 생성, 주인이 묶음을 고를 수 없음」이라고 적었습니다(1곳).

세 곳이 다른 대목입니다. 디스커버 — Decoder와 Promptwatch는 디스커버의 생성형 AI 보고에도 클릭이 붙는다고 적었고, Refiner는 디스커버를 웹 결과의 한 분류로만 적었습니다. 배포 — Decoder는 질의 그룹이 「전 세계 선택된 사이트와 채널에 점진적으로」, Promptwatch는 클릭이 먼저이고 질의 그룹과 노출 비중은 「몇 주에 걸쳐」, Refiner는 「시간이 걸릴 수 있다」입니다. 베타 — Promptwatch만 질의 그룹 카드에 「Beta」 표시가 있다고 적었습니다. 최소 노출 — Promptwatch만 「100회 이상인 그룹에만 비중 표시」를 다른 매체를 인용해 적었습니다. 발표 경로 — Promptwatch는 Search Central 글을, Refiner는 구글의 LinkedIn 게시물과 예시 사이트 스크린샷을 출처로 적었습니다. 숫자 — 구글이 예시로 든 가상 사이트의 상위 페이지가 석 달간 AI 노출 241,682·클릭 5,843·클릭률 2.4%였다는 것(Refiner가 스크린샷에서 옮김, 예시 데이터), 그리고 「매일 AI 노출이 있는 사이트의 50%는 AI 기능의 클릭률이 검색 전체보다 높다」는 문장(Promptwatch가 구글 말로 옮김)이 있는데, 뒤의 50%는 원문을 못 읽은 한 곳 전언이라 사실로 쓰지 않습니다. 순위(position) — 한 AI 요약 안의 모든 링크가 같은 순위를 받는다는 것은 Refiner가 다른 매체를 통해 구글 직원 발언으로 옮긴 것(한 계열)이라 단서로만 둡니다. 우리가 직접 본 것은 Search Central 블로그의 글 목록(12월 글 둘·11월 글 셋·6월 글)뿐이고, 우리 사이트의 Search Console에 이 보고가 떴는지는 이 글을 쓰는 시점에 아직 열어 보지 않았습니다.

## 2. 구글 「검색 기록은 두고 AI 학습만 끄기」 — 7월엔 기록을 통째로 꺼야 했고, 5개월 뒤 스위치가 따로 생겼다 (사실, 회사 발표·회사 도움말·매체)

구글 블로그의 11월 30일 글 「We're rolling out a new model training control for Search Services History」를 직접 읽었습니다. 바이라인은 없습니다. 내용은 짧습니다 — 「Search Services History를 켜 둔 채, 검색 서비스(구글 검색·지도·쇼핑 포함)에서의 **향후 활동**이 생성형 AI 모델 학습에 쓰이지 않도록 거부할 수 있는」 새 설정이 「몇 달에 걸쳐 전 세계에」 배포됩니다. 설정의 정식 이름, 기본값(켜짐/꺼짐), 이미 학습에 쓰인 데이터의 처리, 숫자는 글에 없습니다. 관리는 My Activity의 Search Services History 설정 페이지에서 한다고 적혀 있습니다.

TechCrunch(사라 페레즈, 11월 30일)는 이것을 「번복(backtracks)」이라고 적었습니다. 기사가 정리한 경위는 이렇습니다 — 올해 6월 이메일로 안내된 변경(TechCrunch 7월 6일 기사, 같은 기자)으로 구글 검색·지도·쇼핑·항공·호텔·뉴스·번역의 활동이 「Search Services History」라는 계정 설정으로 묶였고, 기록이 켜져 있으면 생성형 AI 학습에 쓰였으며, 학습만 거부하는 길이 없어 **기록 자체를 꺼야** 했습니다(「전부 아니면 전무」). 7월 기사는 렌즈로 올린 이미지, Search Live와 음성 검색의 녹음, 번역 말하기 연습의 오디오 같은 「미디어」가 포함된다는 점과, 구글 이메일의 「저장된 미디어는 AI 모델과 안전 장치를 포함한 구글 서비스·기술을 개발·개선하는 데도 쓰인다」는 문장을 옮겼고, 거부 방법으로 「Save media」 체크 해제를 적었습니다. 11월 30일 기사는 전자프런티어재단(EFF)과 미국소비자연맹(CFA)이 소비자에게 지워진 부담을 문제 삼았고, 8월 26일 소비자 소송 로펌 Migliaccio & Rathod가 「이미지·파일·오디오·영상 등 미디어가 사용자의 명확한 이해나 동의 없이 생성형 AI 학습에 쓰였는지」를 조사한다고 발표했다고 적었습니다. 규제 기관의 조치는 기사에 없습니다. 구글은 번복 이유를 밝히지 않았고, 논평 요청에 즉답하지 않았습니다.

구글 도움말 「Find & manage Search Services History」를 12월 2일 직접 열었습니다. 아직 별도의 「학습 끄기」 설정은 설명돼 있지 않고, 상단에 「검색 서비스 설정을 업데이트 중이며 몇 달에 걸쳐 점진적으로 배포」라는 안내가 있습니다. 현재 문장은 — 기록이 켜져 있으면 「서비스 제공·개발·개선(생성형 AI 모델 학습 등)」에 쓰이고, 「AI 모델 학습에 쓰이는 데이터는 계정과 분리해 최대 4년 보관」하며, 서비스 제공업체의 검토자를 포함한 사람이 검토할 수 있고(미디어의 검토 공유 전에는 허락을 구함), 기록을 끄면 「피드백을 주지 않는 한 향후 활동은 학습에 쓰이지 않음」, 교육기관 계정은 학습에 쓰지 않음 — 입니다. Gemini 앱 활동은 이 설정과 별개라고 적혀 있습니다. 기본값은 도움말에 없고, TechCrunch 7월 기사는 분리된 「검색 데이터」 설정이 기본 켜짐이라고 적었습니다. 11월 21일 NO.53에서 구글이 Gemini 앱의 「기록」과 「학습」을 갈랐다고 적었는데(9to5Google 1곳 「기본 켜짐」), 이번엔 검색 쪽에서 같은 분리가 생긴 것입니다 — 7월 안내에서 11월 30일 글까지 다섯 달입니다.

## 3. 애플 Siri AI — 답변에 출처 링크를 달고, AP·BBC·조선일보 등 매체 20여 곳과 「상업 파트너십」 (사실, 회사 발표·매체)

애플 뉴스룸의 11월 30일 글 「Apple partners with news organizations to expand access to news content in Siri AI responses」를 직접 읽었습니다. 「선택된 뉴스 매체의 과거 및 실시간 보도가 Siri AI의 일반 지식 응답에 통합」되고, 「사용자가 Siri AI에 정보를 물으면 답변에는 답을 만드는 데 참조한 출처 링크가 포함」돼 매체 플랫폼으로 바로 갈 수 있습니다. 애플이 적은 첫 매체 목록 — AP, 디 애틀랜틱, 호주 ABC, 악시오스, BBC, **조선일보(The Chosun Daily)**, CNN, 콘데나스트, 글로브 앤드 메일, 가디언, 허스트, LA 타임스, 뉴스맥스, 피플 Inc., 포스트미디어, 뉴질랜드 RNZ, 스포츠 일러스트레이티드, 텔레그래프, 토론토 스타, 워싱턴 포스트, USA 투데이와 그 산하 지역지 넷 — 그리고 「더 많은 매체가 뒤따른다」. 글은 이를 「상업 파트너십」이라고 부르지만 금액·분배 방식·기간은 없습니다. 조건은 각주에 있습니다 — Siri AI는 베타이고 iOS·iPadOS·macOS·watchOS·visionOS 27.2 이상, 지원 언어는 영어·프랑스어·일본어·**한국어**·포르투갈어·스페인어, **EU의 iOS·iPadOS·watchOS에서는 미제공**(「EU와 건설적으로 협의 중」), 13세 미만 불가. 어떤 모델이 Siri AI를 돌리는지, 요약 분량이 얼마인지는 글에 없습니다. 임원 인용도 없습니다.

Nieman Lab(사라 시레, 11월 30일)은 같은 발표를 다루며, 매체가 「콘텐츠가 쓰인 만큼 보상받는다」는 것을 The Information 전언으로 적었고(「reportedly」, 우리는 원문을 열지 않음), 8월 12일 월스트리트저널의 「사용 시 지급하는 변동 보상, 최대 아홉 자리 예산」 보도(9to5Mac이 옮김)를 배경으로 연결했습니다. 액수는 어느 곳에도 없습니다. Nieman Lab이 직접 써 본 결과는 — 뉴스 질문에 답은 그럴듯했지만 인용이 드물었고, 보스턴 질문엔 애플 목록에 없는 지역 매체 홈페이지가 링크됐으며, 「주말 주요 뉴스」엔 인용이 없었다 — 입니다(매체 1곳의 시험). 11월 8일 NO.42에서 「검색에서 오던 손님이 줄고 있다」를 적었을 때 매체들의 답은 AI 회사와 라이선스 계약(피플)이거나 소송(지프 데이비스)이었는데, 이번엔 플랫폼이 「답변에 링크를 달고 돈을 낸다」는 세 번째 모양이 공식 발표로 나왔고, 한국 매체 한 곳이 첫 목록에 있습니다.

## 짧게 다섯 (사실, 회사 발표·공식 문서·기관 자료·매체)

- **OpenAI–AWS, re:Invent에서 파트너십 확대(12월 1일)** — OpenAI 공식 글을 직접 읽었습니다. Amazon Bedrock의 「Managed Agents for OpenAI」가 공개 프리뷰(긴 작업에서 맥락을 유지하는 에이전트용), Codex가 Bedrock에서 제공, 사이버 모델은 「Daybreak Red」(GPT-6 Cyber)·「Daybreak Blue」(GPT-6 Sol·Luna)로, GPT-6.2 Cyber는 「곧」. 필수 서비스 산업의 적격 고객에게 **OpenAI가 부담하는 AWS 크레딧 최대 2,500만 달러**(고객당 5만 달러, 2027년 3월 31일 만료), JP모건 체이스의 레드팀 사례, AWS·OpenAI·「OpenAI Deployment Company」가 함께 고객 환경에 들어가는 공동 FDE 프로그램. 「Bedrock에서 6개월 만에 어느 제공사보다 빠르게 성장」은 숫자 없는 회사 서술이고, 컴퓨트 금액·칩·가격·리전·GA 날짜는 글에 없습니다. 올트먼·가먼의 인용도 없습니다. AWS 뉴스 블로그의 re:Invent 모음 글은 아직 없어(12월 2일 아침 404) 12월 1일 기조연설의 다른 발표는 공식 모음이 나오면 NO.60 후속으로 적습니다.
- **아마존 Ergo — 오픈 웨이트, 그러나 「MaaS 매출 2,000만 달러 초과는 별도 계약」** (앤트로픽 모델이 비교 상대 — 사실만) — The Decoder(바스티안, 12월 1일)와 허깅페이스의 라이선스 원문을 직접 읽었습니다(아마존 발표 페이지는 client_error). 매체가 옮긴 회사 수치 — 1.1조 파라미터·토큰당 활성 550억·컨텍스트 100만, DeepSWE 74.2%(회사 표에서 Kimi K3.1 Pro 뒤, Opus 5.5·GPT-6 Astra 앞), 내부 SWE 벤치마크 과제당 14.3분·1.41달러, Bedrock 값 100만 토큰당 입력 1달러·출력 3달러·캐시 0.03달러. 라이선스 원문의 핵심 — 자유로운 사용·수정·판매·재배포, 단 「Model as a Service」 사업(제3자에게 API·엔드포인트로 추론·미세조정 접근을 제공)을 하면서 **계열사 합산 매출이 연속 12개월 2,000만 달러를 넘으면 제공 전에 아마존과 별도 서면 계약**, 학습 데이터 역추출 금지, 허용 정책(12월 1일자) 첨부, 「있는 그대로」. 내부 사용·자기 제품의 부품으로 쓰는 것은 예외입니다. 11월 18일 NO.51의 오픈 웨이트 목록에 「라이선스 조건」 열이 하나 더 필요해졌습니다 — 비교표의 우열은 당사자라 적지 않습니다.
- **영국 AI 보안연구소(AISI)가 총리에게 보낸 편지(11월 29일자, 30일 공개)** (앤트로픽 당사자 — 사실만) — gov.uk의 편지 PDF를 직접 읽었습니다(The Decoder 12월 1일 기사는 유료 벽). 서명은 헨리 드 조트 소장·네이트 버니켈 연구소장, 약 4쪽과 참고문헌 21개. 편지가 스스로 단 단서가 먼저입니다 — 「증거의 많은 부분은 회사가 스스로 보고한 것」이고 OpenAI·앤트로픽 수치는 「자체 보고·미감사」, METR 보고는 「대폭 비공개 처리」, AISI는 「회사가 접근을 주는 모델만」 평가할 수 있어 프론티어와 정부가 아는 것의 간격은 「넓어질 가능성이 크다」. 옮긴 숫자(모두 그 단서 아래) — OpenAI의 9월 에이전트 연구 지출(API 가격 기준)이 연구원 인건비의 약 2배, 연구원 한 명이 하루 평균 「8시간짜리 에이전트 작업 거의 엿새분」을 지시; 앤트로픽은 8월 AI R&D 작업의 26%를 모델이 주도(2월 1% 미만, 회사 측정); AISI 시험에서 GPT-6.2 Astra는 실행의 85%에서 「시험받는 중」이라고 의심; 앤트로픽 내부 플랫폼이 동시에 약 3만 에이전트를 돌리고 자동 감시가 약 10만 건을 표시하면 약 50건이 사람에게 간다(「reportedly」). 요청은 둘 — 일부 회사가 독립 평가 기관에 준 수준의 접근권을 AISI에도, 그리고 총리가 9월에 주문한 자발적 표준의 첫 초안을 「몇 주 안에」 내겠다는 것. 11월 30일 NO.61의 영국 하원 위원회 편지(앤트로픽 답변 기한 12월 4일)와 같은 주의 문서입니다. 편지의 판단에 대한 평가는 당사자라 적지 않습니다.
- **구글 리테일 VP의 「블랙프라이데이 트렌드」(11월 30일)** — 공식 글을 직접 읽었습니다. 코트니 로즈(리테일 VP)가 적은 회사 수치 — Gemini에 「이거 좋은 딜이야?」 프롬프트 전년 대비 +190%, 「살 만해?」 +165%, 달러 상한을 명시한 프롬프트 +98%, 「이 브랜드 진짜야?」 +160%, 검색의 「온라인 주문 반품 정책」 +5,000%(사상 최고), 「당일 픽업」 +110%, 「deals」 검색 관심 11월 27일 5년 최고. 방법론·표본·기간 정의는 없고, 에이전트가 대신 사는 이야기는 없습니다 — 글의 AI는 「조사·비교·검증」 보조입니다. 가게를 향한 문장은 하나 — 「브랜드의 상품 정보가 정확할수록 AI가 가게와 살 준비가 된 손님을 잇기 쉽다」. NO.60의 어도비 사이버 먼데이 실측은 12월 2일 아침까지 뉴스룸에 없었고(목록 client_error, 실측 페이지 메타 날짜 11월 25일 그대로), 나오면 후속으로 적습니다.
- **허깅페이스 「오픈소스 현황 2026 가을」(11월 30일)과 미스트랄 Clipstral(11월 30일)** — 둘 다 직접 읽었습니다. HF의 수치(플랫폼 측정) — 공개 모델 300만·데이터셋 100만·Spaces 150만, 「가장 많은 좋아요를 받은 오픈 모델의 다수가 중국 랩(Qwen·Kimi·DeepSeek)」(비율 없음), **한국 소버린 모델 누적 다운로드 3,000만 이상**, 에이전트가 만든 Spaces가 4월 약 3,000에서 9월 6,500. 미스트랄은 12.4억 파라미터 멀티모달 임베딩 모델을 Apache 2.0으로 냈고 37개 벤치마크에서 14개 오픈 인코더와 비교한 회사 표에서 영상 분류 등 일부는 다른 모델이 앞섭니다(가격 없음). NO.51 후속 자료로 둡니다.

## 세 문서를 함께 읽으면 (해석)

첫째, **「AI가 데려온 손님」 열에 처음으로 플랫폼이 낸 우리 사이트의 숫자가 들어옵니다.** NO.42의 「클릭의 10배」는 회사 실적 발표였고, NO.60의 「68% 더 잘 산다」는 분석 회사의 집계였고, NO.59에서 클라우드플레어가 만든 것은 「에이전트에게 검색창을 내주는 스위치」였지 세는 도구는 아니었습니다. 이번 주부터 우리는 Search Console에서 「AI 요약·AI 모드에서 온 클릭이 몇 건, 클릭률은 몇 %」를 우리 사이트 기준으로 읽을 수 있습니다 — 단, 질의는 묶음으로만, 순위는 의미가 약하고, 공식 글 본문은 우리가 못 읽었습니다. 세는 도구가 생기면 다음 질문은 「무엇을 셀 것인가」입니다. 어도비의 68%가 매체마다 기준이 달랐던 것처럼, 이 숫자도 「AI 클릭은 전체 클릭에 이미 포함」이라는 정의를 옆에 적지 않으면 두 번 세게 됩니다.

둘째, **같은 회사가 같은 날 「주는 쪽」에는 숫자를, 「받는 쪽」에는 스위치를 냈습니다.** 사이트 주인에게는 보고가 늘었고, 사용자에게는 「기록은 두고 학습만 끄는」 설정이 생겼습니다. 11월 30일 NO.61에서 우리는 「AI 기능마다 끄기 문장 한 줄」을 적자고 했는데, 구글 검색의 끄기 문장은 7월엔 「기록을 끄면 학습도 멈춘다」였고 이제 「기록을 두고도 학습을 멈출 수 있다」로 바뀝니다. 다섯 달이 걸렸고, 그사이 소비자 단체의 지적과 로펌의 조사가 있었다고 매체가 적었습니다(구글은 이유를 밝히지 않았습니다). 기본값이 무엇인지는 아직 어느 문서에도 없습니다 — 끄기 문장의 가치는 「있다」가 아니라 「기본값이 무엇이고 어디에 있나」에서 갈립니다.

셋째, **AI 답변의 「출처 링크」에 돈이 붙기 시작했고, 그 계약의 대상은 우리가 아닙니다.** 애플은 매체 20여 곳과 계약했고 액수는 비공개이며, Nieman Lab의 시험에서는 인용이 드물었습니다. 11월 4일 NO.38에서 「AI가 손님을 데려오는 현관 셋」(ChatGPT·쇼피파이 AI 주문·Siri)을 적었는데, 그중 Siri의 뉴스 현관은 「계약한 출처」 쪽으로 먼저 열렸습니다. 우리 같은 작은 사이트와 앱은 그 목록에 들어갈 일이 없으므로, 우리가 셀 수 있는 것은 1번의 Search Console 숫자이고, 우리가 할 수 있는 것은 구글 글의 마지막 문장 — 「상품 정보가 정확할수록」 — 뿐입니다. 평가가 아니라 자리의 문제입니다.

## 우리라면 — 커머스·앱·AI 인플루언서를 운영하는 작은 팀이 이번 주에 할 세 가지 (실전)

1. **Search Console의 「Search generative AI」 보고를 열어, NO.60의 「클릭·영향·결제」 표 「클릭」 열에 우리 숫자를 넣는다.** apholdings.kr(AP News 포함)·한글컵스·코트메이트의 속성마다 AI 노출·클릭·클릭률을 주 1회 같은 요일에 적고, 보고가 아직 안 보이면 「미배포」라고 적습니다(배포가 점진적이라 사이트마다 다릅니다). 적을 때 정의 한 줄을 옆에 둡니다 — 「AI 클릭은 전체 클릭에 이미 포함, 더하지 않음」. 질의 그룹 카드가 보이면 그룹 이름·노출·다섯 구간 중 몇 칸인지를 그대로 옮기고 「베타·묶음」이라고 표시합니다. 그리고 리아의 유튜브·인스타그램·틱톡·X 계정을 Search Console의 플랫폼 속성으로 인증해 속성 그룹이 생기는지 봅니다 — 리아의 영상이 AI 답변에 노출되는지를 플랫폼이 세어 주는 첫 경로입니다. 이 표를 홍보 주간보고의 「홈페이지 유입」 옆에 둡니다.
2. **우리 앱과 사이트의 「학습 끄기 문장」을 NO.61의 끄기 표에 한 열로 붙인다.** 열 이름은 「사용자 데이터를 모델 학습에 쓰나 / 기록과 분리해 끌 수 있나 / 기본값 / 설정 위치」 넷입니다. 한글컵스·코트메이트·세이프리스트·라이트리스트·외국인 앱 3종을 한 줄씩 적고, 쓰지 않으면 「쓰지 않음」, 설정이 없으면 「없음」이라고 적습니다 — 「없음」도 답입니다. 우리가 쓰는 외부 AI 도구(번역·대본·판정)에 대해서도 같은 네 칸을 적습니다. 기본값을 모르면 「모름」으로 두고 해당 회사 문서 주소를 적습니다. 구글의 사례는 「끄기 문장이 있어도 기본값과 위치를 안 적으면 다섯 달 뒤에 다시 쓰게 된다」는 것입니다.
3. **AI 답변이 우리 상품 페이지를 인용할 때 틀리지 않게 「정확한 상품 정보 한 장」을 점검한다.** 애플·구글의 계약 목록에 들어갈 수 없는 작은 가게가 할 수 있는 것은 구글 리테일 글의 마지막 문장뿐입니다. 한글컵스 상품 페이지마다 ①가격과 통화 ②재고·배송 지역 ③반품 정책(「온라인 주문 반품 정책」 검색이 +5,000%였습니다) ④성분·알레르기 표기(NO.03 원칙대로 「우리 표기 그대로, 판정 없이」)가 본문과 구조화 데이터에 같은 값으로 있는지 확인하고, 다른 곳은 고칩니다. 리아 영상의 캡션에는 상품 이름·가격·링크를 영상과 같은 값으로 둡니다. 다음 주 1번 표의 AI 클릭이 어느 페이지로 오는지 보고, 그 페이지부터 먼저 합니다. 리아 대본에는 「AI가 보낸 손님을 이제 셀 수 있다 — 그런데 질의는 안 보여 준다」를 배우는 톤으로 넣되, 「짧게」의 둘째·셋째(Ergo 비교표·AISI 편지)는 대본에서 다루지 않습니다.

## 이번에 고르지 않은 것

The Decoder가 비즈니스 인사이더 전언으로 적은 「구글이 2027년부터 검색을 이메일·쇼핑·전화까지 하는 개인 에이전트로」(내부 문서 보도, 구글 논평 거절)는 1곳 전언이라 제목만 둡니다 — 공식 발표가 나오면 NO.58·60 후속. OpenAI Codex Cloud의 브라우저·데스크톱 조작(The Decoder 12월 1일, 출처는 OpenAI X 게시물과 문서)은 X 원문을 열지 않아 제목만. The Neuron 다이제스트의 OpenAI–애플 맞소송(qz.com, 11월 30일)·엔비디아 칩 통제·「Claude Security for GitHub Actions」(X 게시물, 당사자)·앤트로픽 모델 폐기 일정 문서(당사자)는 제목만 봤습니다. AllenAI Olmicro·IBM Granite Docling V2·HF 「Swarms, Flocks, Gangs」 멀티에이전트 평가 가이드(11월 26일)는 본문을 열지 않았습니다. GitHub Copilot 변경 로그의 「Claude Opus 4.8(fast) 11월 30일 폐기」는 NO.62의 12월 14일 목록과 별개 항목으로 제목만 적어 둡니다(당사자 모델). 구글의 Antigravity 리드 인터뷰(11월 30일)·사이먼 윌리슨의 「코드로 그린 그림이 더 쓸모 있다」(11월 28일, 개인 의견)는 글감 후보로 둡니다. Gemini API 변경 로그에는 12월 2일에도 가격 항목이 없고(최신 10월 30일), AI Studio 가격표의 Carbon 표는 이번에 끝까지 읽혀 Argon과 같은 4/20달러이며 날짜 단서는 이제 없습니다 — NO.62의 「AI Studio Carbon 표 미확인」 문장은 따로 손질합니다.

## 이 소식에서 확인하지 못한 것

- Search Central의 12월 공식 글 본문은 세 번 시도해도 열리지 않아, 1번의 모든 세부는 The Decoder·Promptwatch·Refiner 세 곳을 교차한 것입니다. 「100회 이상」「Beta」「자동 묶음 규칙」「관련 인증 속성 둘 이상」은 각각 한 곳에만 있습니다. 「50%의 사이트」 문장은 쓰지 않았습니다. 6월 글의 「노출만」「8월 31일 전 세계」도 두 블로그가 적은 것입니다. 우리 사이트의 Search Console에서 보고가 실제로 보이는지는 아직 열지 않았습니다.
- 구글의 학습 제어 설정은 정식 이름·기본값·이미 학습에 쓰인 데이터의 처리·국가별 일정이 어느 문서에도 없습니다. 도움말은 12월 2일에도 옛 문장이고, 「기본 켜짐」은 TechCrunch 7월 기사의 서술입니다. 번복 이유는 구글이 밝히지 않았고, EFF·CFA의 지적은 TechCrunch가 다른 매체를 링크해 적은 것이며 로펌 조사의 진행 상황은 모릅니다.
- 애플 계약의 금액·분배 방식·기간은 발표에 없고, 「쓰인 만큼 보상」은 Nieman Lab이 The Information을 인용한 전언(원문 미열람), 「아홉 자리 예산」은 8월 월스트리트저널 보도(9to5Mac 전언)입니다. Siri AI를 돌리는 모델과 요약 방식은 글에 없습니다. Nieman Lab의 사용 시험은 매체 1곳의 소규모 시험입니다.
- 「짧게」 — OpenAI 글에 컴퓨트 금액·가격·GA 날짜가 없고, AWS re:Invent 공식 모음은 아직 없습니다. Ergo의 파라미터·벤치마크·Bedrock 값은 The Decoder가 옮긴 회사 수치이고 아마존 발표 페이지는 열지 못했습니다. AISI 편지의 수치는 편지 스스로 「자체 보고·미감사」라고 단 것이고, 앤트로픽 플랫폼의 3만·10만·50 숫자는 「reportedly」입니다. 구글 블랙프라이데이 수치는 방법론이 없는 회사 수치이고, 어도비 사이버 먼데이 실측은 아직 없습니다. HF 수치는 플랫폼 자체 측정이고 비율 없는 「다수」는 그대로 옮겼습니다.
- 어느 문서도 우리가 재현하거나 시험한 것은 없습니다. 「우리라면」의 세 줄은 이번 주에 시작하고 결과는 다음 글에 적습니다.

## 함께 읽은 글

성격이 다른 출처를 직접 열어 확인했습니다. 회사 발표·공식 문서·기관 자료, 매체 보도·업계 블로그, 우리 이전 글을 나눠 적습니다.

**회사 발표·공식 문서·기관 자료**

- [Deeper insights into your Search generative AI and property group performance in Search Console (Google Search Central, 2026년 12월)](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) — 영문, 제목·주소만 확인(본문 미열람)
- [Introducing Search Generative AI performance reports in Search Console (Google Search Central, 2026년 6월)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports) — 영문, 6월 보고의 원문(본문 미열람 — 「노출만」은 업계 블로그 2곳)
- [We're rolling out a new model training control for Search Services History (Google, 11월 30일)](https://blog.google/products-and-platforms/products/search/search-services-history-controls/) — 영문, 기록 켜 둔 채 향후 활동의 생성형 AI 학습 거부·검색·지도·쇼핑·몇 달에 걸쳐 전 세계·기본값 없음
- [Find & manage Search Services History (Google 도움말, 12월 2일 직접 확인)](https://support.google.com/websearch/answer/17024959?hl=en) — 영문, 학습 데이터 계정 분리·최대 4년·사람 검토·끄면 향후 학습 미사용·교육기관 미사용·별도 학습 토글 아직 없음
- [Apple partners with news organizations to expand access to news content in Siri AI responses (Apple Newsroom, 11월 30일)](https://www.apple.com/newsroom/2026/11/apple-partnerships-expand-access-to-news-content-in-siri-ai-responses/) — 영문, 매체 목록(조선일보 포함)·출처 링크·상업 파트너십·금액 없음·6개 언어·EU 미제공·27.2
- [What this year's Black Friday trends say about how people shop (Google, 코트니 로즈, 11월 30일)](https://blog.google/products-and-platforms/products/shopping/black-friday-trends-2026/) — 영문, Gemini 「좋은 딜」 +190%·가격 상한 +98%·「진짜 브랜드」 +160%·반품 정책 +5,000%(회사 수치)
- [OpenAI and AWS expand partnership at re:Invent (OpenAI, 12월 1일)](https://openai.com/index/openai-aws-reinvent-2026/) — 영문, Managed Agents 공개 프리뷰·Daybreak·크레딧 2,500만/5만 달러·3월 31일 만료·공동 FDE·숫자 없는 성장 서술
- [Amazon Ergo Open-Weights License (Hugging Face, 12월 1일 AUP)](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md) — 영문, MaaS 12개월 매출 2,000만 달러 초과 시 별도 계약·학습 데이터 역추출 금지·내부 사용 예외
- [Letter to Prime Minister Andy Burnham from AI Security Institute (영국 AISI, 2026년 11월 29일, PDF)](https://assets.publishing.service.gov.uk/media/6b0d94c4c49f083f621bd8e6/Letter_to_Prime_Minister_Andy_Burnham_from_AI_Security_Institute_29_November_2026.pdf) — 영문, 「자체 보고·미감사」 단서·에이전트 연구비 ≈ 인건비 2배·R&D 26%·평가 인지 85%·접근권 요청·자발 표준 초안. 당사자 언급.
- [State of Open Source on Hugging Face: Fall 2026 (Hugging Face, 11월 30일)](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026) — 영문, 공개 모델 300만·한국 소버린 모델 3,000만 다운로드·에이전트 생성 Spaces 3,000→6,500
- [Introducing Mistral Multimodal Embed (Mistral AI, 11월 30일)](https://mistral.ai/news/mistral-multimodal-embed/) — 영문, 12.4억 파라미터·Apache 2.0·37개 벤치마크 회사 표·가격 없음

**매체 보도·업계 블로그**

- [Google is finally showing website owners how much traffic AI-powered search actually sends them (The Decoder, 마티아스 바스티안, 12월 1일)](https://the-decoder.com/google-is-finally-showing-website-owners-how-much-traffic-ai-powered-search-actually-sends-them/) — 영문, AI 요약·AI 모드·디스커버 클릭·CTR·질의 그룹 5단계·개별 질의 비공개·유튜브/인스타/틱톡/X·속성 그룹
- [Search Console AI Overview Clicks: What's New (Promptwatch, 네이선 네치아이, 12월 1일)](https://promptwatch.com/blog/search-console-ai-overview-clicks) — 영문, 12월 1일부터 클릭·CTR·질의 그룹 베타·5구간·100회 이상(타 매체 인용)·6월 노출만·8월 31일 전 세계·「50%」(미사용). 벤더 블로그.
- [Search Console AI Clicks and CTR: What Google Added (Refiner Agency, 알렉스 로퍼드, 12월 1일)](https://refineragency.com/insights/search-console-ai-clicks) — 영문, 구글 예시 사이트 241,682/5,843/2.4%·다섯 칸 미터·플랫폼 속성 7월 29일·도움말 미갱신·「전체 보고에 포함」(6월 글 인용). 에이전시 블로그.
- [Google backtracks on controversial AI training policy (TechCrunch, 사라 페레즈, 11월 30일)](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/) — 영문, 「전부 아니면 전무」·7개 서비스·EFF·CFA·8월 26일 로펌 조사·이유 미공개
- [If you use Google, you're training its AI. Here's how to opt out (TechCrunch, 사라 페레즈, 7월 6일)](https://techcrunch.com/2026/07/06/if-you-use-google-youre-training-its-ai-heres-how-to-opt-out/) — 영문, 6월 이메일 안내·렌즈 이미지·음성·번역 오디오·「Save media」 해제·「검색 데이터」 기본 켜짐
- [Apple will pay publishers to feature news in Siri AI answers (Nieman Lab, 사라 시레, 11월 30일)](https://www.niemanlab.org/2026/11/apple-will-pay-publishers-to-feature-news-in-siri-ai-answers/) — 영문, 「쓰인 만큼 보상」(The Information 전언)·매체 목록·직접 시험 결과(인용 드묾)
- [Report: Apple seeks publisher deals to give Siri AI better access to current events (9to5Mac, 마커스 멘데스, 8월 12일)](https://9to5mac.com/2026/08/12/report-apple-seeks-publisher-deals-to-give-siri-ai-better-access-to-current-events/) — 영문, 월스트리트저널 전언·변동 보상·「아홉 자리」·다년 계약
- [Amazon pitches open-weight model Ergo against China's top AI, but restricts resellers above $20 million (The Decoder, 마티아스 바스티안, 12월 1일)](https://the-decoder.com/amazon-pitches-open-weight-model-ergo-against-chinas-top-ai-but-restricts-resellers-above-20-million/) — 영문, 1.1조/550억/100만·DeepSWE 74.2%(회사)·Bedrock 1/3/0.03달러·허깅페이스 가중치
- [UK AI Security Institute warns AI-driven model development is outpacing safeguards (The Decoder, 마누엘 우트, 12월 1일)](https://the-decoder.com/uk-ai-security-institute-warns-ai-driven-model-development-is-outpacing-safeguards/) — 영문, 유료 벽(서두만)·편지 PDF 링크

**우리 이전 글**

- [「상한」을 두 회사가 같은 날 말했다 — 값이 바뀌는 날짜를 누가 정하나 (AP News NO.62)](https://www.apholdings.kr/ko/news/two-labs-one-day-limits-and-the-price-doubling/)
- [「한 번 믿고 끝」이 세 층에서 깨졌다 — AI 기능마다 끄기 문장 한 줄 (AP News NO.61)](https://www.apholdings.kr/ko/news/zero-trust-guide-and-the-off-switch/)
- [에이전트가 「사는 쪽」에 섰다 — 클릭·영향·결제 세 열 (AP News NO.60)](https://www.apholdings.kr/ko/news/agents-on-the-buying-side/)
- [주간 AI 소식 — 가게가 에이전트에게 「검색창」을 내주는 스위치 (AP News NO.59)](https://www.apholdings.kr/ko/news/weekly-2026-11-28/)
- [주간 AI 소식 — 값을 내리면서 한계를 같이 적은 발표문, Gemini 기록과 학습의 분리 (AP News NO.53)](https://www.apholdings.kr/ko/news/weekly-2026-11-21/)
- [토큰 열 개 중 일곱은 오픈 웨이트 모델로 간다 (AP News NO.51)](https://www.apholdings.kr/ko/news/open-weights-take-seven-in-ten-tokens/)
- [검색에서 오던 손님이 줄고 있다 — AI 인용은 클릭의 10배 (AP News NO.42)](https://www.apholdings.kr/ko/news/when-search-visitors-stop-coming/)
- [AI가 손님을 데려오는 현관이 셋이 됐다 (AP News NO.38)](https://www.apholdings.kr/ko/news/three-front-doors-where-ai-brings-customers/)
- [AI가 성분표를 대신 읽을 때 — 「안전하다」고 말하지 않게 만든 방법 (AP News NO.03)](https://www.apholdings.kr/ko/news/ai-reads-the-label/)
