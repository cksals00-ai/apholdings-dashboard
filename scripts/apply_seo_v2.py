#!/usr/bin/env python3
"""SEO v2 — global search (2026-12-18). Idempotent: safe to run again after any rebuild.
Runs after apply_seo_v1.py.

Decisions by Alfred (2026-12-18):
  1) Open French, Vietnamese, Japanese and Chinese pages to search.
  2) Reach overseas searchers through product names: Hangeul Cubs and LIA.
  3) Make the company name (AP Holdings / A.P Holdings / 에이피홀딩스) findable.

What this does:
  A) robots.txt: stop blocking /fr/ /vi/ /ja/ /zh-cn/.
  B) Opens a core set of pages in those languages (home, about, edu, entertainment,
     Hangeul Cubs, LIA): robots index,follow and titles in the page's language.
     Their AI-translation notice stays on the page. AP News translations stay noindex.
  C) hreflang: every language version of the core pages lists all six versions
     (x-default = English). Also links ko/en of the memorial-video page.
  D) sitemap.xml: adds the opened pages (and the en memorial-video page).
  E) Structured data: Organization with the company's name forms and its YouTube channel,
     WebSite (site name) on the home pages, MobileApplication on the Hangeul Cubs pages.
  F) Hangeul Cubs: the "Fully offline" chip now matches the page footer and the Korean page
     (lessons on the device, videos need internet).

Run: python3 scripts/apply_seo_v2.py   (then python3 scripts/check_site.py)
"""
from pathlib import Path
from datetime import date
from html import escape as e, unescape
import json
import re

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://www.apholdings.kr'
TODAY = date.today().isoformat()

LANGS = ['ko', 'en', 'fr', 'vi', 'ja', 'zh-cn']
HREFLANG = {'ko': 'ko', 'en': 'en', 'fr': 'fr', 'vi': 'vi', 'ja': 'ja', 'zh-cn': 'zh-CN'}
OPENED = ['fr', 'vi', 'ja', 'zh-cn']
CORE = ['', 'about/', 'edu/', 'entertainment/', 'products/cubs/', 'products/lia/']

ORG_ID = ORIGIN + '/#organization'
ORG_NAMES = ['A.P Holdings', '에이피홀딩스']
ORG_SAME_AS = ['https://www.youtube.com/@APHoldings']

# Titles for the opened pages, in each page's language (None = keep).
TITLES = {
    'about/': {
        'ko': '회사 소개 — 에이피홀딩스(AP Holdings)',
        'en': 'About AP Holdings (A.P Holdings)',
        'fr': 'À propos d’AP Holdings (A.P Holdings)',
        'vi': 'Giới thiệu AP Holdings (A.P Holdings)',
        'ja': 'AP Holdings（A.P Holdings）について',
        'zh-cn': '关于 AP Holdings（A.P Holdings）',
    },
    'edu/': {
        'fr': 'Éducation — AP Holdings', 'vi': 'Giáo dục — AP Holdings',
        'ja': '教育 — AP Holdings', 'zh-cn': '教育 — AP Holdings',
    },
    'entertainment/': {
        'fr': 'Divertissement — AP Holdings', 'vi': 'Giải trí — AP Holdings',
        'ja': 'エンターテインメント — AP Holdings', 'zh-cn': '娱乐 — AP Holdings',
    },
    'products/cubs/': {
        'fr': 'Hangeul Cubs — apprendre l’alphabet coréen avec quatre tigres | AP Holdings',
        'vi': 'Hangeul Cubs — học bảng chữ cái tiếng Hàn cùng bốn anh em hổ | AP Holdings',
        'ja': 'Hangeul Cubs — 4匹のトラと学ぶハングルアプリ | AP Holdings',
        'zh-cn': 'Hangeul Cubs — 和四只小老虎一起学韩文字母 | AP Holdings',
    },
    'products/lia/': {
        'fr': 'LIA — un personnage IA qui fait découvrir la Corée | AP Holdings',
        'vi': 'LIA — nhân vật AI giới thiệu Hàn Quốc | AP Holdings',
        'ja': 'LIA — 韓国を紹介するAIキャラクター | AP Holdings',
        'zh-cn': 'LIA — 介绍韩国的AI角色 | AP Holdings',
    },
}

# Hangeul Cubs "offline" chip, matched to the Korean page: 기기 내 학습 · 영상은 인터넷 필요
OFFLINE = {
    'en': ('Fully offline', 'On-device lessons · videos need internet'),
    'fr': ('Entièrement hors ligne', 'Leçons sur l’appareil · vidéos avec Internet'),
    'vi': ('Hoàn toàn ngoại tuyến', 'Học trên máy · video cần Internet'),
    'ja': ('完全オフライン対応', '端末内で学習・動画はインターネットが必要'),
    'zh-cn': ('完全离线', '设备内学习 · 视频需联网'),
}

CUBS_APP = {
    'App Store': 'https://apps.apple.com/app/id6803749436',
    'Google Play': 'https://play.google.com/store/apps/details?id=com.aplocalift.hangeulcubs',
}

LD_RE = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def page(lang, path):
    return ROOT / lang / path / 'index.html'


def url(lang, path):
    return f'{ORIGIN}/{lang}/{path}'


def read(p):
    return p.read_text(encoding='utf-8')


def write(p, s, old):
    if s != old:
        p.write_text(s, encoding='utf-8')
        return 1
    return 0


def set_hreflang(s, links):
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]*">', '', s)
    tags = ''.join(f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in links)
    m = re.search(r'<link rel="canonical" href="[^"]*">', s)
    if not m:
        raise SystemExit('no canonical link')
    return s[:m.end()] + tags + s[m.end():]


