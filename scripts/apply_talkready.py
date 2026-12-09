"""Render the Mac download page; only a verified release enables its download."""
from pathlib import Path
import hashlib
import html
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def apply():
    manifest = json.loads((ROOT / 'downloads/talkready/release.json').read_text())
    available = manifest.get('status') == 'available'
    if available:
        assert manifest.get('developerIDVerified') is True and manifest.get('notarizationAccepted') is True
        url = manifest.get('url', '')
        assert re.fullmatch(r'/downloads/talkready/TalkReadyMac-[0-9.]+\.zip', url)
        file = ROOT / url.lstrip('/')
        assert file.is_file() and not file.is_symlink()
        assert hashlib.sha256(file.read_bytes()).hexdigest() == manifest.get('sha256')
    template = (ROOT / 'ko/index.html').read_text()
    header = re.search(r'<header\b.*?</header>', template, re.S).group(0)
    footer = re.search(r'<footer\b.*?</footer>', template, re.S).group(0)
    download = ('<a class="button primary" download href="' + html.escape(manifest['url'], quote=True) + '">Mac용 다운로드</a>') if available else '<span class="download-pending" role="status">Mac 설치 파일 배포 준비 중</span>'
    checksum = ('<p class="checksum">SHA-256: <code>' + html.escape(manifest['sha256']) + '</code></p>') if available else ''
    page = '''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>토크레디 Mac — 회의에서 바로 쓰는 영어 | AP Holdings</title><meta name="description" content="영어와 한국어를 함께 읽고, 필요한 발언만 AI에 물어보세요. 토크레디 Mac 회의 도우미."><link rel="canonical" href="https://www.apholdings.kr/ko/products/talkready/"><link rel="stylesheet" href="/assets/v2/site.css?v=2.41-ir12"><link rel="icon" href="/favicon.svg"><meta name="theme-color" content="#f6f7fb"><style>
body{background:#f6f7fb;color:#172338}.tr{max-width:1080px;margin:auto;padding:64px 24px}.tr h1{font-size:clamp(42px,7vw,72px);letter-spacing:-.04em;line-height:1.08;margin:16px 0}.tr h2{font-size:26px;line-height:1.35}.tr p,.tr li{font-size:18px;line-height:1.75}.tr-hero{display:grid;grid-template-columns:1fr 190px;gap:40px;align-items:center}.tr-icon{width:180px;height:180px;border-radius:38px}.tr-eyebrow{color:#485fd1;font-weight:700;letter-spacing:.12em}.tr-lead{max-width:700px;color:#4b586e}.tr-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:48px 0}.tr-card,.tr-install{padding:28px;background:white;border:1px solid #dde1ed;border-radius:22px}.tr-card p{font-size:16px;margin-bottom:0}.tr-card .num{color:#5264d2;font-weight:700}.tr-install{background:#edf0ff}.tr-install h2{margin-top:0}.tr small{display:block;font-size:14px;line-height:1.7;color:#566176;margin-top:16px}.download-pending{display:inline-block;padding:14px 22px;border-radius:12px;background:#dce2ed;color:#33415b;font-weight:700}.tr-links{display:flex;gap:24px;flex-wrap:wrap;margin-top:24px}.checksum{font-size:12px!important;overflow-wrap:anywhere}a:focus-visible{outline:3px solid #4c61d9;outline-offset:5px}@media(max-width:760px){.tr{padding:36px 20px}.tr-hero{grid-template-columns:1fr}.tr-icon{width:100px;height:100px;grid-row:1}.tr-grid{grid-template-columns:1fr;gap:14px}.tr p,.tr li{font-size:17px}}
</style></head><body><a class="skip" href="#main">본문으로 이동</a>''' + header + '''<main id="main" class="tr"><section class="tr-hero"><div><div class="tr-eyebrow">TALKREADY FOR MAC</div><h1>읽고, 이해하고.<br>내 말로 답하세요.</h1><p class="tr-lead">회의의 영어 원문과 한국어 번역을 한 화면에. 필요한 질문을 직접 고르고, AI 검수와 발언 추천을 참고하세요.</p><a class="button primary" href="#download">Mac 다운로드 안내</a></div><img class="tr-icon" src="/downloads/talkready/app-icon.png" alt="토크레디 앱 아이콘" width="180" height="180"></section><section class="tr-grid" aria-label="Mac 주요 기능"><article class="tr-card"><span class="num">01</span><h2>큰 글자의 한영 자막</h2><p>Mac의 음성 인식·번역을 사용합니다. 마이크는 직접 시작할 때만 켜며, 직접 입력으로도 번역할 수 있습니다.</p></article><article class="tr-card"><span class="num">02</span><h2>필요한 질문만 AI에</h2><p>계정 로그인과 이용 권한 확인 후 선택한 텍스트의 검수·답변을 요청합니다. 수동형과 범위 동의 후 자동형을 선택합니다.</p></article><article class="tr-card"><span class="num">03</span><h2>자료와 회의를 구분</h2><p>로컬 자료를 참고하고 회의의 합의·할 일을 초안으로 정리합니다. 자료 내용이 실제 합의로 확정되지는 않습니다.</p></article></section><section id="download" class="tr-install"><h2>Mac용 토크레디</h2><p>Apple Silicon Mac · macOS 26 이상</p>''' + download + '''<small>기본 번역 언어 모델은 처음 사용할 때 준비해야 할 수 있습니다. AI는 인터넷·기존 AP 계정·별도 이용 권한이 필요하며, 기본 번역은 AI 연결 없이도 사용할 수 있습니다. 현재 버전은 새 계정 가입과 기기 간 회의 기록 동기화를 제공하지 않습니다.</small>''' + checksum + '''</section><section><h2>시작하기 전에</h2><p>실제 회의에서 음성을 처리하기 전 참석자에게 알리고 필요한 동의를 받아주세요. AI 결과는 초안이므로 날짜·금액·조건·담당자를 원문과 대조해 확인하세요.</p><p>음성 원본을 AI에 보내지 않습니다. AI 검수에 선택한 텍스트는 AP 서버를 거쳐 OpenAI로 전송됩니다. 로그인만으로 자동 전송이 시작되지는 않습니다.</p><div class="tr-links"><a href="/talkready_privacy.html">개인정보 처리 안내</a><a href="mailto:alfred.park@apholdings.kr?subject=TalkReady%20support">이용 문의</a></div></section></main>''' + footer + '</body></html>'
    target = ROOT / 'ko/products/talkready/index.html'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page)
    home = ROOT / 'ko/index.html'
    current = re.sub(r'<section\b[^>]*data-talkready-home.*?</section>', '', home.read_text(), flags=re.S)
    card = '<section class="section" data-talkready-home><div class="wrap"><p class="eyebrow">TALKREADY FOR MAC</p><h2>회의의 영어를 읽고, 내 말로 답하세요.</h2><p>영어·한국어 자막과 선택형 AI 검수. Apple Silicon Mac · macOS 26 이상.</p><a class="button primary" href="/ko/products/talkready/">TalkReady Mac '+('다운로드' if available else '배포 안내')+'</a></div></section>'
    assert '</main>' in current
    home.write_text(current.replace('</main>', card+'</main>', 1))


if __name__ == '__main__':
    apply()
