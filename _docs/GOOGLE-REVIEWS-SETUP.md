# Google reviews — how the automatic sync works

**What it does:** once a day, GitHub runs `scripts/sync_google_reviews.py`. It reads your
reviews, average rating and total review count from Google's official Business Profile API
and saves them in `data/google-reviews.json`. The website reads that file and shows:

- the rating badge in the homepage hero
- the "Google reviews" item in the trust strip (home + surf lessons page)
- the rating, review count and latest reviews in every "Guest reviews" section
- a "See all Google reviews" button and a "Leave a Google review" link

Until the first successful sync, the site shows **no numbers at all** — only the
"See all Google reviews" button and a few guest quotes.

**Cost:** €0. Google's API is free for owners; GitHub Actions is free for public repositories.
No billing account or credit card is needed anywhere.

---

## Files

| File | What it is |
|---|---|
| `.github/workflows/sync-google-reviews.yml` | The daily schedule (05:17 UTC) |
| `scripts/sync_google_reviews.py` | The sync script (no extra software needed) |
| `data/google-reviews.json` | The review data. **Never edit by hand.** |
| `js/samba.js` (bottom) | Shows the data on the website |

---

## Setup after Google approves API access (about 15 minutes, once)

You'll create three secret values and store them in GitHub:
`GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REFRESH_TOKEN`.

1. **Turn on the APIs** — in Google Cloud Console (your "Samba Website Reviews" project),
   go to *APIs & Services → Library* and enable:
   *My Business Account Management API*, *My Business Business Information API*,
   *Google My Business API*.
2. **Consent screen** — *Google Auth Platform* (or *OAuth consent screen*): app name
   "Samba Website Reviews", your email, audience **External**. Then click **Publish app**
   so its status is **In production**. (In "Testing" mode Google expires the login after 7 days.)
3. **OAuth client** — *Credentials → Create credentials → OAuth client ID* → type
   **Web application** → under *Authorized redirect URIs* add
   `https://developers.google.com/oauthplayground` → Create. Copy the **Client ID** and **Client secret**.
4. **Refresh token** — open `https://developers.google.com/oauthplayground`:
   - click the ⚙️ gear → tick **Use your own OAuth credentials** → paste Client ID and secret
   - in the box on the left type `https://www.googleapis.com/auth/business.manage` → **Authorize APIs**
   - sign in with the Google account that owns the Business Profile. Google warns
     "Google hasn't verified this app" — that's expected because it's your own app:
     click **Advanced → Go to Samba Website Reviews** → **Continue/Allow**
   - click **Exchange authorization code for tokens** → copy the **Refresh token**
5. **GitHub secrets** — your repository → *Settings → Secrets and variables → Actions →
   New repository secret*. Add the three values with exactly these names:
   `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REFRESH_TOKEN`.
6. **First run** — *Actions* tab → **Sync Google reviews** → **Run workflow**.
   After a green tick, the site shows live reviews within a couple of minutes.

Never paste these values into the website files, emails or chats. They only belong in GitHub Secrets.

---

## If something goes wrong

- The script **never deletes or invents data**: if Google fails, the last good reviews stay online
  and the run is marked failed — GitHub emails you.
- *"invalid_grant" / token expired or revoked* → repeat step 4 and update `GOOGLE_REFRESH_TOKEN`.
  (Happens if you change the Google password, remove access, or the app is still in "Testing".)
- *"Several locations found"* → add a secret `GOOGLE_LOCATION` with the value shown in the error.
- *HTTP 403 / permission denied* → API access not approved yet, or step 1 not done.
- GitHub pauses scheduled jobs in public repositories after 60 days without activity. The sync
  updates the data file at least every 25 days to prevent this. If it ever shows as disabled,
  open *Actions → Sync Google reviews → Enable workflow*.

## Options

- How many reviews each section shows: `data-gr-limit` in the HTML (home: 4, lesson pages: 2).
- Reviews are shown newest first, **all star ratings included**, reviews without written text skipped.
