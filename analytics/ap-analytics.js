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
  const homeEnabled=homeScoped && /^G-[A-Z0-9]{8,14}$/.test(AP_HOME_GA4_MEASUREMENT_ID) &&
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
    if(!test && AP_HOME_GA4_MODE==="consent") startHomeAnalytics(AP_HOME_GA4_MEASUREMENT_ID);
    return;
  }
  const tag=document.createElement('script');tag.async=true;tag.src='https://www.googletagmanager.com/gtag/js?id=G-GVD6KC9GKT';tag.referrerPolicy='no-referrer';document.head.appendChild(tag);
  // Visible disclosure on every measured page; no consent upgrade or cookie-writing path.
  const note=document.createElement('aside');note.setAttribute('aria-label','방문 통계 안내');note.style.cssText='font:12px/1.6 system-ui,sans-serif;padding:12px 20px;color:#657080;background:#f4f6f8;text-align:center';
  note.innerHTML='페이지 조회·소개 링크 도착·앱 스토어 버튼 클릭 횟수를 AP 자체 집계와 Google Analytics로 확인합니다. AP 집계에는 날짜·사이트·고정 이벤트별 합계만 저장하며 IP·이름·식별자는 저장하지 않습니다. 분석·광고 쿠키와 광고 개인화는 사용하지 않으며, 페이지 주소(검색어·입력값 제외), 접속 환경·시각 등 쿠키 없는 측정 정보가 Google에 전송될 수 있습니다. 반복 조회가 포함되므로 사람 수와 다릅니다. <a href="https://www.apholdings.kr/analytics/notice.html" style="color:inherit">자세히 보기·측정 제외</a>';
  document.body.appendChild(note);
  function startHomeAnalytics(id) {
    const noTags=()=>!window.dataLayer && !document.querySelector('script[src*="googletagmanager.com"],script[src*="google-analytics.com"],script[src*="/gtag/js"]');
    const noForms=()=>!document.querySelector('form,textarea,input:not([type="hidden"])');
    if(!noTags() || !noForms()) return;
    const prefsKey='ap-home-analytics-consent-v1:'+id;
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
      // Save only the setting, never a visitor ID. If storage is unavailable, use on this page only.
      try{window.localStorage.setItem(prefsKey,allow?'allow':'deny');}catch{}
      if(allow) enable();
      else if(started) {
        // No consent-update ping on denial: disable this destination and restart with no tag.
        window['ga-disable-'+id]=true; window.location.reload();
      }
    }
    const strings={
      ko:['홈페이지 이용 통계','선택 기능입니다. 허용할 때만 Google Analytics 분석 쿠키를 사용합니다.','허용','거부','자세히'],
      en:['Homepage analytics','Optional. Google Analytics cookies are used only if you allow them.','Allow','Decline','Details'],
      fr:['Statistiques de la page d’accueil','Facultatif. Les cookies Google Analytics sont utilisés uniquement avec votre accord.','Autoriser','Refuser','Détails'],
      vi:['Thống kê trang chủ','Không bắt buộc. Chỉ sử dụng cookie Google Analytics khi bạn cho phép.','Cho phép','Từ chối','Chi tiết'],
      ja:['ホームページの利用統計','任意です。許可した場合のみ Google Analytics の Cookie を使用します。','許可','拒否','詳細'],
      'zh-cn':['首页使用统计','此项为可选。仅在您允许时使用 Google Analytics Cookie。','允许','拒绝','详情']
    };
    const [title,detail,allow,deny,more]=strings[path.split('/')[1] || 'ko'] || strings.ko;
    const bar=document.createElement('aside');
    bar.setAttribute('aria-label',title);
    const inlineStyle='font:14px/1.5 system-ui,sans-serif;padding:12px 20px;text-align:center;background:#fff;color:#202124;border-top:1px solid #d0d5dd;box-sizing:border-box';
    const priorChoice=()=>{try{return window.localStorage.getItem(prefsKey);}catch{return null;}};
    const setBarPlacement=(chosen)=>{
      bar.style.cssText=inlineStyle+';position:static;margin:0;border-bottom:1px solid #d0d5dd;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:4px 10px';
      if(chosen){document.body.appendChild(bar);return;}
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
    yes.addEventListener('click',()=>{choose(true);setBarPlacement(true);});
    no.addEventListener('click',()=>{choose(false);setBarPlacement(true);});
    const controls=document.createElement('div');
    controls.style.cssText='display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:8px;max-width:100%';
    text.style.cssText='display:block;max-width:100%;min-width:0';
    link.style.cssText='display:inline-flex;align-items:center;min-height:44px;padding:0 4px';
    controls.append(yes,no,link);
    bar.append(text,controls);setBarPlacement(['allow','deny'].includes(priorChoice()));
    if(opted()) enable();
  }
})();
