#!/usr/bin/env python3
"""SEO quick fixes v1 (2026-12-18). Idempotent: safe to run again after any rebuild.

1) Share preview: og:image (+ size, alt) and twitter:card on home, about, Hangeul Cubs and LIA (ko/en).
   Images in /media/og/ are crops of existing site art; no new text or claims.
2) Titles/descriptions with the words people search for (한글컵스, 한글 앱, learn Korean alphabet, AI 캐릭터).
3) sitemap.xml: add indexable AP News pages (articles and daily issues) that are missing.
   The daily news run may only write its own paths, so the sitemap falls behind; rerun this to catch up.
4) Alt text for content images on the ko/en home pages (the AP logo next to its own text stays alt="").

Run: python3 scripts/apply_seo_v1.py   (then python3 scripts/check_site.py)
"""
from pathlib import Path
from html import escape as e
import re

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://www.apholdings.kr'

OG = {
    'home':  ('/media/og/home.jpg', 'AP Holdings', 'AP Holdings'),
    'about': ('/media/og/about.jpg', 'AP Holdings', 'AP Holdings'),
    'cubs':  ('/media/og/cubs.jpg', '한글컵스 호랑이 4남매와 앱 화면', 'Hangeul Cubs — the four tiger siblings and the app screen'),
    'lia':   (None, 'AI 캐릭터 리아가 카메라 모니터에 비친 모습', 'AI character LIA on a camera monitor'),
}
LIA_IMG = {'ko': '/media/og/lia-ko.jpg', 'en': '/media/og/lia-en.jpg'}

# page -> (key, lang, new title or None, new description or None)
PAGES = {
    'index.html':          ('home', 'ko', None, None),
    'ko/index.html':       ('home', 'ko', None, None),
    'en/index.html':       ('home', 'en', None, None),
    'ko/about/index.html': ('about', 'ko', None, None),
    'en/about/index.html': ('about', 'en', None,
        'AP Holdings builds and runs food ingredient and nutrition lookup services, Korean-learning content, '
        'online games, AI character content and overseas sales of Korean products.'),
    'ko/products/cubs/index.html': ('cubs', 'ko',
        '한글컵스(Hangeul Cubs) — 호랑이 4남매와 배우는 한글 앱 | AP Holdings',
        '한글컵스는 호랑이 4남매와 모음·자음부터 받침까지 한글을 배우는 앱입니다. '
        '무료 71레슨, 영어·베트남어·프랑스어 힌트. App Store·Google Play.'),
    'en/products/cubs/index.html': ('cubs', 'en',
        'Hangeul Cubs — Learn the Korean Alphabet with Four Tiger Siblings | AP Holdings',
        'Learn to read Korean with Hangeul Cubs: four tiger siblings take you from your first vowels and '
        'consonants to batchim. 71 free lessons with English, Vietnamese and French hints, on iPhone and Android.'),
    'ko/products/lia/index.html': ('lia', 'ko',
        '리아(LIA) — 한국 문화를 소개하는 AI 캐릭터 | AP Holdings',
        '리아는 AP Holdings가 만든 AI 캐릭터입니다. 한국의 문화·장소·제품을 영어 숏폼으로 세계에 소개합니다. '
        '인스타그램·틱톡·블로그.'),
    'en/products/lia/index.html': ('lia', 'en',
        'LIA — An AI Character Introducing Korea | AP Holdings',
        "LIA is an AI-generated character by AP Holdings. She introduces Korea's culture, places and products "
        'to the world in English, on Instagram, TikTok and the blog.'),
}

# Home content images: src -> (ko alt, en alt). Matched by exact src, only where alt is empty.
HOME_ALTS = {
    '/media/gfx/safe_scene.jpg': ('휴대폰을 과자 봉지에 대고 성분을 확인하는 AP Safe 화면', 'AP Safe — checking a snack bag’s ingredients with a phone'),
    '/media/gfx/lw_waves.jpg': ('LAST WAVE 게임 화면 — 강남, 잠실 롯데타워, 균열 내부 웨이브', 'LAST WAVE — waves in Gangnam, at Jamsil Lotte Tower and inside the rift'),
    '/media/cubs/family.jpg': ('한글컵스 호랑이 4남매가 한옥 방에서 한글 글자 블록과 함께 있는 모습', 'Hangeul Cubs — four tiger siblings with Hangeul letter blocks in a hanok room'),
    '/media/lia/lia_hero_sq.jpg': ('AI 캐릭터 리아', 'LIA, an AI-generated character'),
    '/media/shop/01_dalba.jpg': ('달바 톤업 선크림 제품 사진', 'd’Alba tone-up sun cream product photo'),
    '/media/ap/hub-sports.jpg': ('농구 코트와 농구공 그림', 'Illustration of a basketball court and ball'),
    '/media/ap/hub-webtoon.svg': ('웹툰 말풍선 그림', 'Webtoon speech-bubble illustration'),
    '/media/news/korean-translation-context.webp': ('편의점 계산대에서 여행객이 직원과 이야기하는 모습', 'A traveler talking with a clerk at a convenience store counter'),
}


