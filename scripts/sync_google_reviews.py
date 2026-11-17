#!/usr/bin/env python3
"""
Samba Surf — Google reviews sync
================================
Reads the reviews of the Samba Surf Google Business Profile through Google's
official Business Profile API and saves them to data/google-reviews.json,
which the website reads to show the live rating, review count and latest reviews.

Runs every day on GitHub Actions (.github/workflows/sync-google-reviews.yml).
Uses only the Python standard library — nothing to install.

Credentials come from GitHub Secrets (never stored in the website):
  GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REFRESH_TOKEN
Optional:
  GOOGLE_LOCATION  e.g. "accounts/123/locations/456" (only needed if the
                   Google account manages more than one business location)

Safety rules:
  * If anything goes wrong, the existing JSON file is left untouched (the
    website keeps showing the last good data) and the run fails so GitHub
    emails the repository owner.
  * Nothing is invented: every number and review comes from Google's response.
"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "google-reviews.json")

# Endpoints (overridable only for automated tests)
TOKEN_URL = os.environ.get("GBP_TOKEN_URL", "https://oauth2.googleapis.com/token")
ACCOUNTS_API = os.environ.get("GBP_ACCOUNTS_API", "https://mybusinessaccountmanagement.googleapis.com/v1")
INFO_API = os.environ.get("GBP_INFO_API", "https://mybusinessbusinessinformation.googleapis.com/v1")
REVIEWS_API = os.environ.get("GBP_REVIEWS_API", "https://mybusiness.googleapis.com/v4")

MAX_STORED = 60          # newest reviews kept in the JSON (the site shows a few of them)
HEARTBEAT_DAYS = 25      # rewrite the file at least this often so the scheduled job stays active
STARS = {"ONE": 1, "TWO": 2, "THREE": 3, "FOUR": 4, "FIVE": 5}


def log(msg):
    print(f"[sync] {msg}", flush=True)


def http(method, url, token=None, data=None, tries=3):
    headers = {"Accept": "application/json", "User-Agent": "samba-reviews-sync/1.0"}
    body = None
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    for attempt in range(1, tries + 1):
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8") or "{}")
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:500]
            if e.code in (429, 500, 502, 503, 504) and attempt < tries:
                log(f"HTTP {e.code}, retrying in {attempt * 5}s…"); time.sleep(attempt * 5); continue
            raise RuntimeError(f"HTTP {e.code} for {url.split('?')[0]}: {detail}")
        except urllib.error.URLError as e:
            if attempt < tries:
                log(f"Network error ({e.reason}), retrying…"); time.sleep(attempt * 5); continue
            raise RuntimeError(f"Network error for {url.split('?')[0]}: {e.reason}")


def access_token(cid, secret, refresh):
    r = http("POST", TOKEN_URL, data={"client_id": cid, "client_secret": secret,
                                      "refresh_token": refresh, "grant_type": "refresh_token"})
    if "access_token" not in r:
        raise RuntimeError("Google did not return an access token. The refresh token may have expired or been revoked.")
    return r["access_token"]


def find_location(tok):
    """Return (account_name, location_name, metadata) for the business."""
    wanted = os.environ.get("GOOGLE_LOCATION", "").strip()
    accounts = http("GET", f"{ACCOUNTS_API}/accounts?pageSize=20", tok).get("accounts", [])
    if not accounts:
        raise RuntimeError("No Business Profile accounts found for this Google account.")
    found = []
    for acc in accounts:
        page = ""
        while True:
            q = urllib.parse.urlencode({"readMask": "name,title,metadata", "pageSize": 100, **({"pageToken": page} if page else {})})
            r = http("GET", f"{INFO_API}/{acc['name']}/locations?{q}", tok)
            for loc in r.get("locations", []):
                found.append((acc["name"], loc["name"], loc.get("title", ""), loc.get("metadata", {})))
            page = r.get("nextPageToken", "")
            if not page:
                break
    if not found:
        raise RuntimeError("No business locations found. Is the profile verified and managed by this account?")
    if wanted:
        for acc, loc, title, meta in found:
            if f"{acc}/{loc}" == wanted or loc == wanted.split("/", 2)[-1]:
                return acc, loc, title, meta
        raise RuntimeError(f"GOOGLE_LOCATION '{wanted}' not found. Available: " + ", ".join(f"{a}/{l} ({t})" for a, l, t, _ in found))
    if len(found) > 1:
        raise RuntimeError("Several locations found — set the GOOGLE_LOCATION secret to one of: " + ", ".join(f"{a}/{l} ({t})" for a, l, t, _ in found))
    return found[0]


def clean_text(comment):
    """Google appends machine translations: keep the reviewer's own words."""
    if not comment:
        return ""
    t = comment.strip()
    if "(Translated by Google)" in t and "(Original)" in t:
        t = t.split("(Original)", 1)[1].strip()
    elif t.startswith("(Translated by Google)"):
        t = t.replace("(Translated by Google)", "", 1).strip()
    return t


