"""Idempotently attach AP's shared, public-page-only measurement tag."""
from pathlib import Path
import re
import json, hashlib
ROOT=Path(__file__).resolve().parent.parent
TAG='<script defer data-ap-analytics src="https://www.apholdings.kr/analytics/ap-analytics.js?v=20261029-counter1"></script>'
BLOCK={'admin','auth','checkout','cart','submit','qna','support','docs','tests','_backup_20260919','_to_delete','site-source','newsletters','.git'}
main=(ROOT/'CNAME').read_text().strip()=='www.apholdings.kr'
# Only these seven static homepage landings need a versioned consent-scoped tag.
HOME_ROUTES={'index.html','ko/index.html','en/index.html','fr/index.html','vi/index.html','ja/index.html','zh-cn/index.html'}
HOME_TAG=TAG.replace('v=20261029-counter1','v=20261219-ap-home-consent1')
count=0
MANIFEST_PATH=ROOT/'analytics/site-consent-manifest.json'
manifest=json.loads(MANIFEST_PATH.read_text(encoding='utf-8')) if main and MANIFEST_PATH.exists() else None
deep=manifest.get('deepRoutes',{}) if manifest else {}
seen_deep=set()
SITE_TAG='<script defer data-ap-analytics data-ap-analytics-scope="site-opt-in-v2" src="https://www.apholdings.kr/analytics/ap-analytics.js?v=20261224-ap-site-consent2"></script>'
def blob(s):
 raw=s.encode('utf-8')
 return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()

for p in ROOT.rglob('*.html'):
 rel=p.relative_to(ROOT)
 # Completed issue/preview bytes are signed by newsletter handoff validation.
 if re.match(r'^ko/news/daily/(?:[0-9]{4}-[0-9]{2}-[0-9]{2}|preview)(?:/|$)',rel.as_posix()): continue
 if any(x in BLOCK or x.startswith('_backup') for x in rel.parts): continue
 if main and rel.parts[0] not in {'ko','en','ja','vi','fr','zh-cn','index.html','play'}: continue
 s=p.read_text(encoding='utf-8')
 # FoodMate condition-guide privacy: neither shared Google nor AP analytics on this page.
 if main and rel.as_posix()=='ko/products/foodmate/index.html':
  if rel.as_posix() in deep or 'data-ap-analytics' in s:
   raise SystemExit(f'Unexpected analytics scope or tag on privacy-exempt page: {rel}; deployment stopped')
  continue
 if main and rel.as_posix() in HOME_ROUTES:
  existing=s.count('data-ap-analytics')
  if existing==1 and s.count(HOME_TAG)==1: continue
  if existing==1 and s.count(TAG)==1:
   p.write_text(s.replace(TAG,HOME_TAG,1),encoding='utf-8');count+=1;continue
  if existing or not re.search('</head>',s,re.I):
   raise SystemExit(f'Unexpected homepage analytics loader in {rel}; deployment stopped')
  p.write_text(re.sub('</head>',HOME_TAG+'</head>',s,count=1,flags=re.I),encoding='utf-8');count+=1;continue
 if main and rel.as_posix() in deep:
  seen_deep.add(rel.as_posix())
  reviewed=deep[rel.as_posix()]
  expected=reviewed['reviewedGitBlob']
  if s.count(SITE_TAG)==1 and any(blob(x)==expected for x in (s.replace(SITE_TAG,TAG,1),s.replace(SITE_TAG,'',1))): continue
  if blob(s)!=expected:
   raise SystemExit(f'Unreviewed site analytics page change: {rel}; deployment stopped before scope drift')
  if s.count('data-ap-analytics')==1 and s.count(TAG)==1:
   p.write_text(s.replace(TAG,SITE_TAG,1),encoding='utf-8');count+=1;continue
  if 'data-ap-analytics' in s or not re.search('</head>',s,re.I):
   raise SystemExit(f'Unexpected site analytics loader in {rel}; deployment stopped')
  p.write_text(re.sub('</head>',SITE_TAG+'</head>',s,count=1,flags=re.I),encoding='utf-8');count+=1;continue
 if 'data-ap-analytics' in s or not re.search('</head>',s,re.I): continue
 p.write_text(re.sub('</head>',TAG+'</head>',s,count=1,flags=re.I),encoding='utf-8');count+=1
if main and seen_deep != set(deep): raise SystemExit('Missing reviewed site analytics routes; deployment stopped before scope drift')
print(f'{ROOT.name}: {count} public pages tagged')
