"""Idempotently attach AP's shared, public-page-only measurement tag."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parent.parent
TAG='<script defer data-ap-analytics src="https://www.apholdings.kr/analytics/ap-analytics.js?v=20261029-counter1"></script>'
BLOCK={'admin','auth','checkout','cart','submit','qna','support','docs','tests','_backup_20260919','_to_delete','site-source','newsletters','.git'}
main=(ROOT/'CNAME').read_text().strip()=='www.apholdings.kr'
# Only these seven static homepage landings need a versioned consent-scoped tag.
HOME_ROUTES={'index.html','ko/index.html','en/index.html','fr/index.html','vi/index.html','ja/index.html','zh-cn/index.html'}
HOME_TAG=TAG.replace('v=20261029-counter1','v=20261219-ap-home-consent1')
count=0
for p in ROOT.rglob('*.html'):
 rel=p.relative_to(ROOT)
 # Completed issue/preview bytes are signed by newsletter handoff validation.
 if re.match(r'^ko/news/daily/(?:[0-9]{4}-[0-9]{2}-[0-9]{2}|preview)(?:/|$)',rel.as_posix()): continue
 if any(x in BLOCK or x.startswith('_backup') for x in rel.parts): continue
 if main and rel.parts[0] not in {'ko','en','ja','vi','fr','zh-cn','index.html','play'}: continue
 s=p.read_text(encoding='utf-8')
 if main and rel.as_posix() in HOME_ROUTES:
  existing=s.count('data-ap-analytics')
  if existing==1 and s.count(HOME_TAG)==1: continue
  if existing==1 and s.count(TAG)==1:
   p.write_text(s.replace(TAG,HOME_TAG,1),encoding='utf-8');count+=1;continue
  if existing or not re.search('</head>',s,re.I):
   raise SystemExit(f'Unexpected homepage analytics loader in {rel}; deployment stopped')
  p.write_text(re.sub('</head>',HOME_TAG+'</head>',s,count=1,flags=re.I),encoding='utf-8');count+=1;continue
 if 'data-ap-analytics' in s or not re.search('</head>',s,re.I): continue
 p.write_text(re.sub('</head>',TAG+'</head>',s,count=1,flags=re.I),encoding='utf-8');count+=1
print(f'{ROOT.name}: {count} public pages tagged')