def set_title(s, title):
    old = re.search(r'<title>(.*?)</title>', s, re.S)
    s = s.replace(old.group(0), f'<title>{e(title, quote=False)}</title>', 1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")',
               lambda m: m.group(1) + e(title) + m.group(2), s, count=1)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")',
               lambda m: m.group(1) + e(title) + m.group(2), s, count=1)
    return s


def ld_blocks(s):
    out = []
    for m in LD_RE.finditer(s):
        try:
            out.append((m, json.loads(m.group(1))))
        except ValueError:
            out.append((m, None))
    return out


def dump(obj):
    return json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')


def upgrade_org(s):
    """Add the company's name forms, an @id and its YouTube channel to the Organization block."""
    for m, data in ld_blocks(s):
        if isinstance(data, dict) and data.get('@type') == 'Organization' and data.get('name') == 'AP Holdings':
            new = dict(data)
            new['@id'] = ORG_ID
            names = list(new.get('alternateName') or [])
            for n in ORG_NAMES:
                if n not in names:
                    names.append(n)
            new['alternateName'] = names
            same = list(new.get('sameAs') or [])
            for u in ORG_SAME_AS:
                if u not in same:
                    same.append(u)
            new['sameAs'] = same
            if new != data:
                s = s.replace(m.group(0), f'<script type="application/ld+json">{dump(new)}</script>', 1)
            return s
    return s


def add_ld(s, kind, obj):
    for m, data in ld_blocks(s):
        if isinstance(data, dict) and data.get('@type') == kind:
            if data != obj:
                s = s.replace(m.group(0), f'<script type="application/ld+json">{dump(obj)}</script>', 1)
            return s
    return s.replace('</head>', f'<script type="application/ld+json">{dump(obj)}</script></head>', 1)


def website_ld():
    return {
        '@context': 'https://schema.org', '@type': 'WebSite', '@id': ORIGIN + '/#website',
        'name': 'AP Holdings', 'alternateName': ['A.P Holdings', '에이피홀딩스', 'apholdings.kr'],
        'url': ORIGIN + '/', 'publisher': {'@id': ORG_ID},
        'inLanguage': ['ko', 'en', 'fr', 'vi', 'ja', 'zh-CN'],
    }


def cubs_ld(lang, s):
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    desc = unescape(d.group(1)) if d else ''
    return {
        '@context': 'https://schema.org', '@type': 'MobileApplication',
        'name': 'Hangeul Cubs', 'alternateName': '한글컵스',
        'url': url(lang, 'products/cubs/'),
        'description': desc,
        'applicationCategory': 'EducationalApplication',
        'operatingSystem': 'iOS, Android',
        'installUrl': list(CUBS_APP.values()),
        'sameAs': list(CUBS_APP.values()) + ['https://www.youtube.com/@hangeulcubs'],
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
        'publisher': {'@id': ORG_ID},
    }


def robots():
    p = ROOT / 'robots.txt'
    old = read(p)
    lines = [l for l in old.splitlines() if l.strip() not in {f'Disallow: /{l2}/' for l2 in OPENED}]
    return write(p, '\n'.join(lines) + '\n', old)


def sitemap(urls):
    p = ROOT / 'sitemap.xml'
    old = read(p)
    s = old
    have = set(re.findall(r'<loc>([^<]+)</loc>', s))
    add = ''.join(f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>' for u in urls if u not in have)
    if add:
        s = s.replace('</urlset>', add + '</urlset>', 1)
    return write(p, s, old)


def apply():
    changed = robots()
    to_sitemap = []
    for path in CORE:
        cluster = [(HREFLANG[l], url(l, path)) for l in LANGS if page(l, path).exists()]
        cluster.append(('x-default', url('en', path)))
        for lang in LANGS:
            p = page(lang, path)
            if not p.exists():
                continue
            old = read(p)
            s = set_hreflang(old, cluster)
            if lang in OPENED:
                s = re.sub(r'<meta name="robots" content="noindex,follow">',
                           '<meta name="robots" content="index,follow">', s)
                to_sitemap.append(url(lang, path))
            t = TITLES.get(path, {}).get(lang)
            if t:
                s = set_title(s, t)
            s = upgrade_org(s)
            if path == '':
                s = add_ld(s, 'WebSite', website_ld())
            if path == 'products/cubs/':
                s = add_ld(s, 'MobileApplication', cubs_ld(lang, s))
                if lang in OFFLINE:
                    a, b = OFFLINE[lang]
                    s = s.replace(f'<span>{a}</span>', f'<span>{e(b, quote=False)}</span>')
            changed += write(p, s, old)

    # Root page is a copy of /ko/ (canonical /ko/): same hreflang cluster and site name.
    p = ROOT / 'index.html'
    old = read(p)
    s = set_hreflang(old, [(HREFLANG[l], url(l, '')) for l in LANGS] + [('x-default', url('en', ''))])
    s = upgrade_org(s)
    s = add_ld(s, 'WebSite', website_ld())
    changed += write(p, s, old)

    # Memorial video: ko/en pair, en version into the sitemap.
    mv = 'entertainment/memorial-video/'
    if page('ko', mv).exists() and page('en', mv).exists():
        pair = [('ko', url('ko', mv)), ('en', url('en', mv)), ('x-default', url('en', mv))]
        for lang in ('ko', 'en'):
            p = page(lang, mv)
            old = read(p)
            changed += write(p, set_hreflang(old, pair), old)
            if 'noindex' not in old:
                to_sitemap.append(url(lang, mv))

    changed += sitemap(to_sitemap)
    print(f'apply_seo_v2: {changed} files changed')
    return changed


if __name__ == '__main__':
    apply()
