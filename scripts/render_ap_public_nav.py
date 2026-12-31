#!/usr/bin/env python3
"""Render committed static public headers. Run explicitly; do not change Pages workflow."""
from html import escape
from pathlib import Path
import re,sys

LANGS={
 "ko":("한국어","홈","툰메이트","메뉴","언어","뉴스","회사 소개","관리자","사이트맵",("인텔리전스","게임","교육","엔터테인먼트","쇼핑","스포츠","플레이"),"툰메이트 읽기","툰메이트 연재 중"),
 "en":("English","Home","ToonMate","Menu","Language","News","About","Admin","Sitemap",("Intelligence","Games","Education","Entertainment","Shop","Sports","Play"),"Read ToonMate","ToonMate is publishing original webtoons in Korean and English."),
 "fr":("Français","Accueil","ToonMate","Menu","Langue","Actualités","À propos","Administration","Plan du site",("Intelligence","Jeux","Éducation","Divertissement","Boutique","Sports","Jouer"),"Lire ToonMate","Les webtoons originaux de ToonMate sont en cours de publication en coréen et en anglais."),
 "vi":("Tiếng Việt","Trang chủ","ToonMate","Menu","Ngôn ngữ","Tin tức","Giới thiệu","Quản trị","Sơ đồ trang",("Trí tuệ","Trò chơi","Giáo dục","Giải trí","Cửa hàng","Thể thao","Chơi"),"Đọc ToonMate","ToonMate đang đăng tải các webtoon gốc bằng tiếng Hàn và tiếng Anh."),
 "ja":("日本語","ホーム","ToonMate","メニュー","言語","ニュース","会社概要","管理","サイトマップ",("インテリジェンス","ゲーム","教育","エンタメ","ショップ","スポーツ","プレイ"),"ToonMateを読む","ToonMateはオリジナルウェブトゥーンを韓国語と英語で連載中です。"),
 "zh-cn":("简体中文","首页","ToonMate","菜单","语言","新闻","关于我们","管理","网站地图",("智能","游戏","教育","娱乐","商店","体育","游玩"),"阅读 ToonMate","ToonMate 原创网络漫画正在连载，提供韩语和英语版本。"),
}
CSS='<link rel="stylesheet" href="/assets/v2/ap-public-nav.css?v=1">'
TOON="/ko/webtoon/"
HEADER=re.compile(r'<header\b[^>]*class="[^"]*\bsite-header\b[^"]*"[^>]*>[\s\S]*?</header>',re.I)
CUR=re.compile(r'<a\b(?P<attrs>[^>]*)>(?P<label>.*?)(?:</a>)',re.S|re.I)
FAMILIES=("about","intelligence","games","edu","entertainment","shop","sports","news","sitemap","ir","products","brand","webtoon")
def link(path,label,current="",css="",lang=""):
    return f'<a href="{escape(path,quote=True)}"'+(f' class="{css}"' if css else '')+(f' lang="{lang}"' if lang else '')+(' aria-current="page"' if current==path else '')+f'>{escape(label)}</a>'
def shared(locale,path,original=""):
    native,home,toon,menu,language,news,about,admin,maplabel,services,*_=LANGS[locale]
    # One set of semantic links is used at all breakpoints. Menus are native details with no JS dependency.
    root=f"/{locale}/"; category=dict(zip(("intelligence","games","edu","entertainment","shop","sports"),services))
    service=[(root+k+"/",v) for k,v in category.items()]+[("/play/",services[-1])]
    primary=[(root,home),(TOON,toon),(root+"news/",news),(root+"about/",about)]
    utilities=[(root+"sitemap/",maplabel),("/admin/",admin)]
    kept={u for u,_ in primary+service+utilities}|{"/"+l+"/" for l in LANGS}
    retained=[]
    for m in CUR.finditer(original):
        h=re.search(r'\bhref="([^"]+)"',m["attrs"])
        if not h: continue
        u=h[1]
        if u in kept or u in ("/","/ko/webtoon/") or u.startswith("#"): continue
        label=re.sub(r"<[^>]+>","",m["label"]).strip()
        if label and u.startswith(("/", "https://")):
            retained.append((u,label)); kept.add(u)
    categories="".join("<li>"+link(u,t,path)+"</li>" for u,t in service+primary[2:]+utilities)
    categories+="".join('<li class="ap-nav-morelinks">'+link(u,t,path)+"</li>" for u,t in retained)
    languages="".join("<li>"+link("/"+l+"/",v[0],"/"+locale+"/",lang=l)+"</li>" for l,v in LANGS.items())
    brand=f'<a class="ap-nav-brand" href="{root}" aria-label="AP Holdings"><img src="/img/ap_mark.png" alt="" width="29" height="14">AP HOLDINGS</a>'
    nav=link(root,home,path)+link(TOON,toon,css="ap-nav-feature")+link(root+"news/",news,path)+link(root+"about/",about,path)
    nav+=f'<details><summary>{escape(menu)}</summary><ul class="ap-nav-pop">{categories}</ul></details>'
    return (f'<header class="site-header ap-public-nav" data-ap-nav="v1"><div class="ap-nav-shell">{brand}'
        f'<nav class="ap-nav-primary" aria-label="{escape(menu)}">{nav}</nav>'
        f'<details><summary aria-label="{escape(language)}: {escape(native)}">{locale.upper()}</summary><ul class="ap-nav-pop">{languages}</ul></details></div></header>')
