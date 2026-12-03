#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""리아 인스타그램 지표 → Supabase 동기화.

GitHub Actions 에서 매일 실행된다. 표준 라이브러리만 쓴다 (pip 설치 없음).

필요한 시크릿 (Settings → Secrets and variables → Actions)
  SUPABASE_SERVICE_KEY   Supabase service_role 키
  IG_TOKEN               (선택) 예비 토큰. 평소에는 쓰지 않는다

토큰 (2026-12-02 변경)
  · 메타 토큰은 Supabase private.integration_secrets 의 meta_graph_token 한 곳에서만 관리한다.
    service_role 전용 RPC public.get_integration_secret 로 읽는다. 실패할 때만 IG_TOKEN 을 쓴다.
  · EAA 로 시작하는 토큰(Facebook 시스템 사용자 토큰)은 graph.facebook.com 에서
    인스타 비즈니스 계정 ID(IG_USER_ID)로 부르고, 그 밖의 토큰은 graph.instagram.com 의 me 로 부른다.

원칙
  · 조회 실패를 0 으로 메우지 않는다. 실패는 실패로 남기고 종료 코드를 올린다
  · 토큰을 절대 출력하지 않는다 (로그는 공개된다)
  · ai_note 는 건드리지 않는다. 사람이 쓴 판독만 들어가는 칸이다