def fetch_reviews(tok, acc, loc):
    reviews, page, avg, total = [], "", None, None
    while True:
        q = {"pageSize": 50, "orderBy": "updateTime desc"}
        if page:
            q["pageToken"] = page
        r = http("GET", f"{REVIEWS_API}/{acc}/{loc}/reviews?{urllib.parse.urlencode(q)}", tok)
        if avg is None:
            avg, total = r.get("averageRating"), r.get("totalReviewCount")
        reviews += r.get("reviews", [])
        page = r.get("nextPageToken", "")
        if not page or len(reviews) >= MAX_STORED * 3:
            break
    return avg, total, reviews


def build(avg, total, raw, title, meta):
    if avg is None or total is None:
        raise RuntimeError("Google's response had no averageRating/totalReviewCount — refusing to publish incomplete data.")
    items = []
    for rv in raw:
        rating = STARS.get(rv.get("starRating", ""))
        if not rating:
            continue
        reviewer = rv.get("reviewer", {}) or {}
        name = "Google user" if reviewer.get("isAnonymous") else (reviewer.get("displayName") or "Google user")
        items.append({
            "id": rv.get("reviewId") or rv.get("name", "").split("/")[-1],
            "name": name.strip(),
            "rating": rating,
            "text": clean_text(rv.get("comment", "")),
            "date": rv.get("createTime", ""),
            "updated": rv.get("updateTime", ""),
        })
    items.sort(key=lambda x: x["date"], reverse=True)
    return {
        "source": "Google Business Profile API",
        "platform": "Google",
        "business": title,
        "averageRating": round(float(avg), 1),
        "totalReviewCount": int(total),
        "profileUrl": meta.get("mapsUri", ""),
        "writeReviewUrl": meta.get("newReviewUri", ""),
        "reviews": items[:MAX_STORED],
    }


def main():
    cid, secret, refresh = (os.environ.get(k, "").strip() for k in ("GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", "GOOGLE_REFRESH_TOKEN"))
    if not (cid and secret and refresh):
        log("Google credentials are not configured yet (waiting for API approval). Nothing to do.")
        return 0
    try:
        tok = access_token(cid, secret, refresh)
        acc, loc, title, meta = find_location(tok)
        log(f"Location: {title} ({acc}/{loc})")
        avg, total, raw = fetch_reviews(tok, acc, loc)
        data = build(avg, total, raw, title, meta)
    except Exception as e:  # keep last good file, fail loudly
        log(f"ERROR: {e}")
        log("The existing data/google-reviews.json was NOT changed — the website keeps showing the last good data.")
        return 1

    old = {}
    if os.path.exists(OUT):
        try:
            old = json.load(open(OUT, encoding="utf-8"))
        except Exception:
            old = {}
    same = {k: v for k, v in old.items() if k not in ("checkedAt", "status")} == data
    last = old.get("checkedAt", "")
    fresh = False
    if last:
        try:
            fresh = datetime.now(timezone.utc) - datetime.fromisoformat(last.replace("Z", "+00:00")) < timedelta(days=HEARTBEAT_DAYS)
        except ValueError:
            pass
    if same and fresh and old.get("status") == "ok":
        log(f"No changes ({data['totalReviewCount']} reviews, {data['averageRating']}★). File left as is.")
        return 0
    out = {"status": "ok", "checkedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), **data}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.replace(tmp, OUT)
    log(f"Saved {len(data['reviews'])} reviews — {data['totalReviewCount']} total, {data['averageRating']}★.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