JOURNEY={
 "ko":("앱·서비스 찾기","툰메이트 읽기","제작·협업 문의"),
 "en":("Find apps and services","Read ToonMate","Ask about a project"),
 "fr":("Trouver des applications et services","Lire ToonMate","Parler de votre projet"),
 "vi":("Tìm ứng dụng và dịch vụ","Đọc ToonMate","Trao đổi về dự án"),
 "ja":("アプリ・サービスを探す","ToonMateを読む","制作・協業の相談"),
 "zh-cn":("查找应用与服务","阅读 ToonMate","咨询制作与合作"),
}
def hero(locale,m):
    _,_,_,_,_,_,_,_,_,_,_,sub=LANGS[locale]
    first,read,ask=JOURNEY[locale]
    service="#app-picks" if locale=="ko" else "#businesses"
    contact="#b2b-app-service" if locale=="ko" else "#contact"
    return ('<div class="actions ap-home-journey">'+link(service,first,css="button primary")+
       link(TOON,read,css="button ghost ap-journey-toon")+link(contact,ask,css="button ghost")+
       '</div><p class="ap-home-toon">'+escape(sub)+'</p>'+
       m[0].replace('class="actions"','class="actions ap-home-secondary"',1))
def header_with_css(html,locale,path):
    # Supports rerender from exact baseline; never inject twice.
    if 'data-ap-nav="v1"' in html: return html
    m=HEADER.search(html)
    if not m: return None
    h=shared(locale,path,m[0])
    return (html[:m.start()]+h+html[m.end():]).replace("</head>",CSS+"</head>",1)
def write(root,rel,s):
    f=root/rel; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(s,encoding="utf-8")
def render(base,dest):
    seen=[]
    for sz in LANGS:
        for f in sorted((base/sz).rglob("index.html")):
            parts=f.relative_to(base).parts
            if len(parts)>2 and (parts[1] not in FAMILIES or parts[1]=="news" and len(parts)>3): continue
            # never alter legal/security artifacts embedded under a product route
            if any(part.lower() in {"privacy","legal","terms","support","auth","account","admin","newsletter","newsletters","daily"} for part in parts[1:-1]): continue
            if len(parts)>4: continue
            rel=f.relative_to(base); path="/"+rel.parent.as_posix()+"/"; text=f.read_text()
            out=header_with_css(text,sz,path)
            if out is None: continue
            if len(parts)==2:
                hero_actions=re.compile(r'<div class="actions">[\s\S]*?</div>')
                out,n=hero_actions.subn(lambda m:hero(sz,m),out,count=1)
                if n!=1: raise RuntimeError("No existing hero actions for "+str(rel))
            if str(rel)=="ko/index.html":
                out=out.replace("AP 오리지널 웹툰 「다음컷」을 한 편씩 연재합니다.","AP 오리지널 웹툰을 한국어와 영어로 연재하고 있어요.")
                out=out.replace("웹툰 · 첫 연재 준비 중","웹툰 · 연재 중").replace("툰메이트 · 다음컷","툰메이트")
            write(dest,rel,out); seen.append(str(rel))
    return seen