def meta_content(s, attr, key, value):
    """Replace content of <meta {attr}="{key}" content="..."> (multi-line safe)."""
    pat = re.compile(r'<meta %s="%s" content="[^"]*">' % (attr, re.escape(key)))
    tag = f'<meta {attr}="{key}" content="{e(value, quote=True)}">'
    return pat.sub(lambda m: tag, s, count=1) if pat.search(s) else s


def patch_head(s, key, lang, title, desc):
    head, sep, rest = s.partition('</head>')
    if not sep:
        return s
    if title:
        head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(title)}</title>', head, count=1, flags=re.S)
        head = meta_content(head, 'property', 'og:title', title)
    else:
        # keep og:title equal to the page title
        t = re.search(r'<title>(.*?)</title>', head, re.S)
        if t:
            head = meta_content(head, 'property', 'og:title', re.sub(r'&amp;', '&', t.group(1)))
    if desc:
        head = meta_content(head, 'name', 'description', desc)
        head = meta_content(head, 'property', 'og:description', desc)
    img, alt_ko, alt_en = OG[key]
    img = img or LIA_IMG[lang]
    alt = alt_ko if lang == 'ko' else alt_en
    head = re.sub(r'<meta (?:property="og:image(?::[a-z]+)?"|name="twitter:card")[^>]*>', '', head)
    tags = (f'<meta property="og:image" content="{ORIGIN}{img}">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="{e(alt, quote=True)}">'
            '<meta name="twitter:card" content="summary_large_image">')
    anchor = re.search(r'<meta property="og:locale" content="[^"]*">', head) or re.search(r'<meta property="og:url" content="[^"]*">', head)
    head = head[:anchor.end()] + tags + head[anchor.end():] if anchor else head + tags
    return head + sep + rest


def patch_alts(s, lang):
    def fix(m):
        tag = m.group(0)
        src = re.search(r'src="([^"]+)"', tag)
        if not src or src.group(1) not in HOME_ALTS or 'alt=""' not in tag:
            return tag
        alt = HOME_ALTS[src.group(1)][0 if lang == 'ko' else 1]
        return tag.replace('alt=""', f'alt="{e(alt, quote=True)}"', 1)
    return re.sub(r'<img\b[^>]*>', fix, s)


def indexable(page):
    if not page.is_file():
        return False
    head = page.read_text(encoding='utf-8', errors='ignore').split('</head>')[0]
    return 'noindex' not in head and 'http-equiv="refresh"' not in head


def sync_sitemap(root=ROOT):
    sm = root / 'sitemap.xml'
    text = sm.read_text()
    have = set(re.findall(r'<loc>([^<]+)</loc>', text))
    add = []
    for lang in ('ko', 'en'):
        news = root / lang / 'news'
        if not news.is_dir():
            continue
        for d in sorted(news.iterdir()):
            if d.name == 'daily' or not d.is_dir():
                continue
            url = f'{ORIGIN}/{lang}/news/{d.name}/'
            if url not in have and indexable(d / 'index.html'):
                lastmod = re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})', (d / 'index.html').read_text())
                add.append((url, lastmod.group(1) if lastmod else None))
    daily = root / 'ko' / 'news' / 'daily'
    if daily.is_dir():
        for d in sorted(daily.iterdir()):
            if re.fullmatch(r'\d{4}-\d{2}-\d{2}', d.name):
                url = f'{ORIGIN}/ko/news/daily/{d.name}/'
                if url not in have and indexable(d / 'index.html'):
                    add.append((url, d.name))
    if add:
        block = ''.join(f'<url><loc>{u}</loc>' + (f'<lastmod>{m}</lastmod>' if m else '') + '</url>' for u, m in add)
        sm.write_text(text.replace('</urlset>', block + '</urlset>', 1))
    return [u for u, _ in add]


def apply(root=ROOT):
    changed = []
    for rel, (key, lang, title, desc) in PAGES.items():
        p = root / rel
        if not p.is_file():
            continue
        s = p.read_text(encoding='utf-8')
        n = patch_head(s, key, lang, title, desc)
        if rel in ('ko/index.html', 'en/index.html'):
            n = patch_alts(n, lang)
        if n != s:
            p.write_text(n, encoding='utf-8')
            changed.append(rel)
    added = sync_sitemap(root)
    print(f'SEO v1: pages changed {len(changed)} {changed} · sitemap +{len(added)}')
    for u in added:
        print('  +', u)
    return changed, added


if __name__ == '__main__':
    apply()
