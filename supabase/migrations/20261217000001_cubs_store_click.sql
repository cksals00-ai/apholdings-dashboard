-- 한글컵스 스토어 버튼 클릭 합계(고정 이벤트 2개). 개인 정보·링크 주소는 저장하지 않음.
alter table public.web_analytics_daily drop constraint if exists web_analytics_daily_event_check;
alter table public.web_analytics_daily add constraint web_analytics_daily_event_check
 check(event in ('page_view','courtmate_blog_arrival','ap_install_test','cubs_appstore_click','cubs_play_click'));
