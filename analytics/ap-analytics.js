/* AP public-site aggregate analytics v20261217 (한글컵스 스토어 버튼 클릭 추가). No cookies or persistent identifiers. */
(() => {
  if (window.__apAnalyticsLoaded) return;
  const loc=window.location, host=loc.hostname, path=loc.pathname;
  const hosts=['www.apholdings.kr','apholdings.kr','edu.apholdings.kr','games.apholdings.kr','sports.apholdings.kr','shop.apholdings.kr','ent.apholdings.kr'];
  if (!hosts.includes(host) || window.navigator.globalPrivacyControl || /(?:^|\/)(?:admin|auth|login|account|checkout|cart|submit|qna|support|analytics)(?:\/|$)/i.test(path)) return;
  if (['www.apholdings.kr','apholdings.kr'].includes(host) && path!=='/' && !/^\/(?:ko|en|ja|vi|fr|zh-cn|play)(?:\/|$)/.test(path)) return;
  window.__apAnalyticsLoaded=true;
  const params=loc.searchParams || new URL(loc.href).searchParams;
  if(params.get('ap_analytics')==='off') return;
  // Isolated approval candidate; do not publish without explicit owner approval.
  const AP_HOME_GA4_MEASUREMENT_ID = "G-VXH7EX11KW";
  const AP_HOME_GA4_MODE = "consent"; // Rollback to "off" declines all Google tracking on these routes.
  const homePaths=['/','/ko/','/en/','/fr/','/vi/','/ja/','/zh-cn/'];
  const homeScoped=host==='www.apholdings.kr' && loc.protocol==='https:' && homePaths.includes(path);
  const sitePaths=["/en/about/","/en/apps/","/en/edu/","/en/entertainment/","/en/intelligence/","/en/ir/","/en/news/","/en/news/agent-door-talks-and-hung-up-calls/","/en/news/agent-doors-checkout-and-handback/","/en/news/agent-gets-a-work-account-muse-in-eu-and-the-per-query-receipt/","/en/news/agent-prs-40-percent-and-a-new-number-one/","/en/news/agent-risk-goes-into-the-filings/","/en/news/agent-roster-and-incident-log/","/en/news/agent-takes-the-screen-and-two-scoreboards/","/en/news/agents-are-insiders-permission-checks/","/en/news/agents-on-the-buying-side/","/en/news/agents-raised-their-own-spending-caps/","/en/news/ai-clicks-counted-and-history-kept-training-off/","/en/news/ai-disclosure-reach-watermark-and-live-translate/","/en/news/ai-reads-the-label/","/en/news/ai-rewrites-your-ads-what-to-check/","/en/news/ai-tool-supply-chain-three-checks/","/en/news/allowed-list-before-the-agent-arrives/","/en/news/approve-button-and-the-shape-of-permission/","/en/news/ask-dont-tell/","/en/news/astra-6-3-same-price-whatsapp-door-and-march-15/","/en/news/before-you-copy-a-prompt/","/en/news/chatgpt-share-rebound-what-web-misses/","/en/news/check-before-you-install/","/en/news/connect-then-shorten/","/en/news/count-before-you-compare/","/en/news/crypto-weakness-fully-ai-music-one-part-of-one-model/","/en/news/erasing-the-ai-voice/","/en/news/every-platform-builds-its-own-agent/","/en/news/fable-5-2-two-doors-and-sandbagging-logs/","/en/news/genie-4-world-models-what-we-can-use/","/en/news/half-price-terra-and-the-s1-compute-bill/","/en/news/human-effort-label-cryptanalysis-off-limits-and-simple-code-first/","/en/news/hydrogen-daily-driver-price-per-task/","/en/news/inspectors-inside-the-building/","/en/news/instructions-are-debt/","/en/news/korean-translation-context/","/en/news/meta-muse-wonder-whose-scorecard/","/en/news/model-swap-takes-weeks-keep-knowledge-outside/","/en/news/neon-same-score-seventeen-points-apart/","/en/news/no-host-ai-broadcast-and-who-must-disclose/","/en/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/","/en/news/one-robots-line-against-ai-training/","/en/news/open-weights-take-seven-in-ten-tokens/","/en/news/perplexity-speed-limit-and-rules-written-then-broken/","/en/news/plans-and-pitch-structure/","/en/news/read-the-timeline-for-work/","/en/news/scoreboard-probabilities-and-four-rides/","/en/news/skills-go-public-three-checks/","/en/news/small-model-slot-realtime-eyes-and-just-the-links/","/en/news/this-week-gpt61-sonnet55/","/en/news/three-front-doors-where-ai-brings-customers/","/en/news/three-lenses-for-decisions/","/en/news/two-labs-one-day-limits-and-the-price-doubling/","/en/news/united-blocks-agents-chatgpt-opens-storefronts/","/en/news/weekly-2026-10-03/","/en/news/weekly-2026-10-09/","/en/news/weekly-2026-10-17/","/en/news/weekly-2026-10-24/","/en/news/weekly-2026-10-31/","/en/news/weekly-2026-11-07/","/en/news/weekly-2026-11-14/","/en/news/weekly-2026-11-21/","/en/news/weekly-2026-11-28/","/en/news/welcome/","/en/news/what-ai-actually-does-three-counts/","/en/news/when-models-change-weekly/","/en/news/when-search-visitors-stop-coming/","/en/news/when-skills-reach-ten-thousand/","/en/news/where-time-and-money-leak/","/en/news/which-ai-for-which-job/","/en/news/who-uses-which-ai/","/en/news/zero-trust-guide-and-the-off-switch/","/en/products/commerce/","/en/products/cubs/","/en/products/lia/","/en/products/liaselect/","/en/products/light/","/en/products/safe/","/en/products/select/","/en/shop/","/en/sitemap/","/en/sports/","/fr/about/","/fr/edu/","/fr/entertainment/","/fr/products/cubs/","/fr/products/lia/","/ja/about/","/ja/edu/","/ja/entertainment/","/ja/products/cubs/","/ja/products/lia/","/ko/about/","/ko/apps/","/ko/apps/dad-and-me/","/ko/apps/dawn-grace/","/ko/apps/hangeul-cubs/","/ko/apps/iron-grade/","/ko/apps/k-concert-trip/","/ko/apps/lightlist/","/ko/apps/moodcanvas/","/ko/apps/safelist/","/ko/apps/the-other-hours/","/ko/edu/","/ko/entertainment/","/ko/intelligence/","/ko/ir/","/ko/news/","/ko/news/agent-door-talks-and-hung-up-calls/","/ko/news/agent-doors-checkout-and-handback/","/ko/news/agent-gets-a-work-account-muse-in-eu-and-the-per-query-receipt/","/ko/news/agent-prs-40-percent-and-a-new-number-one/","/ko/news/agent-risk-goes-into-the-filings/","/ko/news/agent-roster-and-incident-log/","/ko/news/agent-takes-the-screen-and-two-scoreboards/","/ko/news/agents-are-insiders-permission-checks/","/ko/news/agents-on-the-buying-side/","/ko/news/agents-raised-their-own-spending-caps/","/ko/news/ai-clicks-counted-and-history-kept-training-off/","/ko/news/ai-disclosure-reach-watermark-and-live-translate/","/ko/news/ai-reads-the-label/","/ko/news/ai-rewrites-your-ads-what-to-check/","/ko/news/ai-tool-supply-chain-three-checks/","/ko/news/allowed-list-before-the-agent-arrives/","/ko/news/approve-button-and-the-shape-of-permission/","/ko/news/ask-dont-tell/","/ko/news/astra-6-3-same-price-whatsapp-door-and-march-15/","/ko/news/before-you-copy-a-prompt/","/ko/news/chatgpt-share-rebound-what-web-misses/","/ko/news/check-before-you-install/","/ko/news/connect-then-shorten/","/ko/news/count-before-you-compare/","/ko/news/crypto-weakness-fully-ai-music-one-part-of-one-model/","/ko/news/erasing-the-ai-voice/","/ko/news/every-platform-builds-its-own-agent/","/ko/news/fable-5-2-two-doors-and-sandbagging-logs/","/ko/news/genie-4-world-models-what-we-can-use/","/ko/news/half-price-terra-and-the-s1-compute-bill/","/ko/news/human-effort-label-cryptanalysis-off-limits-and-simple-code-first/","/ko/news/hydrogen-daily-driver-price-per-task/","/ko/news/inspectors-inside-the-building/","/ko/news/instructions-are-debt/","/ko/news/korean-translation-context/","/ko/news/meta-muse-wonder-whose-scorecard/","/ko/news/model-swap-takes-weeks-keep-knowledge-outside/","/ko/news/neon-same-score-seventeen-points-apart/","/ko/news/no-host-ai-broadcast-and-who-must-disclose/","/ko/news/off-switch-for-schools-and-photoshop-and-the-order-to-reopen-whatsapp/","/ko/news/one-robots-line-against-ai-training/","/ko/news/open-weights-take-seven-in-ten-tokens/","/ko/news/perplexity-speed-limit-and-rules-written-then-broken/","/ko/news/plans-and-pitch-structure/","/ko/news/read-the-timeline-for-work/","/ko/news/scoreboard-probabilities-and-four-rides/","/ko/news/skills-go-public-three-checks/","/ko/news/small-model-slot-realtime-eyes-and-just-the-links/","/ko/news/this-week-gpt61-sonnet55/","/ko/news/three-front-doors-where-ai-brings-customers/","/ko/news/three-lenses-for-decisions/","/ko/news/two-labs-one-day-limits-and-the-price-doubling/","/ko/news/united-blocks-agents-chatgpt-opens-storefronts/","/ko/news/weekly-2026-10-03/","/ko/news/weekly-2026-10-09/","/ko/news/weekly-2026-10-17/","/ko/news/weekly-2026-10-24/","/ko/news/weekly-2026-10-31/","/ko/news/weekly-2026-11-07/","/ko/news/weekly-2026-11-14/","/ko/news/weekly-2026-11-21/","/ko/news/weekly-2026-11-28/","/ko/news/welcome/","/ko/news/what-ai-actually-does-three-counts/","/ko/news/when-models-change-weekly/","/ko/news/when-search-visitors-stop-coming/","/ko/news/when-skills-reach-ten-thousand/","/ko/news/where-time-and-money-leak/","/ko/news/which-ai-for-which-job/","/ko/news/who-uses-which-ai/","/ko/news/zero-trust-guide-and-the-off-switch/","/ko/products/cards/","/ko/products/commerce/","/ko/products/cubs/","/ko/products/dadandme/","/ko/products/ieum/","/ko/products/lia/","/ko/products/liaselect/","/ko/products/light/","/ko/products/pickmate/","/ko/products/safe/","/ko/products/select/","/ko/products/talkready/","/ko/shop/","/ko/sitemap/","/ko/sports/","/ko/webtoon/","/vi/about/","/vi/edu/","/vi/entertainment/","/vi/products/cubs/","/vi/products/lia/","/zh-cn/about/","/zh-cn/edu/","/zh-cn/entertainment/","/zh-cn/products/cubs/","/zh-cn/products/lia/"];
  const siteScoped=host==='www.apholdings.kr' && loc.protocol==='https:' && sitePaths.includes(path) && !!document.querySelector('script[data-ap-analytics-scope="site-opt-in-v2"]');
  const homeEnabled=(homeScoped || siteScoped) && /^G-[A-Z0-9]{8,14}$/.test(AP_HOME_GA4_MEASUREMENT_ID) &&
    AP_HOME_GA4_MEASUREMENT_ID!=='G-GVD6KC9GKT';
  if(!homeEnabled) window.dataLayer=window.dataLayer||[];
  const gtag=function(){
    if(!homeEnabled) window.dataLayer.push(arguments);
    if(arguments[0]==='event' && ['page_view','courtmate_blog_arrival','ap_install_test','cubs_appstore_click','cubs_play_click'].includes(arguments[1]) && typeof window.fetch==='function'){
      window.fetch('https://cgijpcimixaregbpvqbf.supabase.co/functions/v1/web-count',{method:'POST',credentials:'omit',keepalive:true,referrerPolicy:'no-referrer',headers:{'Content-Type':'text/plain;charset=UTF-8'},body:JSON.stringify({host,event:arguments[1]})}).catch(()=>{});
    }
  };
  gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
  gtag('set','ads_data_redaction',true);gtag('set','url_passthrough',false);
  let ref='';try{ref=new URL(document.referrer).origin+'/';}catch{}
  // Drop all query/hash values and page titles: these may contain names or form contents.
  const safePath=/^[a-zA-Z0-9/_\.\-]*$/.test(path)?path:'/';
  const page={page_location:loc.origin+safePath,page_referrer:ref,page_title:'AP Holdings · '+host,send_to:'G-GVD6KC9GKT'};
  gtag('js',new Date());
  gtag('config','G-GVD6KC9GKT',{send_page_view:false,allow_google_signals:false,allow_ad_personalization_signals:false,page_location:page.page_location,page_referrer:ref,page_title:page.page_title});
  const test=params.get('_ap_analytics_test')==='1';
  gtag('event',test?'ap_install_test':'page_view',page);
  if(!test && host==='sports.apholdings.kr' && params.get('utm_source')==='naver' && params.get('utm_medium')==='blog' && params.get('utm_campaign')==='courtmate_intro_20261029' && params.get('utm_content')==='224457592380') gtag('event','courtmate_blog_arrival',page);
  // 머니 머지(/play) 도착 경로: 값은 고정 목록으로만 보낸다(검색어·입력값 없음). 2026-10-29
  if(!test && ['www.apholdings.kr','apholdings.kr'].includes(host) && /^\/play\/?$/.test(path)){
    const src=(params.get('utm_source')||'').toLowerCase(), med=(params.get('utm_medium')||'').toLowerCase();
    const ch=src==='lia'?({instagram:'instagram',tiktok:'tiktok',youtube:'youtube'}[med]||'lia_other'):src==='share'?'share':src?'other':'';
    if(ch) gtag('event','money_merge_arrival_'+ch,page);
  }
  // 한글컵스 스토어 버튼 클릭: 링크 주소 자체는 보내지 않고 고정 이벤트 두 개만 센다. 2026-12-17
  if(!test && ['www.apholdings.kr','apholdings.kr'].includes(host)){
    document.addEventListener('click',e=>{
      const a=e.target&&e.target.closest?e.target.closest('a[href]'):null; if(!a) return;
      let u;try{u=new URL(a.href);}catch{return;}
      const ev=(u.hostname==='apps.apple.com'&&/\/id6803749436(?:$|[/?])/.test(u.pathname+'/'))?'cubs_appstore_click'
        :(u.hostname==='play.google.com'&&u.searchParams.get('id')==='com.aplocalift.hangeulcubs')?'cubs_play_click':'';
      if(ev) gtag('event',ev,{page_location:page.page_location,send_to:'G-GVD6KC9GKT',transport_type:'beacon'});
    },true);
  }
  if(homeEnabled) {
    // Keep the AP counter but skip the shared Google tag on all dedicated rollout routes,
    // including rejected choices, test URL, or a landing page that unexpectedly gained a form.
    if(!test && AP_HOME_GA4_MODE==="consent") startHomeAnalytics(AP_HOME_GA4_MEASUREMENT_ID,siteScoped);
    return;
  }
  const tag=document.createElement('script');tag.async=true;tag.src='https://www.googletagmanager.com/gtag/js?id=G-GVD6KC9GKT';tag.referrerPolicy='no-referrer';document.head.appendChild(tag);
  // Visible disclosure on every measured page; no consent upgrade or cookie-writing path.
  const note=document.createElement('aside');note.setAttribute('aria-label','방문 통계 안내');note.style.cssText='font:12px/1.6 system-ui,sans-serif;padding:12px 20px;color:#657080;background:#f4f6f8;text-align:center';
  note.innerHTML='페이지 조회·소개 링크 도착·앱 스토어 버튼 클릭 횟수를 AP 자체 집계와 Google Analytics로 확인합니다. AP 집계에는 날짜·사이트·고정 이벤트별 합계만 저장하며 IP·이름·식별자는 저장하지 않습니다. 분석·광고 쿠키와 광고 개인화는 사용하지 않으며, 페이지 주소(검색어·입력값 제외), 접속 환경·시각 등 쿠키 없는 측정 정보가 Google에 전송될 수 있습니다. 반복 조회가 포함되므로 사람 수와 다릅니다. <a href="https://www.apholdings.kr/analytics/notice.html" style="color:inherit">자세히 보기·측정 제외</a>';
  document.body.appendChild(note);
  function startHomeAnalytics(id,siteScope=false) {
    const noTags=()=>!window.dataLayer && !document.querySelector('script[src*="googletagmanager.com"],script[src*="google-analytics.com"],script[src*="/gtag/js"]');
    const noForms=()=>!document.querySelector('form,textarea,input:not([type="hidden"])');
    if(!noTags() || !noForms()) return;
    const prefsKey=(siteScope?'ap-site-analytics-consent-v2:':'ap-home-analytics-consent-v1:')+id;
    const opted=()=>{ try{return window.localStorage.getItem(prefsKey)==='allow';}catch{return false;} };
    let started=false;
    function enable() {
      if(started || !noTags() || !noForms()) return;
      started=true;
      window['ga-disable-'+id]=false;
      window.dataLayer=[];
      const ga=function(){ window.dataLayer.push(arguments); };
      const adsOff={ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'};
      ga('consent','default',{...adsOff,analytics_storage:'denied'});
      ga('consent','update',{...adsOff,analytics_storage:'granted'});
      ga('set','ads_data_redaction',true);ga('set','url_passthrough',false);
      ga('js',new Date());
      const page={page_location:'https://www.apholdings.kr'+path,page_referrer:'',
        page_title:'AP Holdings',send_to:id};
      ga('config',id,{...page,send_page_view:false,allow_google_signals:false,
        allow_ad_personalization_signals:false,cookie_domain:'none',cookie_prefix:'ap_home',
        cookie_expires:7776000,cookie_update:false,cookie_flags:'SameSite=Lax;Secure'});
      ga('event','page_view',page);
      const script=document.createElement('script');
      script.async=true;
      script.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(id);
      script.referrerPolicy='no-referrer';
      document.head.appendChild(script);
    }
    function choose(allow) {
      // Preserve the existing per-scope setting key. Never store a visitor ID.
      const value=allow?'allow':'deny';
      let persisted=false;
      try{window.localStorage.setItem(prefsKey,value);persisted=window.localStorage.getItem(prefsKey)===value;}catch{}
      if(allow) {
        if(started) window['ga-disable-'+id]=false; else enable();
      } else if(started) {
        // Do not send a consent-update ping. If denial cannot be stored, a reload
        // might restore an old grant, so keep this page disabled instead.
        window['ga-disable-'+id]=true;
      }
      return {value,persisted,reload:!allow && started && persisted};
    }
    const strings={
      ko:['홈페이지 이용 통계','선택 기능입니다. 허용할 때만 Google Analytics 분석 쿠키를 사용합니다.','허용','거부','자세히'],
      en:['Homepage analytics','Optional. Google Analytics cookies are used only if you allow them.','Allow','Decline','Details'],
      fr:['Statistiques de la page d’accueil','Facultatif. Les cookies Google Analytics sont utilisés uniquement avec votre accord.','Autoriser','Refuser','Détails'],
      vi:['Thống kê trang chủ','Không bắt buộc. Chỉ sử dụng cookie Google Analytics khi bạn cho phép.','Cho phép','Từ chối','Chi tiết'],
      ja:['ホームページの利用統計','任意です。許可した場合のみ Google Analytics の Cookie を使用します。','許可','拒否','詳細'],
      'zh-cn':['首页使用统计','此项为可选。仅在您允许时使用 Google Analytics Cookie。','允许','拒绝','详情']
    };
    const language=path.split('/')[1] || 'ko';
    const [landingTitle,detail,allow,deny,more]=strings[language] || strings.ko;
    const siteTitles={ko:'사이트 이용 통계',en:'Site analytics',fr:'Statistiques du site',vi:'Thống kê trang web',ja:'サイト利用統計','zh-cn':'网站使用统计'};
    const title=siteScope?(siteTitles[language]||siteTitles.ko):landingTitle;
    const bar=document.createElement('aside');
    bar.setAttribute('aria-label',title);
    const inlineStyle='font:14px/1.5 system-ui,sans-serif;padding:12px 20px;text-align:center;background:#fff;color:#202124;border-top:1px solid #d0d5dd;box-sizing:border-box';
    const priorChoice=()=>{try{return window.localStorage.getItem(prefsKey);}catch{return null;}};
    const placeBar=()=>{
      bar.style.cssText=inlineStyle+';position:static;margin:0;border-bottom:1px solid #d0d5dd;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:4px 10px';
      const main=document.querySelector('main#main');
      const header=document.querySelector('body > header.av2-header.ap-store-nav,body > header.site-header.ap-public-nav[data-ap-nav="v1"]');
      if(main && main.parentElement===document.body && header && (header.compareDocumentPosition(main)&Node.DOCUMENT_POSITION_FOLLOWING)){
        document.body.insertBefore(bar,main);
      }else{
        const first=document.body.firstElementChild;
        if(first && first.matches('a.skip')) first.after(bar); else document.body.prepend(bar);
      }
    };
    const text=document.createElement('span');text.textContent=detail+' ';
    const yes=document.createElement('button');yes.type='button';yes.textContent=allow;
    const no=document.createElement('button');no.type='button';no.textContent=deny;
    const link=document.createElement('a');link.href='/analytics/notice.html';link.textContent=more;
    const choiceStyle='font:inherit;min-height:44px;min-width:76px;padding:8px 14px;margin:0;border:1px solid #657080;border-radius:8px;background:#fff;color:#202124;cursor:pointer';
    yes.style.cssText=choiceStyle;
    no.style.cssText=choiceStyle;
    const labels={
      ko:['분석 쿠키: 허용함','분석 쿠키: 거부함','바꾸기',' (이번 페이지에만 적용)'],
      en:['Analytics cookies: allowed','Analytics cookies: declined','Change',' (this page only)'],
      fr:['Cookies d’analyse : autorisés','Cookies d’analyse : refusés','Modifier',' (cette page uniquement)'],
      vi:['Cookie phân tích: đã cho phép','Cookie phân tích: đã từ chối','Thay đổi',' (chỉ trên trang này)'],
      ja:['分析 Cookie：許可済み','分析 Cookie：拒否済み','変更','（このページのみ）'],
      'zh-cn':['分析 Cookie：已允许','分析 Cookie：已拒绝','更改','（仅本页面）']
    };
    const [allowedText,deniedText,changeText,temporaryText]=labels[language] || labels.ko;
    const controls=document.createElement('div');
    controls.style.cssText='display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:8px;max-width:100%';
    text.style.cssText='display:block;max-width:100%;min-width:0';
    link.style.cssText='display:inline-flex;align-items:center;min-height:44px;padding:0 4px';
    yes.setAttribute('data-ap-consent-choice','allow');
    no.setAttribute('data-ap-consent-choice','deny');
    controls.append(yes,no,link);
    const prompt=document.createElement('div');
    prompt.style.cssText='display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:4px 10px;max-width:100%';
    prompt.append(text,controls);
    const summary=document.createElement('div');
    summary.setAttribute('data-ap-consent-summary','true');
    summary.style.cssText='display:flex;align-items:center;justify-content:center;gap:4px 8px;flex-wrap:wrap;max-width:100%';
    const status=document.createElement('span');
    status.setAttribute('id','ap-analytics-choice-status');status.setAttribute('role','status');status.setAttribute('aria-live','polite');status.setAttribute('aria-atomic','true');status.style.cssText='min-width:0;max-width:100%;overflow-wrap:anywhere';
    const change=document.createElement('button');
    change.type='button';change.textContent=changeText;change.style.cssText=choiceStyle;
    change.setAttribute('data-ap-consent-change','true');
    change.setAttribute('aria-expanded','false');change.setAttribute('aria-describedby','ap-analytics-choice-status');
    summary.append(status,change);
    bar.append(prompt,summary);
    let current=priorChoice();
    if(current!=='allow' && current!=='deny') current=null;
    let persisted=!!current;
    function render(expanded,focusTarget){
      prompt.hidden=!expanded;prompt.style.display=expanded?'flex':'none';
      summary.hidden=expanded;summary.style.display=expanded?'none':'flex';
      yes.setAttribute('aria-pressed',String(current==='allow'));
      no.setAttribute('aria-pressed',String(current==='deny'));
      change.setAttribute('aria-expanded',String(expanded));
      if(!expanded && current) status.textContent=(current==='allow'?allowedText:deniedText)+(persisted?'':temporaryText);
      if(focusTarget && typeof focusTarget.focus==='function') {
        try{focusTarget.focus({preventScroll:true});}catch{focusTarget.focus();}
      }
    }
    function applyChoice(allow){
      const result=choose(allow);
      current=result.value;persisted=result.persisted;
      render(false,change);
      // Keep the existing restart on a successfully saved withdrawal.
      if(result.reload) window.location.reload();
    }
    yes.addEventListener('click',()=>applyChoice(true));
    no.addEventListener('click',()=>applyChoice(false));
    change.addEventListener('click',()=>render(true,current==='allow'?yes:no));
    placeBar();render(!current);
    if(opted()) enable();
  }
})();