"""
import os, sys, json, time, urllib.request, urllib.parse, urllib.error, datetime

SB_URL     = os.environ.get("SUPABASE_URL", "https://cgijpcimixaregbpvqbf.supabase.co").rstrip("/")
SB_KEY     = os.environ["SUPABASE_SERVICE_KEY"]
CHANNEL_ID = os.environ.get("IG_CHANNEL_ID", "23ff8bd5-67ab-4c8d-9ef1-b164ef0f3795")
IG_USER_ID = os.environ.get("IG_USER_ID", "17841441979512301")
UTC        = datetime.timezone.utc


def load_token():
    """Supabase 의 meta_graph_token 을 먼저 쓰고, 실패하면 IG_TOKEN 시크릿으로 물러난다."""
    try:
        req = urllib.request.Request(
            f"{SB_URL}/rest/v1/rpc/get_integration_secret",
            data=json.dumps({"p_name": "meta_graph_token"}).encode(), method="POST")
        req.add_header("apikey", SB_KEY)
        req.add_header("Authorization", f"Bearer {SB_KEY}")
        req.add_header("Content-Type", "application/json")
        with urllib.request.urlopen(req, timeout=30) as r:
            tok = json.loads(r.read())
        if isinstance(tok, str) and tok.strip():
            print("토큰 출처: Supabase meta_graph_token")
            return tok.strip()
    except Exception as e:
        sys.stderr.write(f"Supabase 토큰 조회 실패({type(e).__name__}) — IG_TOKEN 으로 물러난다.\n")
    tok = os.environ.get("IG_TOKEN", "").strip()
    if not tok:
        raise SystemExit("토큰 없음 — Supabase meta_graph_token 과 IG_TOKEN 둘 다 비어 있다.")
    print("토큰 출처: IG_TOKEN 시크릿")
    return tok


IG_TOKEN = load_token()
if IG_TOKEN.startswith("EAA"):
    GRAPH, ME = "https://graph.facebook.com/v23.0", IG_USER_ID
else:
    GRAPH, ME = "https://graph.instagram.com/v23.0", "me"


def ig(path, **params):
    params["access_token"] = IG_TOKEN
    url = f"{GRAPH}/{path}?{urllib.parse.urlencode(params)}"
    with urllib.request.urlopen(url, timeout=40) as r:
        return json.loads(r.read())


def ig_url(url):
    with urllib.request.urlopen(url, timeout=40) as r:
        return json.loads(r.read())


def sb(method, path, body=None, **params):
    url = f"{SB_URL}/rest/v1/{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("apikey", SB_KEY)
    req.add_header("Authorization", f"Bearer {SB_KEY}")
    req.add_header("Content-Type", "application/json")
    req.add_header("Prefer", "resolution=merge-duplicates,return=representation")
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            raw = r.read()
            return json.loads(raw) if raw else []
    except urllib.error.HTTPError as e:
        sys.stderr.write(f"[supabase {method} {path}] {e.code} {e.read()[:300].decode(errors='replace')}\n")
        raise


def fetch_media(limit_total=200):
    out = []
    d = ig(f"{ME}/media",
           fields="id,timestamp,media_type,media_product_type,permalink,caption",
           limit=50)
    out += d.get("data", [])
    nxt = d.get("paging", {}).get("next")
    while nxt and len(out) < limit_total:
        d = ig_url(nxt)
        out += d.get("data", [])
        nxt = d.get("paging", {}).get("next")
    return out


def insights(media_id, product_type):
    metrics = "reach,likes,comments,saved,shares"
    if product_type == "REELS":
        metrics += ",views,ig_reels_avg_watch_time"
    try:
        d = ig(f"{media_id}/insights", metric=metrics)
    except urllib.error.HTTPError:
        return None
    return {i["name"]: i["values"][0]["value"] for i in d.get("data", [])}


def account_snapshot():
    """계정 30일 스냅샷. reach 의 팔로워/비팔로워 분해가 핵심이다."""
    until = int(datetime.datetime.now(UTC).timestamp())
    since = until - 29 * 86400
    out = {}
    try:
        me = ig(ME, fields="followers_count,media_count")
        out["followers"] = me.get("followers_count")
    except urllib.error.HTTPError:
        pass
    for metric, key in (("reach", "reach_total"), ("profile_views", "profile_views"),
                        ("accounts_engaged", "accounts_engaged"),
                        ("total_interactions", "total_interactions")):
        try:
            d = ig(f"{ME}/insights", metric=metric, period="day",
                   metric_type="total_value", since=since, until=until)
            out[key] = d["data"][0]["total_value"]["value"]
        except Exception:
            out[key] = None
    try:
        d = ig(f"{ME}/insights", metric="reach", period="day", metric_type="total_value",
               breakdown="follow_type", since=since, until=until)
        for b in d["data"][0]["total_value"].get("breakdowns", []):
            for r in b.get("results", []):
                dim = r["dimension_values"][0]
                if dim == "FOLLOWER":
                    out["reach_follower"] = r["value"]
                elif dim == "NON_FOLLOWER":
                    out["reach_non_follower"] = r["value"]
    except Exception:
        pass
    return out


def main():
    started = datetime.datetime.now(UTC)
    media = fetch_media()
    if not media:
        sys.stderr.write("게시물 0건 — 토큰 또는 권한 확인 필요. 중단한다.\n")
        return 1
    print(f"게시물 {len(media)}건")

    items, rows, failed = [], [], 0
    for m in media:
        pt = m.get("media_product_type") or m.get("media_type")
        cap = (m.get("caption") or "").strip()
        items.append({
            "channel_id": CHANNEL_ID,
            "platform_media_id": m["id"],
            "title": cap.splitlines()[0][:200] if cap else None,
            "media_format": pt,
            "published_url": m.get("permalink"),
            "published_at": m["timestamp"],
            "stage": "published",
        })
        v = insights(m["id"], pt)
        if v is None:
            failed += 1
            continue
        aw = v.get("ig_reels_avg_watch_time")
        rows.append({
            "pid": m["id"],
            "reach": v.get("reach"), "views": v.get("views"),
            "likes": v.get("likes"), "comments": v.get("comments"),
            "saved": v.get("saved"), "shares": v.get("shares"),
            "avg_watch_seconds": round(aw / 1000, 3) if isinstance(aw, (int, float)) else None,
        })
        time.sleep(0.12)

    sb("POST", "admin_media_items", items, on_conflict="platform_media_id")
    print(f"게시물 적재 {len(items)}건")

    mapping = {}
    for chunk in range(0, len(items), 100):
        ids = [i["platform_media_id"] for i in items[chunk:chunk + 100]]
        got = sb("GET", "admin_media_items",
                 select="id,platform_media_id",
                 platform_media_id="in.(" + ",".join(ids) + ")")
        mapping.update({g["platform_media_id"]: g["id"] for g in got})

    observed = started.replace(minute=0, second=0, microsecond=0).isoformat()
    payload = []
    for r in rows:
        iid = mapping.get(r.pop("pid"))
        if not iid:
            continue
        r.update({"item_id": iid, "observed_at": observed,
                  "source": "instagram_graph_api"})
        payload.append(r)
    if payload:
        sb("POST", "admin_media_metrics", payload, on_conflict="item_id,observed_at")
    print(f"지표 적재 {len(payload)}건 · 조회실패 {failed}건")

    acc = account_snapshot()
    if acc.get("reach_total") is not None:
        acc.update({"channel_id": CHANNEL_ID,
                    "observed_on": started.date().isoformat(),
                    "window_days": 30, "source": "instagram_graph_api"})
        sb("POST", "admin_media_account_daily", [acc],
           on_conflict="channel_id,observed_on,window_days")
        print(f"계정 스냅샷 · 팔로워도달 {acc.get('reach_follower')} / "
              f"비팔로워도달 {acc.get('reach_non_follower')}")
    else:
        sys.stderr.write("계정 인사이트 조회 실패 — 추정치로 채우지 않고 건너뛴다.\n")

    if failed and failed == len(media):
        sys.stderr.write("전 건 지표 조회 실패. 실패로 종료한다.\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