def landmarks(base,dest):
    # Keep only the existing public reader destination. Do not create a translated webtoon wrapper URL.
    rel="ko/webtoon/index.html"; f=dest/rel; t=f.read_text()
    t=t.replace("다음컷","툰메이트").replace("첫 연재를 준비 중입니다.","현재 한국어와 영어로 연재 중입니다.")
    t=t.replace("첫 연재 준비 중","툰메이트 연재 중").replace(
      "공개가 시작되면 이곳에서 작품과 새 회차를 만나보실 수 있어요.",
      'AP 오리지널 웹툰을 한국어와 영어로 연재 중입니다.</p><p lang="en">ToonMate is publishing original webtoons in Korean and English.')
    write(dest,rel,t)
    # Committed /en/entertainment/ was metadata-only; keep the exact URL and extant product routes.
    rel="en/entertainment/index.html"; raw=(base/rel).read_text()
    if "<body" not in raw:
        ref=(base/"en/index.html").read_text()
        footer=re.search(r"<footer\b[\s\S]*?</footer>",ref)[0]
        title='<main id="main" class="ap-home-entry"><h1>Entertainment</h1><p>Meet the characters and stories created by AP Holdings.</p>'
        cards='<ul><li>'+link("/en/products/lia/","Lia")+'</li><li>'+link("/en/products/cubs/","Hangeul Cubs")+'</li><li>'+link(TOON,"Read ToonMate")+'</li></ul></main>'
        assets=''.join(re.findall(r"<link[^>]+stylesheet[^>]*>|<script[^>]+site\.js[^>]*></script>",ref))
        write(dest,rel,raw+assets+CSS+'</head><body id="top"><a class="skip" href="#main">Skip to content</a>'+shared("en","/en/entertainment/")+title+cards+footer+'</body></html>\n')
    # Root is a compact locale gateway, not a second corporate homepage; keep the old footer and every former section's logical route.
    raw=(base/"index.html").read_text()
    h=HEADER.search(raw); f=re.search(r"</main>",raw)
    roots=[("businesses","/ko/#businesses","사업 분야"),("portfolio","/ko/#app-picks","앱과 서비스"),("decision","/ko/intelligence/","인텔리전스"),("commerce","/ko/shop/","쇼핑"),("games","/ko/games/","게임"),
           ("philosophy","/ko/about/","회사 소개"),("global","/ko/ir/","글로벌·IR"),("about","/ko/about/","회사 소개"),("lab","/ko/lab/","랩"),("contact","/ko/#contact","문의"),("safelist","/ko/products/safe/","세이프리스트"),("flow","/ko/about/","회사 소개"),("data","/ko/#businesses","사업 분야"),("safe-motion","/ko/products/safe/","AP Safe"),("select-motion","/ko/products/select/","AP Select")]
    # Public link routes are retained as links, not automatic navigation/firing two landing events.
    locales="".join(link("/"+l+"/",v[0]+(" 홈페이지" if l=="ko" else ""),lang=l) for l,v in LANGS.items())
    fallback="".join('<li id="legacy-'+k+'">'+link(u,label)+'</li>' for k,u,label in roots)
    gateway='<main id="main" class="ap-home-entry"><h1>AP Holdings</h1><p>원하는 언어의 공식 홈페이지로 이동하세요.</p><nav aria-label="홈페이지 언어 선택" class="ap-entry-locales">'+locales+'</nav><p>'+link(TOON,"툰메이트 읽기",css="button ghost")+'</p><details><summary>기존 페이지 바로가기</summary><ul>'+fallback+'</ul></details></main>'
    # Small location enhancement: only recognized historical hashes, same-origin fixed URL, no general redirects.
    legacy_script="""<script defer src="/assets/v2/ap-public-root-anchors.js?v=1"></script>"""
    root=(raw[:h.start()]+shared("ko","/")+gateway+raw[f.end():]).replace("</head>",CSS+legacy_script+"</head>",1)
    write(dest,"index.html",root)
    write(dest,"assets/v2/ap-public-root-anchors.js",'''(() => {
 const key = window.location.hash.slice(1);
 const node = document.getElementById("legacy-" + key);
 if (!node) return;
 node.closest("details").open = true;
 node.scrollIntoView({block:"nearest"});
})();'''+"\n")
    return ["ko/webtoon/index.html","en/entertainment/index.html","index.html"]

if __name__=="__main__":
    if len(sys.argv)!=3: raise SystemExit("usage: render_ap_public_nav.py BASE_DIR DEST_DIR")
    for key in render(Path(sys.argv[1]),Path(sys.argv[2])): print(key)
    for key in landmarks(Path(sys.argv[1]),Path(sys.argv[2])): print(key)
