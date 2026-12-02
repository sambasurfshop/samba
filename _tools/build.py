#!/usr/bin/env python3
"""Generates the redesigned Samba Surf site (static HTML) into the preview folder."""
import os, json, html, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n_map import FR as FR_MAP, public
from PIL import Image

ROOT = "/home/claude/preview/samba-main"
SITE = "https://sambasurfshop.com"
WA = "212689885266"
PHONE = "+212 689 885 266"
EMAIL = "sambasurfshop@gmail.com"
MAPS = "https://maps.app.goo.gl/He7owQdCey4B1HmE9"
INSTA = "https://www.instagram.com/sambasurfshop"
TRIP = "https://www.tripadvisor.com/AttractionProductReview-g1554848-d27540474-Surf_Lessons_in_Taghazout_2_Hours-Taghazout_Souss_Massa.html"
GREVIEWS = "https://www.google.com/search?q=Samba+Surf+Shop+School+Taghazout+reviews"
ADDRESS = "N° 0 Route Taghazoute, 5 Quartier Tagh, Taghazout 80505, Morocco"
GA = "G-E30N6N1DLK"
ADS = "AW-17595297428"
# Consent Mode: these regions start as "denied" until the visitor accepts (EU/EEA, UK, Switzerland)
EEA = json.dumps(["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT","RO","SK","SI","ES","SE","IS","LI","NO","GB","CH"]).replace('"', "'")   # Google Ads tag (conversions are sent from js/samba.js)
GYG = ""      # GetYourGuide listing URL — add when confirmed by the owner
VIATOR = ""   # Viator listing URL — add when confirmed by the owner
TODAY = "2026-11-16"
esc = html.escape

def wa(text):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(text)}"

_dims = {}
def dims(src):
    p = os.path.join(ROOT, src)
    if p not in _dims:
        with Image.open(p) as im: _dims[p] = im.size
    return _dims[p]

def img(R, src, alt, cls="", eager=False, sizes=None, srcset=None):
    w, h = dims(src)
    a = f'<img src="{R}{src}" alt="{esc(alt)}" width="{w}" height="{h}"'
    if srcset: a += f' srcset="{srcset}" sizes="{sizes or "100vw"}"'
    a += ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    if cls: a += f' class="{cls}"'
    return a + ">"

# ---------------------------------------------------------------- icons
I = {
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.6-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35zM12.05 21.8h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.9-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.89 9.88zm8.41-18.3A11.81 11.81 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.9c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.9 0-3.18-1.24-6.17-3.48-8.4z"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.6 3.3-5.5 6.5-5.5s5.9 1.9 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18.5 14.8c1.7.7 2.7 2.4 3 5.2"/></svg>',
 "board": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 19C3 17 4 9 10 4c3-2.5 7-2 9 0s2.5 6 0 9c-5 6-13 7-15 5z"/><path d="M6.5 17.5 18 6"/></svg>',
 "wave": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M2 15c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2"/><path d="M2 20c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2"/><path d="M8 10c0-3.3 2.7-6 6-6 1.8 0 3.4.8 4.5 2-2.5-.2-4.5 1.6-4.5 4"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2.5 2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
 "insta": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "trip": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="7" cy="13" r="4"/><circle cx="17" cy="13" r="4"/><circle cx="7" cy="13" r="1" fill="currentColor"/><circle cx="17" cy="13" r="1" fill="currentColor"/><path d="M3 9c2.5-2.5 5.5-3.5 9-3.5S18.5 6.5 21 9"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "chev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
 "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 20s-7.5-4.6-9.3-9.2C1.4 7.4 3.6 4 7 4c2.1 0 3.6 1.2 5 3 1.4-1.8 2.9-3 5-3 3.4 0 5.6 3.4 4.3 6.8C19.5 15.4 12 20 12 20z"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg>',
 "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19 14 10"/></svg>',
 "sun": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
}

# ---------------------------------------------------------------- services
# price / was = from the current website. None = not on the current site -> "price on request".
SV = [
 dict(id="beginner", name="Beginner Group Surf Lesson", short="Beginner group lessons", url="courses/open-group-session.html",
      price=25, was=35, dur="2 hours", group="Max 6 people", level="Complete beginners", surf=True,
      img="images/open-group-session/7.webp", alt="Samba Surf beginner group with soft-top surfboards on Taghazout beach",
      tag="Most popular", blurb="Your first waves in a small, friendly group. Soft-top boards, waist-deep water and a coach right next to you.",
      nav="Small groups, all gear included"),
 dict(id="intermediate", name="Intermediate Surf Lesson", short="Intermediate lessons", url="courses/intermediate-surf-lessons.html",
      price=None, was=None, dur="Ask us", group="Ask us", level="You can already stand up", surf=True,
      img="images/open-group-session/17.webp", alt="Intermediate surfer riding a green wave in Taghazout",
      tag="Level up", blurb="Already standing up? Move from whitewater to green waves, learn to angle, turn and read the lineup.",
      nav="From whitewater to green waves"),
 dict(id="private", name="Private Surf Lesson (1:1)", short="Private lessons (1:1)", url="courses/private-surf-coaching.html",
      price=35, was=50, dur="2 hours", group="Just you + coach", level="All levels", surf=True,
      img="images/private-surf-coaching/3.webp", alt="Private surf lesson in Taghazout with a Samba coach",
      tag="Fastest progress", blurb="One coach, one surfer. Every minute is about you, your level and what you want to work on.",
      nav="One coach, all eyes on you"),
 dict(id="private-group", name="Private Group Surf Lesson", short="Private group lessons", url="courses/private-surf-coaching.html".replace("private-surf-coaching","private-group-surf"),
      price=30, was=43, dur="2 hours", group="Your group only", level="All levels", surf=True,
      img="images/private-group-surf/1.webp", alt="Couple taking a private group surf lesson in Taghazout",
      tag="Friends & family", blurb="A session just for your crew — couples, families or friends learning together at your own pace.",
      nav="Couples, families & friends"),
 dict(id="guiding", name="Surf Guiding", short="Surf guiding", url="courses/surf-guiding.html",
      price=None, was=None, dur="Ask us", group="Ask us", level="Independent surfers", surf=True,
      img="images/open-group-session/8.webp", alt="Surfer on a clean wave at a point break near Taghazout",
      tag="For surfers", blurb="You surf already — we know where it's breaking. Local knowledge of the spots, tides and conditions around Taghazout.",
      nav="Local knowledge, best spot of the day"),
]
AC = [
 dict(id="sandboarding", name="Sandboarding & Sunset Dunes Tour", short="Sandboarding", url="activities/sand-dunes.html",
      price=25, was=35, dur="4 hours", group="Sunset", level="No experience needed", surf=False,
      img="images/sand-dunes/9.webp", alt="Friends sandboarding down a dune near Taghazout at sunset",
      tag="Sunset trip", blurb="Slide down golden dunes, visit the coloured village of Aghroud, then Moroccan tea by the fire as the sun goes down.",
      nav="Dunes, tea & sunset"),
 dict(id="paradise", name="Paradise Valley Trip", short="Paradise Valley", url="activities/paradise-valley.html",
      price=30, was=50, dur="Half day", group="English / French guide", level="Easy 15-min hike", surf=False,
      img="images/paradise-valley/1.webp", alt="Natural turquoise pools in Paradise Valley near Taghazout",
      tag="Nature", blurb="Natural pools, palm-filled canyons, cliff jumps and a visit to an argan oil cooperative.",
      nav="Pools, palms & cliff jumps"),
 dict(id="surfskate", name="Surf Skate Lesson", short="Surf skate", url="activities/surf-skate.html",
      price=20, was=30, dur="2 hours", group="Max 6 people", level="All levels", surf=False,
      img="images/surf-skate/4.webp", alt="Taghazout skatepark overlooking the ocean",
      tag="Flat day fun", blurb="Train your surf moves on land at the Taghazout skatepark — perfect for flat days.",
      nav="Train surf moves on land"),
]
ALL = SV + AC
BY = {s["id"]: s for s in ALL}

# ---------------------------------------------------------------- reviews (all copied from the current website)
REVIEWS = [
 ("Kaitlin Mason", "Surf lesson", "Really good experience! We were very beginner and our instructor was very patient and helpful with very clear instruction and super attentive!! Would highly recommend anyone learning to surf in his little nervous about it!!"),
 ("TimCor", "Surf lesson", "Amazing surf lesson! It’s my first time in Taghazout, and Younes did an incredible job. A huge thank you — you guys are simply the best!"),
 ("Natasa Milanovic", "Surf lesson", "This is one of the best shops in Taghazout! If you want to surf it’s one of the best places ever with the most patient instructors! Would recommend 10/10"),
 ("The RevoS", "Surf lesson", "Amazing experience with Romyo, I had the most fun on the beach. Riding your first wave in the first hour is unbelievable yet totally achievable with Samba Surf. Totally recommend!"),
 ("Halima Laouadi", "Surf lessons", "I took a few lessons with Samba Surf, especially with Younes — amazing experience! If you want to learn or improve surfing in a supportive and fun environment, I highly recommend checking them out!"),
 ("Ema M.", "Surf shop", "We had an amazing time in Taghazout and the Samba surf shop helped a lot — we came back every time. Sofien was the kindest and always happy to help. Now we have hoodies to keep us warm from high-quality fabric."),
 ("Guest review", "Surf lesson", "It was an awesome experience. The instructors were very patient and knowledgeable. 10/10 would recommend."),
 ("Guest review", "Cours de surf", "Incroyable, superbe expérience et merci à Ayoub, très gentil!! À bientôt."),
 ("Guest review", "Surfkurs", "Hat super viel Spaß gemacht. Die Surflehrer waren sehr sympathisch."),
]

# ---------------------------------------------------------------- FAQ (from current website)
FAQ = [
 ("Do I need any surfing experience?", "Not at all. Our beginner lessons are made for people who have never surfed. If you already surf, we have intermediate lessons, private coaching and surf guiding."),
 ("Do I need to know how to swim?", "Basic comfort in the water is enough. Beginner lessons happen in waist-deep water, so you can always stand."),
 ("What is included in a surf lesson?", "All surf equipment — surfboard, wetsuit, leash and wax — plus your instructor. After the guided session you can keep the board and keep practising until the end of the day."),
 ("How long is a surf lesson?", "About 2 hours: meeting and gearing up at the shop, a short theory session on the beach, then around 1.5 hours in the water."),
 ("What should I bring?", "Swimwear to wear under the wetsuit, a towel, sunscreen and a bottle of water. We provide the board and wetsuit."),
 ("Where do we meet? Do you offer hotel pickup?", "For surf lessons we meet at Samba Surf Shop in Taghazout — it's central and easy to find. Hotel pickup isn't available for surf lessons. Message us on WhatsApp if you need directions."),
 ("Is there an age limit?", "Lessons are suitable for ages 6 and above. Children need to be accompanied by an adult."),
 ("What happens if the conditions are bad?", "If conditions are unsafe, we'll reschedule your lesson or give you a full refund. Your safety always comes first."),
 ("Can I rent a surfboard or wetsuit?", "Yes. We rent equipment for both beginners and experienced surfers — just drop by the shop or message us."),
 ("How do I book?", "Send us a message on WhatsApp or use the booking form. Tell us the lesson, the date and how many people — we'll confirm availability, usually within a few minutes."),
 ("When is the best time to learn to surf in Taghazout?", "You can learn all year round. Summer brings smaller, gentler waves and the warmest water, which is ideal for first-timers. From October to April the Atlantic swells are bigger and more consistent. A wetsuit is useful in every season — we provide one with every lesson."),
 ("How do I get to Taghazout?", "Taghazout is on Morocco's Atlantic coast, about 20 km north of Agadir along the coastal road. The nearest airport is Agadir Al Massira; the drive takes roughly 45–60 minutes by taxi or transfer. If you're staying in Tamraght, Aourir or Agadir, you can meet us at the shop in Taghazout."),
 ("What other activities do you offer?", "Besides surfing we organise sandboarding at the dunes, Paradise Valley trips and surf skate lessons, and we can help with desert trips, stand-up paddleboarding, horse riding and more."),
]

# ---------------------------------------------------------------- layout pieces
def og_jpg(src):
    """WhatsApp/Facebook previews are most reliable with JPG: make a 1200x630 JPG share image."""
    if src.endswith(".jpg"):
        return src
    out = "images/og/" + src.replace("/", "-").rsplit(".", 1)[0] + ".jpg"
    p = os.path.join(ROOT, out)
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        im = Image.open(os.path.join(ROOT, src)).convert("RGB")
        w, h = im.size; r = 1200 / 630
        if w / h > r: nw = int(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else: nh = int(w / r); im = im.crop((0, (h - nh) // 3, w, (h - nh) // 3 + nh))
        im.resize((1200, 630), Image.LANCZOS).save(p, "JPEG", quality=82, optimize=True, progressive=True)
    return out

def head(R, path, title, desc, og_img="images/og-samba-surf-lesson.jpg", schema=None, preload=None):
    canon = SITE + "/" + ("" if path == "index.html" else path)
    og_img = og_jpg(og_img)
    hreflang = ""
    if path in FR_MAP:
        hreflang = (f'<link rel="alternate" hreflang="en" href="{public(path)}">\n'
                    f'<link rel="alternate" hreflang="fr" href="{public(FR_MAP[path])}">\n'
                    f'<link rel="alternate" hreflang="x-default" href="{public(path)}">')
    sch = ""
    schema = [x for x in (schema or []) if x is not BUSINESS]
    if path != "404.html":
        schema = [BUSINESS] + ([WEBSITE] if path == "index.html" else []) + schema
    for s in schema:
        sch += '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
    pre = f'<link rel="preload" as="image" href="{R}{preload[0]}" imagesrcset="{preload[1]}" imagesizes="(min-width: 901px) 130vw, 100vw" fetchpriority="high">\n' if preload else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canon}">
{hreflang}
<meta name="theme-color" content="#14110F">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Samba Surf Shop &amp; School">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{R}images/fav/samba-fav-32x32.svg">
<link rel="icon" type="image/png" sizes="32x32" href="{R}images/fav/samba-fav-32x32.png">
<link rel="apple-touch-icon" sizes="180x180" href="{R}images/fav/samba-fav-192x192.png">
<link rel="manifest" href="{R}site.webmanifest">
{pre}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{R}css/samba.css?v=11">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500,region:{EEA}}});
gtag('consent','default',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});
try{{var ck=JSON.parse(localStorage.getItem('samba_consent_v1')||'null');if(ck&&Date.now()-ck.t<15724800000){{var cv=ck.g?'granted':'denied';gtag('consent','update',{{ad_storage:cv,ad_user_data:cv,ad_personalization:cv,analytics_storage:cv}});}}}}catch(e){{}}
gtag('set','ads_data_redaction',true);
gtag('js',new Date());gtag('config','{GA}');gtag('config','{ADS}');</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
{sch}</head>
'''

def header(R, cur, solid=False):
    def lk(u): return f'{R}{u}'
    def ac(u): return ' aria-current="page"' if cur == u else ""
    en_u = cur if cur in FR_MAP else "index.html"
    def switch(extra=""):
        return (f'<nav class="lang{extra}" aria-label="Language / Langue">'
                f'<a href="{lk(en_u)}" hreflang="en" lang="en" data-lang="en" aria-current="true" title="English">EN</a>'
                f'<a href="{lk(FR_MAP[en_u])}" hreflang="fr" lang="fr" data-lang="fr" title="Version française">FR</a></nav>')
    lessons = "".join(f'<a href="{lk(s["url"])}"><strong>{s["short"]}</strong><small>{s["nav"]}</small></a>' for s in SV)
    acts = "".join(f'<a href="{lk(s["url"])}"><strong>{s["short"]}</strong><small>{s["nav"]}</small></a>' for s in AC)
    m_less = "".join(f'<a href="{lk(s["url"])}">{s["short"]}</a>' for s in SV)
    m_acts = "".join(f'<a href="{lk(s["url"])}">{s["short"]}</a>' for s in AC)
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr{' hdr--solid' if solid else ''}">
 <div class="wrap hdr__in">
  <a class="logo" href="{lk('index.html')}" aria-label="Samba Surf Shop &amp; School — home"><img src="{R}images/samba-logo-sm.webp" alt="Samba Surf Shop Taghazout" width="440" height="185"></a>
  <nav class="nav" aria-label="Main">
   <div class="dd"><button type="button" aria-haspopup="true">Surf lessons {I['chev']}</button><div class="dd__panel">{lessons}<a class="dd__all" href="{lk('surf-packages.html')}">Compare all surf lessons →</a></div></div>
   <div class="dd"><button type="button" aria-haspopup="true">Activities {I['chev']}</button><div class="dd__panel">{acts}<a class="dd__all" href="{lk('activities.html')}">All activities →</a></div></div>
   <a href="{lk('about.html')}"{ac('about.html')}>About</a>
   <a href="{lk('index.html')}#reviews">Reviews</a>
   <a href="{lk('gallery.html')}"{ac('gallery.html')}>Gallery</a>
   <a href="{lk('faq.html')}"{ac('faq.html')}>FAQ</a>
   <a href="{lk('contact.html')}"{ac('contact.html')}>Contact</a>
  </nav>
  <div class="hdr__cta">
   {switch()}
   <a class="btn btn--primary btn--sm" href="{lk('contact.html')}#book">Book now {I['arrow']}</a>
   <button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span></button>
  </div>
 </div>
</header>
<nav class="mnav" id="mnav" aria-label="Mobile">
 <div class="mnav__group mnav__lang">{switch(" lang--menu")}</div>
 <div class="mnav__group"><a href="{lk('index.html')}">Home</a></div>
 <div class="mnav__group"><div class="mnav__label">Surf lessons</div><div class="mnav__sub">{m_less}<a href="{lk('surf-packages.html')}">Compare all lessons →</a></div></div>
 <div class="mnav__group"><div class="mnav__label">Activities</div><div class="mnav__sub">{m_acts}</div></div>
 <div class="mnav__group"><a href="{lk('about.html')}">About us</a><a href="{lk('index.html')}#reviews">Reviews</a><a href="{lk('gallery.html')}">Gallery</a><a href="{lk('faq.html')}">FAQ</a><a href="{lk('contact.html')}">Contact</a></div>
 <div class="mnav__foot">
  <a class="btn btn--wa btn--block" href="{wa("Hi Samba! I'd like to book a surf lesson.")}" target="_blank" rel="noopener">{I['wa']} Book on WhatsApp</a>
  <a class="btn btn--ghost btn--block" href="tel:+212689885266">{I['phone']} Call {PHONE}</a>
  <p>Samba Surf Shop &amp; School · Taghazout, Morocco</p>
 </div>
</nav>
<main id="main">
'''

def footer(R):
    def lk(u): return f'{R}{u}'
    return f'''</main>
<footer class="ftr">
 <div class="wrap">
  <div class="ftr__top">
   <div class="ftr__brand">
    <img src="{R}images/samba-logo-sm.webp" alt="Samba Surf Shop Taghazout" width="440" height="185" loading="lazy">
    <p>Surf school and surf shop run by a local crew in Taghazout, Morocco. Lessons for every level, board rental and adventures beyond the waves.</p>
    <div class="social">
     <a href="{INSTA}" target="_blank" rel="noopener" aria-label="Samba Surf on Instagram">{I['insta']}</a>
     <a href="{MAPS}" target="_blank" rel="noopener" aria-label="Samba Surf on Google Maps">{I['pin']}</a>
     <a href="{TRIP}" target="_blank" rel="noopener" aria-label="Samba Surf on Tripadvisor">{I['trip']}</a>
     <a href="{wa("Hi Samba!")}" target="_blank" rel="noopener" aria-label="Chat with Samba Surf on WhatsApp">{I['wa']}</a>
    </div>
   </div>
   <div><h4>Surf lessons</h4><ul>{"".join(f'<li><a href="{lk(s["url"])}">{s["short"]}</a></li>' for s in SV)}<li><a href="{lk('surf-packages.html')}">Compare lessons</a></li></ul></div>
   <div><h4>Explore</h4><ul>{"".join(f'<li><a href="{lk(s["url"])}">{s["short"]}</a></li>' for s in AC)}<li><a href="{lk('learn-to-surf-taghazout.html')}">Learn to surf in Taghazout</a></li><li><a href="{lk('about.html')}">About us</a></li><li><a href="{lk('gallery.html')}">Gallery</a></li><li><a href="{lk('faq.html')}">FAQ</a></li></ul></div>
   <div><h4>Visit &amp; contact</h4><ul>
    <li><a href="{MAPS}" target="_blank" rel="noopener">Samba Surf Shop<br>Taghazout, Agadir — Morocco</a></li>
    <li><a href="tel:+212689885266">{PHONE}</a></li>
    <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li>Open daily · 9:00–22:00</li>
    <li class="ftr__find">Find us on <a href="{MAPS}" target="_blank" rel="noopener">Google Maps</a> · <a href="{TRIP}" target="_blank" rel="noopener">Tripadvisor</a>{(' · <a href="' + GYG + '" target="_blank" rel="noopener">GetYourGuide</a>') if GYG else ''}{(' · <a href="' + VIATOR + '" target="_blank" rel="noopener">Viator</a>') if VIATOR else ''}</li>
   </ul></div>
  </div>
  <div class="ftr__bot"><span>© <span id="yr">2026</span> Samba Surf Shop &amp; School · Taghazout, Morocco</span><span><a href="{lk('contact.html')}">Contact</a> · <a href="{lk('privacy.html')}">Privacy</a> · <a href="#" data-consent-open>Cookie settings</a> · <a href="{lk('sitemap.xml')}">Sitemap</a></span></div>
 </div>
</footer>
<a class="wa" href="{wa("Hi Samba! I'd like to book a surf lesson.")}" target="_blank" rel="noopener" aria-label="Book on WhatsApp">{I['wa']}<span class="wa__txt">Book on WhatsApp</span><span class="wa__dot" aria-hidden="true"></span></a>
<script src="{R}js/samba.js?v=14" defer></script>
</body>
</html>
'''

def write(path, content):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f: f.write(content)

def R_of(path): return "../" * path.count("/")

def phero(R, crumbs, eyebrow, h1, sub, image, alt, actions=""):
    cr = '<nav class="crumbs" aria-label="Breadcrumb"><a href="' + R + 'index.html">Home</a>'
    for name, url in crumbs:
        cr += '<span aria-hidden="true">/</span>' + (f'<a href="{R}{url}">{name}</a>' if url else f'<span aria-current="page">{name}</span>')
    cr += "</nav>"
    return f'''<section class="phero">
 <div class="phero__media">{img(R, image, alt, eager=True)}</div>
 <div class="wrap phero__in">{cr}<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p>{sub}</p>{('<div class="actions" style="margin-top:24px">'+actions+'</div>') if actions else ''}</div>
</section>
'''

def price_html(s, big=False):
    if s["price"]:
        return f'<div class="price">{"<s>€"+str(s["was"])+"</s>" if s["was"] else ""}€{s["price"]}<small>per person</small></div>'
    return '<div class="price price--ask">Price on request<small>Message us for details</small></div>'

def card(R, s, d=0):
    chips = "".join(f"<li>{x}</li>" for x in (s["dur"], s["group"], s["level"]) if x and x != "Ask us")
    tagcls = " card__tag--hot" if s["tag"] in ("Most popular",) else ""
    return f'''<article class="card rv-up" data-d="{d}">
 <div class="card__img">{img(R, s["img"], s["alt"])}<span class="card__tag{tagcls}">{s["tag"]}</span></div>
 <div class="card__body">
  <h3><a class="card__link" href="{R}{s["url"]}">{s["name"]}</a></h3>
  <p>{s["blurb"]}</p>
  <ul class="chips">{chips}</ul>
  <div class="card__foot">{price_html(s)}<span class="link-arrow">Details {I['arrow']}</span></div>
 </div>
</article>'''

def trust():
    items = [("clock", "2-hour lessons", "Theory + 1.5 h in the water"),
             ("users", "Small groups", "Max 6 per group lesson"), ("board", "All gear included", "Board, wetsuit, leash, wax"),
             ("wave", "From €25", "Group lesson per person")]
    gli = f'<li data-gr-trust>{I["star"]}<span><b data-gr="trustTitle">Google reviews</b><small data-gr="trustSub">See what our guests say</small></span></li>'
    return '<section class="trust" aria-label="Why surf with Samba"><ul class="wrap trust__list">' + gli + "".join(
        f'<li>{I[i]}<span><b>{a}</b><small>{b}</small></span></li>' for i, a, b in items) + "</ul></section>\n"

def quotes(n=4, start=0):
    out = ""
    for name, what, text in REVIEWS[start:start + n]:
        ini = "".join(w[0] for w in name.split()[:2]).upper() if name != "Guest review" else "★"
        out += f'''<figure class="quote rv-up"><blockquote translate="no">“{esc(text)}”</blockquote><figcaption><i aria-hidden="true">{ini}</i><span><b translate="no">{esc(name)}</b><span>{esc(what)}</span></span></figcaption></figure>'''
    return out

def reviews_section(R, dark=True, n=4, start=0, sid="reviews"):
    return f'''<section class="sec {'sec--dark' if dark else 'sec--white'}" id="{sid}">
 <div class="wrap rv">
  <div class="rv-up">
   <p class="eyebrow">Guest reviews</p>
   <h2>Loved by surfers in Taghazout</h2>
   <div class="rv__live" data-gr-summary hidden>
    <div class="rv__score" data-gr="rating"></div>
    <div class="gstars gstars--lg" data-gr="stars" role="img"></div>
    <p class="rv__based">Based on <b data-gr="count"></b> Google reviews</p>
    <p class="rv__sync">{I['check']}<span>Live from Google · updated daily</span></p>
   </div>
   <p class="lede" data-gr-fallback>Hundreds of guests have shared their experience with Samba. Read their reviews on Google and Tripadvisor.</p>
   <div class="actions"><a class="btn btn--primary" data-gr-link href="{MAPS}" target="_blank" rel="noopener">See all Google reviews {I['arrow']}</a><a class="btn {'btn--ghost' if dark else 'btn--line'}" href="{TRIP}" target="_blank" rel="noopener">Tripadvisor</a></div>
   <p class="rv__write" data-gr-write hidden><a href="#" target="_blank" rel="noopener">Surfed with us? Leave a Google review →</a></p>
  </div>
  <div class="quotes" data-gr-list data-gr-limit="{n}">{quotes(n, start)}</div>
 </div>
</section>
'''

def faq_html(items, center=False):
    return f'<div class="faq{" faq--center" if center else ""}">' + "".join(
        f'<details class="rv-up"><summary>{esc(q)}</summary><div class="faq__a"><p>{esc(a)}</p></div></details>' for q, a in items) + "</div>"

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def crumbs_schema(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u} for i, (n, u) in enumerate(trail)]}

BUSINESS = {
 "@context": "https://schema.org",
 "@type": ["LocalBusiness", "SportsActivityLocation", "SportingGoodsStore"],
 "@id": SITE + "/#business",
 "name": "Samba Surf Shop & School",
 "alternateName": "Samba Surf Taghazout",
 "url": SITE + "/",
 "logo": SITE + "/images/samba-logo.png",
 "image": [SITE + "/images/og-samba-surf-lesson.jpg", SITE + "/images/open-group-session/7.webp", SITE + "/assets/about-samba-surf.webp"],
 "description": "Surf school and surf shop in Taghazout, Morocco. Beginner group lessons, private surf lessons, intermediate coaching, surf guiding, board rental, sandboarding and Paradise Valley trips.",
 "telephone": "+212689885266", "email": EMAIL, "priceRange": "€€",
 "address": {"@type": "PostalAddress", "streetAddress": "N° 0 Route Taghazoute, 5 Quartier Tagh", "addressLocality": "Taghazout", "addressRegion": "Souss-Massa", "postalCode": "80505", "addressCountry": "MA"},
 "geo": {"@type": "GeoCoordinates", "latitude": 30.5441, "longitude": -9.7087},
 "hasMap": MAPS,
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "09:00", "closes": "22:00"}],
 "contactPoint": {"@type": "ContactPoint", "telephone": "+212689885266", "contactType": "customer service", "availableLanguage": ["en", "fr", "ar"]},
 "areaServed": [{"@type": "Place", "name": "Taghazout"}, {"@type": "Place", "name": "Tamraght"}, {"@type": "Place", "name": "Aourir"}, {"@type": "Place", "name": "Agadir"}],
 "knowsLanguage": ["en", "fr", "ar"],
 "sameAs": [x for x in (INSTA + "/", TRIP, MAPS, GYG, VIATOR) if x],
 "founder": {"@type": "Person", "name": "Youness Wakrim"},
}

BUSINESS["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Surf lessons and activities in Taghazout", "itemListElement": [
    dict({"@type": "Offer", "itemOffered": {"@type": "Service", "name": x["name"], "url": SITE + "/" + x["url"]}},
         **({"price": str(x["price"]), "priceCurrency": "EUR"} if x["price"] else {})) for x in ALL]}
WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "name": "Samba Surf Shop & School",
           "alternateName": ["Samba Surf", "Samba Surf Taghazout"], "url": SITE + "/", "inLanguage": "en", "publisher": {"@id": SITE + "/#business"}}

TRIPS = {"sandboarding": ["Aghroud village", "Sand dunes near Taghazout"], "paradise": ["Argan oil cooperative", "Paradise Valley"]}

def service_schema(s):
    if s["id"] in TRIPS:
        d = {"@context": "https://schema.org", "@type": "TouristTrip", "name": s["name"], "description": s["blurb"],
             "touristType": ["Adventure travellers", "Families", "Groups of friends"], "provider": {"@id": SITE + "/#business"},
             "url": SITE + "/" + s["url"], "image": SITE + "/" + s["img"],
             "itinerary": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Place", "name": n}} for i, n in enumerate(TRIPS[s["id"]])]}}
        if s["price"]:
            d["offers"] = {"@type": "Offer", "price": str(s["price"]), "priceCurrency": "EUR", "url": SITE + "/" + s["url"], "availability": "https://schema.org/InStock"}
        return d
    d = {"@context": "https://schema.org", "@type": "Service", "name": s["name"] + " in Taghazout",
         "serviceType": "Surf lesson" if s["surf"] else "Tour / activity", "description": s["blurb"],
         "provider": {"@id": SITE + "/#business"}, "areaServed": {"@type": "Place", "name": "Taghazout, Morocco"},
         "url": SITE + "/" + s["url"], "image": SITE + "/" + s["img"]}
    if s["price"]:
        d["offers"] = {"@type": "Offer", "price": str(s["price"]), "priceCurrency": "EUR", "url": SITE + "/" + s["url"], "availability": "https://schema.org/InStock"}
    return d

def booking(R, title="Book your session", intro=None, selected=None):
    opts = ""
    for grp, lst in (("Surf lessons", SV), ("Activities", AC)):
        opts += f'<optgroup label="{grp}">'
        for s in lst:
            p = ""
            sel = " selected" if s["id"] == selected else ""
            opts += f'<option value="{s["id"]}" data-price="{s["price"] or 0}" data-surf="{1 if s["surf"] else 0}"{sel}>{s["name"]}{p}</option>'
        opts += "</optgroup>"
    intro = intro or "Pick your lesson and date. Your request opens in WhatsApp, already filled in — just press send."
    return f'''<form id="bookForm" class="form rv-up" novalidate>
 <h3>{title}</h3>
 <p class="muted" style="font-size:.94rem;margin:0">{intro}</p>
 <div class="fgrid">
  <div class="field full"><label for="bf-service">Lesson or activity</label><select id="bf-service" required>{opts}</select></div>
  <div class="field"><label for="bf-date">Preferred date</label><input id="bf-date" type="date" required></div>
  <div class="field"><label for="bf-time">Preferred time</label><select id="bf-time"><option>Morning</option><option>Afternoon</option><option selected>Flexible</option></select></div>
  <div class="field"><label for="bf-people">Number of people</label><div class="stepper"><button type="button" data-step="-" aria-label="One less person">−</button><input id="bf-people" type="number" inputmode="numeric" min="1" max="30" value="1" required><button type="button" data-step="+" aria-label="One more person">+</button></div></div>
  <div class="field" id="bf-level-wrap"><label for="bf-level">Surf level</label><select id="bf-level"><option>Never surfed</option><option>Beginner</option><option>Intermediate</option><option>Advanced</option></select></div>
  <div class="field full"><label for="bf-name">Your name</label><input id="bf-name" type="text" autocomplete="name" placeholder="First and last name" required></div>
  <div class="field full"><label for="bf-notes">Anything we should know? <span class="muted" style="font-weight:500">(optional)</span></label><textarea id="bf-notes" placeholder="Questions, ages of kids, where you're staying…"></textarea></div>
 </div>
 <div class="estimate"><span id="bf-est-lbl">Estimated total</span><b id="bf-est">€25</b></div>
 <button class="btn btn--wa btn--block" type="submit">{I['wa']} Send request on WhatsApp</button>
 <p class="form__note">This is a booking request — we confirm availability on WhatsApp. No payment needed now.</p>
</form>'''

def book_section(R, selected=None, sand=True):
    return f'''<section class="sec {'sec--sand' if sand else ''}" id="book">
 <div class="wrap book">
  <div class="book__side rv-up">
   <p class="eyebrow">Easy booking</p>
   <h2>Your next wave is one message away.</h2>
   <p class="lede">No accounts, no payment forms. Tell us what you'd like to do and we'll confirm on WhatsApp — usually within a few minutes.</p>
   <ul class="ticks">
    <li>{I['check']}<span><b>Fill in 30 seconds</b><span>Lesson, date, number of people.</span></span></li>
    <li>{I['check']}<span><b>Opens WhatsApp, ready to send</b><span>Your details are already written for you.</span></span></li>
    <li>{I['check']}<span><b>We confirm your spot</b><span>No payment needed to send a request.</span></span></li>
   </ul>
   <p class="muted" style="font-size:.95rem">Prefer to talk? Call <a class="link-arrow" href="tel:+212689885266">{PHONE}</a></p>
  </div>
  {booking(R, selected=selected)}
 </div>
</section>
'''

def cta_band(R, h, p, image="images/contact-hero.jpg", alt="Surfers walking on Taghazout beach at sunset", msg="Hi Samba! I'd like to book a surf lesson."):
    return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="cta rv-up">{img(R, image, alt)}
<p class="eyebrow">Ready when you are</p><h2>{h}</h2><p>{p}</p>
<div class="actions"><a class="btn btn--wa" href="{wa(msg)}" target="_blank" rel="noopener">{I['wa']} Book on WhatsApp</a><a class="btn btn--ghost" href="{R}contact.html#book">Use the booking form</a></div></div></div></section>
'''

def marquee(R, imgs):
    tags = "".join(img(R, s, a) for s, a in imgs)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee__track">{tags}{tags}</div></div>'

# ================================================================ HOME
def home():
    p, R = "index.html", ""
    srcset = "images/hero-samba-768.webp 768w, images/hero-samba-1200.webp 1200w, images/hero-samba-1920.webp 1920w, images/hero-samba-2576.webp 2576w"
    h = head(R, p, "Surf School in Taghazout, Morocco | Samba Surf Shop & School",
             "Surf lessons in Taghazout with a friendly local crew. Beginner group lessons from €25, private lessons, intermediate coaching and surf guiding. Book on WhatsApp.",
             schema=[BUSINESS, faq_schema(FAQ[:6])])
    h += header(R, p)
    h += f'''<section class="hero">
 <div class="hero__media hero__media--samba"><picture><source media="(max-width: 900px) and (orientation: portrait)" srcset="images/hero-samba-portrait-700.webp 700w, images/hero-samba-portrait-1350.webp 1350w" sizes="(max-width: 640px) 95vh, 79vh" width="1350" height="1714"><img src="images/hero-samba-1200.webp" srcset="{srcset}" sizes="(min-width: 901px) 130vw, 100vw" alt="Samba Surf student riding a wave on a soft-top surfboard in Taghazout, Morocco" width="2576" height="1714" fetchpriority="high"></picture></div>
 <div class="wrap hero__in">
  <a class="rating-chip rv-in" href="#reviews" data-gr-chip hidden><b data-gr="rating"></b><span class="stars" aria-hidden="true">★★★★★</span><span data-gr="chipText"></span></a>
  <p class="eyebrow rv-in">Taghazout · Morocco · All levels</p>
  <h1 class="rv-in">Surf school in <span class="hl">Taghazout</span>, Morocco</h1>
  <p class="hero__lede rv-in">Catch your first wave — or your best one yet — with Samba. Surf lessons in Taghazout on Morocco's Atlantic coast, with friendly local coaches, good equipment and a lesson built around your level. Just show up ready to have fun.</p>
  <div class="actions rv-in"><a class="btn btn--primary" href="{wa("Hi Samba! I'd like to book a surf lesson.")}" target="_blank" rel="noopener">{I['wa']} Book on WhatsApp</a><a class="btn btn--ghost" href="#lessons">See surf lessons</a></div>
 </div>
 <span class="scroll-cue" aria-hidden="true">Scroll</span>
</section>
'''
    h += trust()
    # lessons
    h += f'''<section class="sec" id="lessons">
 <div class="wrap">
  <div class="sec-head"><div class="rv-up"><p class="eyebrow">Surf lessons</p><h2>Surf lessons in Taghazout for every level</h2><p class="lede">From your very first wave to finding the best spot of the day. Not sure which one? Message us and we'll help you choose.</p></div><a class="btn btn--line rv-up" href="surf-packages.html">Compare all lessons</a></div>
  <div class="lessons-grid">{"".join(card(R, s, i % 3 + 1) for i, s in enumerate(SV))}</div>
 </div>
</section>
'''
    # about
    h += f'''<section class="sec sec--sand" id="about">
 <div class="wrap split">
  <div class="stack rv-up">
   <div class="stack__main">{img(R, "assets/about-samba-surf.webp", "The Samba Surf team in front of the surf shop in Taghazout")}</div>
   <div class="stack__mini">{img(R, "images/open-group-session/27.webp", "Surf instructor teaching the pop-up on the sand")}</div>
   <div class="stack__badge"><b>Local</b>Taghazout crew</div>
  </div>
  <div class="rv-up">
   <p class="eyebrow">Real people. Real waves.</p>
   <h2>Your local surf crew in Taghazout</h2>
   <p class="lede">Samba Surf Shop was created from a love for the ocean and the joy of sharing it. For us, surfing is more than a sport — it's a way to connect with people from all around the world.</p>
   <ul class="ticks">
    <li>{I['check']}<span><b>Patient, personal coaching</b><span>Clear tips in and out of the water, at your pace.</span></span></li>
    <li>{I['check']}<span><b>Everything you need</b><span>Surfboard, wetsuit, leash and wax — all included.</span></span></li>
    <li>{I['check']}<span><b>Keep surfing after class</b><span>Keep your board until the end of the day and practise what you learned.</span></span></li>
   </ul>
   <a class="btn btn--dark" href="about.html">Meet the Samba crew {I['arrow']}</a>
  </div>
 </div>
</section>
'''
    steps = [("assets/why-taghazout-samba.webp", "Taghazout bay at sunset", "01 · At the shop", "Meet & gear up", "Meet your coach at Samba Surf Shop, get your wetsuit and the right board for your level."),
             ("images/open-group-session/2.webp", "Beginners learning on the sand before surfing", "02 · On the sand", "Beach theory", "The pop-up, paddling, balance and ocean safety — the essentials in 10–15 minutes."),
             ("images/open-group-session/22.webp", "Surf coach helping a student catch a wave", "03 · In the water", "Catch your waves", "About 1.5 hours in waist-deep water, with help and encouragement on every wave."),
             ("assets/here-surfers-samba-4.webp", "Surfers relaxing on the beach after a lesson", "04 · After", "Feedback & free surf", "Get tips for next time, then keep the board and keep practising until the end of the day.")]
    h += '<section class="sec sec--white"><div class="wrap"><div class="sec-head"><div class="rv-up"><p class="eyebrow">Your first session</p><h2>What actually happens?</h2><p class="lede">Easy from the first hello to your first wave. Here’s how a 2-hour lesson works.</p></div></div><ol class="steps">'
    for i, (s, a, no, t, d) in enumerate(steps):
        h += f'<li class="step rv-up" data-d="{i+1}"><div class="step__img">{img(R, s, a)}</div><div class="step__body"><div class="step__no">{no}</div><h3>{t}</h3><p>{d}</p></div></li>'
    h += "</ol></div></section>\n"
    h += reviews_section(R)
    # activities
    h += f'''<section class="sec">
 <div class="wrap">
  <div class="sec-head"><div class="rv-up"><p class="eyebrow">Beyond the waves</p><h2>Sandboarding, valleys &amp; skate</h2><p class="lede">Flat day, or rest day? Explore the dunes, canyons and skatepark around Taghazout with our local team.</p></div><a class="btn btn--line rv-up" href="activities.html">All activities</a></div>
  <div class="grid grid--3">{"".join(card(R, s, i + 1) for i, s in enumerate(AC))}</div>
 </div>
</section>
'''
    h += '<section aria-label="Photos from Samba Surf" style="padding-bottom:clamp(56px,8vw,96px)">' + marquee(R, [
        ("images/open-group-session/16.webp", ""), ("images/sand-dunes/2.webp", ""), ("images/open-group-session/25.webp", ""),
        ("assets/here-surfers-samba-2.webp", ""), ("images/paradise-valley/11.webp", ""), ("images/open-group-session/26.webp", ""),
        ("images/private-surf-coaching/2.webp", ""), ("images/sand-dunes/14.webp", ""), ("images/open-group-session/4.webp", ""),
        ("images/shop/1.webp", "")]) + '<div class="wrap center" style="margin-top:28px"><a class="link-arrow" href="gallery.html">See the full gallery ' + I['arrow'] + '</a></div></section>\n'
    h += f'''<section class="sec sec--white" id="faq">
 <div class="wrap">
  <div class="sec-head center" style="justify-content:center"><div class="rv-up"><p class="eyebrow">Good to know</p><h2>Questions before your first lesson</h2></div></div>
  {faq_html(FAQ[:6], center=True)}
  <p class="center" style="margin-top:28px"><a class="link-arrow" href="faq.html">All questions &amp; answers {I['arrow']}</a> &nbsp;·&nbsp; <a class="link-arrow" href="learn-to-surf-taghazout.html">Beginner's guide to surfing in Taghazout {I['arrow']}</a></p>
 </div>
</section>
'''
    h += book_section(R)
    h += f'''<section class="sec">
 <div class="wrap split">
  <div class="rv-up"><p class="eyebrow">Find us</p><h2>In the heart of Taghazout</h2>
   <p class="lede">Lessons start at the shop, a short walk from the beach. Come by to say hi, rent a board or ask about the waves.</p>
   <ul class="ticks">
    <li>{I['pin']}<span><b>Samba Surf Shop</b><span>{ADDRESS}</span></span></li>
    <li>{I['clock']}<span><b>Open every day</b><span>9:00 – 22:00</span></span></li>
    <li>{I['phone']}<span><b>Phone &amp; WhatsApp</b><span>{PHONE}</span></span></li>
   </ul>
   <div class="actions"><a class="btn btn--dark" href="{MAPS}" target="_blank" rel="noopener">{I['pin']} Get directions</a><a class="btn btn--line" href="contact.html">Contact us</a></div>
  </div>
  <a class="mapcard rv-up" href="{MAPS}" target="_blank" rel="noopener" aria-label="Open Samba Surf Shop in Google Maps">{img(R, "images/galery-hero.webp", "Two surfers walking along Taghazout beach")}<div><p class="eyebrow">Google Maps</p><h3>Samba Surf Shop &amp; School</h3><span class="link-arrow" style="color:#fff">Open map {I['arrow']}</span></div></a>
 </div>
</section>
'''
    h += footer(R)
    write(p, h)

# ================================================================ LESSON / ACTIVITY DETAIL
STD_ROADMAP = [
 ("Meet & gear up at Samba Surf Shop", "10–15 min", "Meet your instructor at the shop, get your wetsuit and choose the board that fits your level. Then you head to the beach together."),
 ("Beach theory", "10–15 min", "The basics on the sand: the pop-up, paddling and balance, ocean safety and how waves work."),
 ("Hit the water", "about 1.5 hours", "Into waist-deep water with your instructor. Practise paddling, standing up and catching waves — with help every step of the way."),
 ("Break & feedback", "", "Relax, drink some water and get personal tips to improve your next session."),
 ("Free surf time", "optional, until the end of the day", "After the guided session you can keep the board and carry on practising on your own for as long as you like."),
]
STD_BRING = ["Swimwear (to wear under the wetsuit)", "Towel", "Sunscreen", "A bottle of water"]

def detail_page(s, h1, sub, hero_img, hero_alt, title, desc, intro_h, intro_p, bullets, roadmap, inc, notinc, photos, faqs, extra="", crumbs_parent=("Surf lessons", "surf-packages.html"), bring=None, facts=None, pcard_items=None, related=None, roadmap_title="How the session works"):
    p = s["url"]; R = R_of(p)
    msg = f"Hi Samba! I'd like to book the {s['name']}."
    trail = [("Home", ""), (crumbs_parent[0], crumbs_parent[1]), (s["name"], p)]
    h = head(R, p, title, desc, og_img=s["img"].replace(".webp", ".webp"), schema=[service_schema(s), crumbs_schema(trail), faq_schema(faqs)])
    h += header(R, p)
    h += phero(R, [crumbs_parent, (s["short"].capitalize() if s["short"][0].islower() else s["short"], None)], s["tag"], h1, sub, hero_img, hero_alt,
               actions=f'<a class="btn btn--primary" href="{wa(msg)}" target="_blank" rel="noopener">{I["wa"]} Book on WhatsApp</a><a class="btn btn--ghost" href="#details">What\'s included</a>')
    facts = facts or [("Duration", s["dur"]), ("Group", s["group"]), ("Level", s["level"]), ("Price", f"€{s['price']} pp" if s["price"] else "On request")]
    fx = "".join(f"<li><small>{a}</small><b>{b}</b></li>" for a, b in facts)
    if s["price"]:
        pr = f'<span class="pcard__badge">Special price</span><div class="pcard__price"><s>€{s["was"]}</s>€{s["price"]}</div><p class="pcard__per">per person · {s["dur"]}</p>' if s["was"] else f'<div class="pcard__price">€{s["price"]}</div><p class="pcard__per">per person · {s["dur"]}</p>'
    else:
        pr = '<span class="pcard__badge">Ask us</span><div class="pcard__price" style="font-size:2rem">Price on request</div><p class="pcard__per">Message us — we reply within minutes.</p>'
    pitems = "".join(f"<li>{I['check']}<span>{x}</span></li>" for x in (pcard_items or inc[:5]))
    bl = "".join(f"<li>{I['check']}<span><b>{a}</b><span>{b}</span></span></li>" for a, b in bullets)
    rm = "".join(f'<li><h3>{t}{(" <small>"+d+"</small>") if d else ""}</h3><p>{x}</p></li>' for t, d, x in roadmap)
    ph = "".join(f'<a href="{R}gallery.html">{img(R, a, b)}</a>' for a, b in photos[:5])
    bring = bring or STD_BRING
    h += f'''<section class="sec" id="details">
 <div class="wrap detail">
  <div class="prose">
   <ul class="facts rv-up">{fx}</ul>
   <div class="rv-up"><p class="eyebrow">Why this lesson</p><h2>{intro_h}</h2><p class="lede">{intro_p}</p><ul class="ticks">{bl}</ul></div>
   {extra}
   <h2 class="rv-up">{roadmap_title}</h2>
   <ol class="roadmap rv-up">{rm}</ol>
   <h2 class="rv-up">What's included</h2>
   <div class="inc rv-up"><div><h3>Included</h3><ul>{"".join(f"<li>{x}</li>" for x in inc)}</ul></div><div class="no"><h3>Not included</h3><ul>{"".join(f"<li>{x}</li>" for x in notinc)}</ul></div></div>
   <h2 class="rv-up">What to bring</h2>
   <ul class="chips rv-up" style="gap:8px">{"".join(f'<li style="font-size:.9rem;padding:8px 14px">{x}</li>' for x in bring)}</ul>
   <h2 class="rv-up">Captured moments</h2>
   <div class="photos rv-up">{ph}</div>
   <h2 class="rv-up">Common questions</h2>
   {faq_html(faqs)}
  </div>
  <aside class="pcard rv-up" aria-label="Price and booking">
   {pr}
   <ul>{pitems}</ul>
   <a class="btn btn--wa" href="{wa(msg)}" target="_blank" rel="noopener">{I['wa']} Book on WhatsApp</a>
   <a class="btn btn--ghost" href="{R}contact.html?service={s['id']}#book">Choose a date</a>
   <p class="pcard__small">No payment now · We confirm on WhatsApp</p>
  </aside>
 </div>
</section>
'''
    h += reviews_section(R, dark=False, n=2, start=(ALL.index(s) * 2) % 8)
    rel = related or [x for x in ALL if x is not s][:3]
    h += f'<section class="sec sec--sand"><div class="wrap"><div class="sec-head"><div class="rv-up"><p class="eyebrow">You might also like</p><h2>More ways to ride</h2></div></div><div class="grid grid--3">{"".join(card(R, x, i+1) for i, x in enumerate(rel))}</div></div></section>\n'
    h += book_section(R, selected=s["id"], sand=False)
    h += footer(R)
    write(p, h)

def lesson_pages():
    INC = ["Surfboard (soft-top for beginners)", "Wetsuit, leash and wax", "Local surf instructor", "Ocean safety introduction", "Board until the end of the day"]
    NOT = ["Lunch", "Beach towel", "Hotel pickup & drop-off", "Photos (available on request)"]
    detail_page(BY["beginner"],
        "Beginner surf lessons in <span class='hl'>Taghazout</span>",
        "Join the vibe, meet new people and enjoy a fun, relaxed introduction to surfing — in a small group with a local coach.",
        "images/open-group-session/7.webp", "Beginner surf group with soft-top boards on the beach in Taghazout",
        "Beginner Surf Lessons in Taghazout from €25 | Samba Surf",
        "Learn to surf in Taghazout in a small group (max 6). 2-hour beginner surf lessons with a local coach, soft-top board and wetsuit included. From €25. Book now.",
        "New to surfing? Even better.", "Our group lesson is made for beginners who want a fun, social and relaxed introduction to surfing. You'll learn the essential techniques, catch your first waves and share the ocean with people from all over the world.",
        [("No experience needed", "Most of our guests have never stood on a board before."), ("Small groups, max 6", "Enough people for good vibes, few enough for real attention."),
         ("Soft-top boards", "Extra stable and safe — the easiest way to stand up."), ("Social atmosphere", "Meet other travellers and cheer each other on.")],
        STD_ROADMAP, INC, NOT,
        [("images/open-group-session/26.webp", "Beginner surf group on the beach in Taghazout"), ("images/open-group-session/27.webp", "Surf instructor demonstrating the pop-up"),
         ("images/open-group-session/16.webp", "Beginner standing up on a soft-top board"), ("images/open-group-session/15.webp", "Student paddling into a wave with the coach"),
         ("images/open-group-session/28.webp", "Coach pushing a student into a wave")],
        [("Do I need to know how to swim?", "Basic comfort in the water is enough. Lessons are held in waist-deep water, so you can always stand."),
         ("Where do we meet?", "The meeting point is Samba Surf Shop in Taghazout. Hotel pickup isn't included in group lessons."),
         ("Can I keep surfing after the lesson?", "Yes — after the guided session you can keep the board and keep practising on your own until the end of the day."),
         ("How old do I need to be?", "Lessons are suitable for ages 6 and above. Children need to be accompanied by an adult.")],
        extra='<p class="note rv-up">First surf trip to Morocco? Read our <a class="link-arrow" href="../learn-to-surf-taghazout.html">beginner\'s guide to surfing in Taghazout</a> — best season, water temperature, getting here and where to stay.</p>',
        related=[BY["private"], BY["intermediate"], BY["sandboarding"]])

    detail_page(BY["private"],
        "Private surf lessons in <span class='hl'>Taghazout</span>",
        "One coach. One surfer. Maximum progress in minimum time — whether it's your first day or you want to sharpen your technique.",
        "images/private-surf-coaching/3.webp", "Private surf lesson in Taghazout with a Samba coach",
        "Private Surf Lessons in Taghazout from €35 | Samba Surf",
        "Private 1:1 surf lessons in Taghazout for beginners and improving surfers. 2 hours with your own local coach, board and wetsuit included. From €35. Book on WhatsApp.",
        "Personal, focused, fast progress.", "Private coaching is for anyone who wants an instructor's full attention. Complete beginner or looking to improve your technique — you learn at your own pace and progress faster.",
        [("Individual attention", "Your instructor focuses only on you."), ("Faster learning", "Get more waves and more feedback in every session."),
         ("Flexible pace", "Tailored to your goals and how comfortable you feel."), ("Photos on request", "Take home pictures of your surf.")],
        STD_ROADMAP, ["Surfboard matched to your level", "Wetsuit, leash and wax", "Your own local surf coach", "Ocean safety introduction", "Board until the end of the day"], NOT,
        [("images/private-surf-coaching/1.webp", "Surfer riding a wave during a private lesson"), ("images/private-surf-coaching/2.webp", "Private surf coaching in the whitewater"),
         ("images/open-group-session/18.webp", "Surfer standing up with coach watching"), ("images/open-group-session/12.webp", "Coach giving feedback in the water"),
         ("images/open-group-session/24.webp", "Surfer catching a wave in Taghazout")],
        [("Is a private lesson good for complete beginners?", "Yes. With a coach just for you, beginners often stand up faster and feel more confident in the water."),
         ("Do I need to know how to swim?", "Basic comfort in the water is enough. Beginner sessions happen in waist-deep water."),
         ("Where do we meet?", "At Samba Surf Shop in Taghazout, where you'll get your board and wetsuit."),
         ("Can I book several sessions?", "Of course — tell us how many days you're here and we'll plan your sessions on WhatsApp.")],
        related=[BY["private-group"], BY["intermediate"], BY["guiding"]])

    detail_page(BY["private-group"],
        "Private group surf lessons for <span class='hl'>friends &amp; family</span>",
        "Surf together, learn together. A session just for your group — perfect for couples, families and friends.",
        "images/private-group-surf/1.webp", "Couple taking a private surf lesson on the beach in Taghazout",
        "Private Group Surf Lessons in Taghazout | Samba Surf",
        "Private group surf lessons in Taghazout for couples, families and friends. Your own coach, your own group, all gear included. From €30 per person. Book on WhatsApp.",
        "Surf together, learn together.", "Ideal for couples, families or friends who want a fun, relaxed and fully personal surf experience. Enjoy the ocean at your own pace with your group, with coaching adapted to everyone's level.",
        [("Only your group", "No strangers — just the people you came with."), ("Coaching for every level", "The instructor adapts to each person in your group."),
         ("Safe & supportive", "Friendly instructors for kids and grown-ups alike."), ("Photos on request", "Remember the day you all stood up.")],
        STD_ROADMAP, ["Surfboards for everyone", "Wetsuits, leashes and wax", "Your private local coach", "Ocean safety introduction", "Boards until the end of the day"], NOT,
        [("images/private-group-surf/2.webp", "Private group surf lesson on the sand"), ("images/private-group-surf/3.webp", "Surfer standing up during a private group lesson"),
         ("images/private-group-surf/4.webp", "Friends learning to surf together"), ("images/open-group-session/14.webp", "Surf coach with students in the water"),
         ("images/open-group-session/21.webp", "Two surfers paddling together")],
        [("Can children join?", "Yes, from age 6, accompanied by an adult. The coach adapts the session for kids."),
         ("We have different levels — is that OK?", "Yes. The instructor adapts the coaching to each person in your group."),
         ("Where do we meet?", "At Samba Surf Shop in Taghazout."),
         ("How do we book?", "Message us on WhatsApp with your date and number of people and we'll confirm your session.")],
        related=[BY["beginner"], BY["private"], BY["paradise"]])

    detail_page(BY["intermediate"],
        "Intermediate surf lessons in <span class='hl'>Taghazout</span>",
        "You can already stand up. Now it's time to catch unbroken waves, ride along the face and surf with more confidence.",
        "images/open-group-session/17.webp", "Intermediate surfer riding along the face of a wave in Taghazout",
        "Intermediate Surf Lessons in Taghazout | Samba Surf",
        "Intermediate surf lessons in Taghazout for surfers who can already stand up. Learn to catch green waves, angle, turn and read the lineup with a local coach.",
        "From whitewater to green waves.", "The intermediate lesson is for surfers who are comfortable standing up in the whitewater and want to take the next step. Your coach helps you choose the right waves and gives you feedback on what to work on.",
        [("Catch unbroken waves", "Paddle into green waves instead of the whitewater."), ("Angle and turn", "Learn to ride along the wave instead of straight to the beach."),
         ("Read the ocean", "Understand sets, currents and where to sit in the lineup."), ("Surf etiquette", "Share the waves safely and confidently with other surfers.")],
        [("Meet at Samba Surf Shop", "", "Talk about your level and goals with your coach and pick a board that suits you."),
         ("Check the conditions", "", "Look at the waves together and plan the session for the day's conditions."),
         ("Coached surf session", "", "Surf with your coach close by, getting feedback between waves."),
         ("Feedback", "", "Finish with clear tips on what to practise next.")],
        ["Surfboard and wetsuit", "Leash and wax", "Local surf coach"], ["Lunch", "Beach towel", "Photos (available on request)"],
        [("images/open-group-session/5.webp", "Surfer carving on a wave in Taghazout"), ("images/open-group-session/3.webp", "Surfer riding a long right-hand wave"),
         ("images/open-group-session/6.webp", "Intermediate surfer on a clean wave"), ("images/open-group-session/25.webp", "Surfer turning on a wave"),
         ("images/open-group-session/4.webp", "Surfer riding white water in Taghazout")],
        [("Am I intermediate?", "If you can paddle out on your own and stand up consistently in the whitewater, this lesson is for you. Not sure? Send us a message and tell us about your surfing."),
         ("How long is the lesson and what does it cost?", "Message us on WhatsApp — we'll confirm the duration and price for the day you want."),
         ("Can I rent a better board afterwards?", "Yes, we rent boards for all levels at the shop.")],
        roadmap_title="How the session works",
        related=[BY["private"], BY["guiding"], BY["surfskate"]])

    detail_page(BY["guiding"],
        "Surf guiding in <span class='hl'>Taghazout</span>",
        "You already surf — we know where it's breaking. Get the most out of your trip with a local who knows the spots around Taghazout.",
        "images/open-group-session/8.webp", "Surfer riding a clean wave near Taghazout",
        "Surf Guiding in Taghazout | Samba Surf",
        "Surf guiding in Taghazout for independent surfers. A local guide who knows the spots, tides and conditions around Taghazout. Message Samba Surf on WhatsApp.",
        "Local knowledge, more waves.", "The coastline around Taghazout has many surf spots, and the best one changes with the swell, wind and tide. With a local guide you spend less time searching and more time surfing.",
        [("The right spot for the day", "Matched to the conditions and your level."), ("Local tips", "Where to paddle out, where to sit, what to watch out for."),
         ("Surf with a local", "Share the session with someone who surfs here."), ("Board rental available", "Rent a board at the shop if you travel light.")],
        [("Meet at Samba Surf Shop", "", "Tell us about your level and the waves you like."),
         ("Check the conditions", "", "We look at swell, wind and tide and choose where to go."),
         ("Surf session", "", "Surf the spot with your guide."),
         ("Back to Taghazout", "", "Share stories and plan the next session.")],
        ["Local surf guide"], ["Board and wetsuit rental (available at the shop)", "Lunch"],
        [("images/open-group-session/8.webp", "Surfer on a clean wave near Taghazout"), ("images/open-group-session/3.webp", "Long right-hand wave near Taghazout"),
         ("images/open-group-session/25.webp", "Surfer carving a turn on a wave near Taghazout"), ("images/open-group-session/1.webp", "Surfer turning on a wave"),
         ("assets/why-taghazout-samba.webp", "Taghazout bay at sunset")],
        [("Who is surf guiding for?", "Independent surfers who can paddle out, catch and ride unbroken waves on their own."),
         ("How much does it cost and what's included?", "Message us on WhatsApp — we'll confirm the price, duration and details for your dates."),
         ("Can I rent a board?", "Yes, we rent boards and wetsuits for experienced surfers at the shop.")],
        bring=["Your board (or rent one from us)", "Wetsuit", "Sunscreen", "Water"],
        related=[BY["intermediate"], BY["private"], BY["surfskate"]])

def activity_pages():
    detail_page(BY["sandboarding"],
        "Sandboarding &amp; <span class='hl'>sunset</span> at the dunes",
        "Adrenaline, culture and sunset vibes — the perfect mix of thrill and chill, just outside Taghazout.",
        "images/sand-dunes/9.webp", "Group of friends sandboarding down a dune near Taghazout",
        "Sandboarding near Taghazout – Sunset Dunes Tour from €25 | Samba Surf",
        "Sandboarding tour from Taghazout: the coloured village of Aghroud, golden dunes and Moroccan tea by the fire at sunset. 4 hours, from €25. Book on WhatsApp.",
        "Adrenaline, culture &amp; sunset vibes.", "Visit the colourful village of Aghroud, slide down big dunes on a sandboard, and end the day with traditional Moroccan tea by a cosy fire while the sun sets.",
        [("Huge dunes", "Surf the sand — beginners get a quick orientation first."), ("Aghroud village", "The famous coloured village, great for photos."),
         ("Tea &amp; fire", "Traditional Moroccan tea, music and a fire at sunset."), ("Easy for everyone", "No experience needed.")],
        [("Pickup from Samba Surf Shop", "", "Meet at the shop and hop into our air-conditioned transport."),
         ("Visit Aghroud village", "", "A short stop at the colourful village — perfect for photos."),
         ("Sandboarding", "", "Arrive at the dunes, grab a board and enjoy sliding down the sand."),
         ("Sunset, tea &amp; fire", "", "Relax with Moroccan tea, music and a fire as the sun sets.")],
        ["Pickup from Samba Surf Shop", "Air-conditioned transport", "Sandboard", "Guide (English / French)", "Tea, fire &amp; music"], ["Lunch"],
        [("images/sand-dunes/11.webp", "Golden sand dunes by the ocean near Taghazout"), ("images/sand-dunes/2.webp", "Friends walking over the dunes at sunset"),
         ("images/sand-dunes/14.webp", "Moroccan tea and music by the fire"), ("images/sand-dunes/16.webp", "Campfire at the dunes after sunset"),
         ("images/sand-dunes/8.webp", "Sunset over the dunes")],
        [("Do I need experience?", "Not at all. Sandboarding is easy to learn and beginners get a quick orientation before starting."),
         ("Is sandboarding safe?", "It's low risk and done on soft sand. Your guide is with you throughout."),
         ("What should I bring?", "Comfortable clothes you can move in and a bottle of water.")],
        crumbs_parent=("Activities", "activities.html"), bring=["Comfortable clothes", "Water bottle"],
        facts=[("Duration", "4 hours"), ("When", "Sunset"), ("Guide", "English / French"), ("Price", "€25 pp")],
        roadmap_title="How the trip works",
        related=[BY["paradise"], BY["surfskate"], BY["beginner"]])

    detail_page(BY["paradise"],
        "Paradise Valley <span class='hl'>adventure</span>",
        "Escape to nature: palm-filled canyons, natural pools, cliff jumps and the story of Moroccan argan oil.",
        "images/paradise-valley/1.webp", "Turquoise natural pools in Paradise Valley near Taghazout",
        "Paradise Valley Trip from Taghazout – Pools & Cliff Jumps | Samba Surf",
        "Half-day Paradise Valley trip from Taghazout: argan oil cooperative, guided hike, natural pools and cliff jumping. English/French guide, from €30. Book on WhatsApp.",
        "Escape to nature, adventure and calm.", "A scenic drive into the Atlas foothills, a visit to an argan oil cooperative, a short hike through the valley and time to swim, relax or jump into the natural pools.",
        [("Argan oil experience", "See how the famous oil is made at a local cooperative."), ("Swim &amp; cliff jump", "Natural pools for swimming — and jumping, if you dare."),
         ("Guided hike", "Short and easy — about 15 minutes."), ("Book now, pay later", "Reserve on WhatsApp, pay on the day.")],
        [("Pickup", "", "Comfortable air-conditioned transport with your guide."),
         ("Argan oil cooperative", "", "See first-hand how argan oil is made and what it's used for."),
         ("Guided valley hike", "", "A short walk into the heart of the oasis."),
         ("Swimming &amp; cliff jumping", "", "Time to swim, relax or try the cliff jumps."),
         ("Relax &amp; return", "", "Free time for a drink by the pools, then back to Taghazout.")],
        ["Air-conditioned transport", "Live tour guide (English / French)", "Swimming and cliff jumps"], ["Lunch and drinks", "Personal expenses"],
        [("images/paradise-valley/11.webp", "Clear water in the Paradise Valley canyon"), ("images/paradise-valley/10.webp", "Swimmers in the natural pools of Paradise Valley"),
         ("images/paradise-valley/3.webp", "Rock pools in Paradise Valley"), ("images/paradise-valley/6.webp", "Path along the river in Paradise Valley"),
         ("images/paradise-valley/9.webp", "View over the Atlas foothills")],
        [("Is the hike difficult?", "No — it's short and suitable for most fitness levels, about 15 minutes."),
         ("What should I bring?", "Swimwear and a towel, sunscreen, water and snacks, and comfortable shoes for the hike."),
         ("Can I take photos?", "Absolutely. Paradise Valley is a photographer's dream.")],
        crumbs_parent=("Activities", "activities.html"), bring=["Swimwear &amp; towel", "Sunscreen", "Water and snacks", "Comfortable shoes"],
        facts=[("Duration", "Half day"), ("Guide", "English / French"), ("Hike", "About 15 min"), ("Price", "€30 pp")],
        roadmap_title="How the trip works",
        related=[BY["sandboarding"], BY["surfskate"], BY["beginner"]])

    detail_page(BY["surfskate"],
        "Surf skate lessons in <span class='hl'>Taghazout</span>",
        "Learn, improve and have fun on wheels at the Taghazout skatepark — the best way to train your surf moves on flat days.",
        "images/surf-skate/4.webp", "Taghazout skatepark with ocean view",
        "Surf Skate Lessons in Taghazout Skatepark from €20 | Samba Surf",
        "Surf skate and skateboard lessons at Taghazout skatepark for all levels. 2 hours with an instructor, max 6 people, from €20. Train your surf moves on land.",
        "Learn, improve and have fun on wheels.", "Whether you're stepping on a board for the first time or want to level up, our instructors guide you in a safe, relaxed setting with a view of Taghazout's coastline.",
        [("Coaching for all levels", "From first push to flowing lines."), ("Skate or surf skate", "Try both styles."),
         ("Safe &amp; relaxed", "Learn comfortably and confidently."), ("Ocean views", "The skatepark overlooks the coast.")],
        [("Meet &amp; gear up", "", "Meet your instructor and get your skate or surf skate ready. Helmets and pads are recommended."),
         ("Warm-up &amp; basics", "", "Balance and stance, pushing and turning, safety and park etiquette."),
         ("Guided practice", "", "Beginners learn the foundations while experienced riders work on flow and tricks."),
         ("Free skate", "", "Time to practise on your own and have fun."),
         ("Wrap-up", "", "Tips for next time, and photos if you like.")],
        ["Instructor", "Skate or surf skate", "Access to the skatepark"], ["Food and drinks", "Protective gear", "Insurance"],
        [("images/surf-skate/1.webp", "Surf skater at sunset in Taghazout"), ("images/surf-skate/3.webp", "Skater on a ledge at Taghazout skatepark"),
         ("images/surf-skate/2.webp", "Surf skating at golden hour"), ("images/surf-skate/4.webp", "Taghazout skatepark by the ocean"),
         ("images/shop/5.webp", "Inside Samba Surf Shop")],
        [("Do I need experience?", "No — lessons are for all levels, from first-timers to advanced riders."),
         ("What should I bring?", "Comfortable clothes and a bottle of water. Your own helmet and pads if you have them."),
         ("Is it safe?", "Our instructors focus on safety and progress, and guide you throughout the session.")],
        crumbs_parent=("Activities", "activities.html"), bring=["Comfortable clothes", "Water bottle", "Helmet &amp; pads (if you have them)"],
        related=[BY["intermediate"], BY["sandboarding"], BY["paradise"]])

# ================================================================ HUBS
def lessons_hub():
    p, R = "surf-packages.html", ""
    h = head(R, p, "Surf Lessons in Taghazout – Group, Private & Surf Guiding | Samba Surf",
             "Compare surf lessons in Taghazout: beginner group lessons from €25, private 1:1 coaching, private group lessons, intermediate lessons and surf guiding.",
             schema=[crumbs_schema([("Home", ""), ("Surf lessons", p)]), faq_schema(FAQ)])
    h += header(R, p)
    h += phero(R, [("Surf lessons", None)], "Surf lessons", "Surf lessons in <span class='hl'>Taghazout</span> for every level",
               "Small groups, patient local coaches and all the gear you need. Choose your lesson — or message us and we'll help you pick.",
               "images/open-group-session/16.webp", "Surf student standing up on a wave in Taghazout",
               actions=f'<a class="btn btn--primary" href="{wa("Hi Samba! Which surf lesson is right for me?")}" target="_blank" rel="noopener">{I["wa"]} Help me choose</a>')
    h += trust()
    h += f'<section class="sec"><div class="wrap"><div class="lessons-grid">{"".join(card(R, s, i%3+1) for i, s in enumerate(SV))}</div></div></section>\n'
    # comparison table
    rows = [("Best for", [s["level"] for s in SV]), ("Duration", [s["dur"] for s in SV]), ("Group", [s["group"] for s in SV]),
            ("Price", [f"€{s['price']} pp" if s["price"] else "On request" for s in SV])]
    th = "".join(f'<th scope="col"><a href="{s["url"]}">{s["short"]}</a></th>' for s in SV)
    tb = "".join(f'<tr><th scope="row">{n}</th>' + "".join(f"<td>{v}</td>" for v in vals) + "</tr>" for n, vals in rows)
    h += f'''<section class="sec sec--white"><div class="wrap">
 <div class="sec-head"><div class="rv-up"><p class="eyebrow">Compare</p><h2>Which lesson is right for me?</h2><p class="lede">New to Taghazout? Read our <a class="link-arrow" href="learn-to-surf-taghazout.html">beginner's guide to learning to surf in Morocco</a>. Never surfed? Start with a beginner group or private lesson. Already standing up? Try an intermediate lesson. Surfing on your own? Go surf guiding.</p></div></div>
 <div class="rv-up cmp-wrap" role="region" aria-label="Lesson comparison table" tabindex="0">
  <table class="cmp cmp--price"><thead><tr><td></td>{th}</tr></thead><tbody>{tb}</tbody></table>
 </div>
 <p class="muted" style="font-size:.85rem;margin-top:12px">Swipe sideways to see all lessons on mobile.</p>
</div></section>
'''
    h += f'''<section class="sec"><div class="wrap split">
 <div class="rv-up"><p class="eyebrow">Why surf with Samba</p><h2>More than just a surf lesson</h2>
  <ul class="ticks">
   <li>{I['shield']}<span><b>Safety first</b><span>Our instructors focus on safety, progress and fun — at every level.</span></span></li>
   <li>{I['users']}<span><b>Small groups</b><span>Group lessons have a maximum of 6 people, so everyone gets attention.</span></span></li>
   <li>{I['cal']}<span><b>Flexible scheduling</b><span>Book the day and time that fits your trip — just message us.</span></span></li>
   <li>{I['heart']}<span><b>Patient local coaches</b><span>The thing our guests mention most in their reviews.</span></span></li>
  </ul></div>
 <div class="stack rv-up"><div class="stack__main">{img(R, "images/open-group-session/20.webp", "Samba Surf coach in a wetsuit on Taghazout beach")}</div><div class="stack__mini">{img(R, "images/open-group-session/2.webp", "Surf students on the sand before the lesson")}</div></div>
</div></section>
'''
    h += f'<section class="sec sec--white"><div class="wrap"><div class="sec-head center" style="justify-content:center"><div class="rv-up"><p class="eyebrow">FAQ</p><h2>Frequently asked questions</h2></div></div>{faq_html(FAQ, center=True)}</div></section>\n'
    h += book_section(R)
    h += footer(R)
    write(p, h)

def activities_hub():
    p, R = "activities.html", ""
    h = head(R, p, "Activities in Taghazout – Sandboarding & More | Samba Surf",
             "Activities around Taghazout with Samba Surf: sandboarding and sunset at the dunes, Paradise Valley trips and surf skate lessons. Book on WhatsApp.",
             schema=[crumbs_schema([("Home", ""), ("Activities", p)])])
    h += header(R, p)
    h += phero(R, [("Activities", None)], "Beyond the waves", "Activities around <span class='hl'>Taghazout</span>",
               "Sandboarding in the dunes, Paradise Valley's natural pools and surf skate at the skatepark — the best of the area, with a local team.",
               "images/sand-dunes/2.webp", "Friends walking across the dunes at sunset near Taghazout")
    h += f'<section class="sec"><div class="wrap"><div class="grid grid--3">{"".join(card(R, s, i+1) for i, s in enumerate(AC))}</div></div></section>\n'
    h += f'''<section class="sec sec--sand"><div class="wrap split">
 <div class="stack rv-up"><div class="stack__main">{img(R, "images/sand-dunes/14.webp", "Moroccan tea and music by the fire at the dunes")}</div><div class="stack__mini">{img(R, "images/paradise-valley/10.webp", "Swimming in the natural pools of Paradise Valley")}</div></div>
 <div class="rv-up"><p class="eyebrow">Why choose us</p><h2>More than just a surf trip</h2><p class="lede">Adventure is in the details. From the hidden pools of Paradise Valley to the golden slopes of the dunes, our trips show you the real side of Morocco.</p>
  <ul class="ticks">
   <li>{I['pin']}<span><b>Local expertise</b><span>Our guides grew up here. They know the tides, the trails and the best sunset spots.</span></span></li>
   <li>{I['sun']}<span><b>Hassle-free</b><span>We handle transport, gear and logistics. You just bring the energy.</span></span></li>
  </ul>
  <a class="btn btn--wa" href="{wa("Hi Samba! I'd like to book an activity.")}" target="_blank" rel="noopener">{I['wa']} Ask about activities</a></div>
</div></section>
'''
    h += reviews_section(R, n=2, start=0)
    h += book_section(R, selected="sandboarding", sand=False)
    h += footer(R)
    write(p, h)

def about():
    p, R = "about.html", ""
    h = head(R, p, "About Samba Surf Shop & School – Local Surf Crew in Taghazout",
             "Meet Samba Surf Shop & School: a local surf school and shop in Taghazout, Morocco, founded by surf coach Youness Wakrim. Fun, safety and good vibes since day one.",
             schema=[crumbs_schema([("Home", ""), ("About", p)]), BUSINESS])
    h += header(R, p)
    h += phero(R, [("About us", None)], "Our story", "Where passion meets the <span class='hl'>ocean</span>",
               "A local surf shop and school in Taghazout, built on a love for the sea and for sharing it.",
               "assets/here-surfers-samba-3.webp", "Samba Surf crew and guests together in Taghazout")
    h += f'''<section class="sec"><div class="wrap split">
 <div class="rv-up"><p class="eyebrow">The Samba story</p><h2>Surfing is more than a sport</h2>
  <p class="lede">Samba Surf Shop was created from a love for the ocean and the joy of sharing unforgettable surf moments. For us, surfing is a feeling, a lifestyle and a way to connect with people from all around the world.</p>
  <p>Our team of passionate surfers and instructors is here to help everyone catch their first wave, improve their skills and enjoy the beauty of the beach. We welcome beginners, travellers and experienced surfers with the same warm Samba energy.</p>
  <p>Every lesson we give, every board we rent and every trip we run is guided by the same things: fun, safety and good vibes. Join the Samba family and discover what surfing really means.</p>
  <div class="actions" style="margin-top:24px"><a class="btn btn--primary" href="surf-packages.html">Our surf lessons {I['arrow']}</a></div></div>
 <div class="stack rv-up"><div class="stack__main">{img(R, "assets/about-samba-surf.webp", "The Samba Surf team in front of the shop")}</div><div class="stack__mini">{img(R, "images/shop/2.webp", "Inside Samba Surf Shop in Taghazout")}</div><div class="stack__badge"><b>Samba</b>family</div></div>
</div></section>
'''
    vals = [("wave", "Love for the ocean", "The sea is our home. Every lesson is driven by deep respect for the ocean and its energy."),
            ("users", "Samba community", "Everyone is welcome. Surfers from all over the world feel connected and supported here."),
            ("shield", "Safety first", "Our instructors focus on safety, progress and fun — at every level."),
            ("leaf", "Respect for nature", "We protect the beaches we love and encourage mindful ocean habits.")]
    h += '<section class="sec sec--sand"><div class="wrap"><div class="sec-head"><div class="rv-up"><p class="eyebrow">Our values</p><h2>What we care about</h2></div></div><div class="values">' + "".join(
        f'<div class="value rv-up" data-d="{i+1}">{I[ic]}<h3>{t}</h3><p>{d}</p></div>' for i, (ic, t, d) in enumerate(vals)) + "</div></div></section>\n"
    h += f'''<section class="sec"><div class="wrap team">
 <div class="team__photo rv-up">{img(R, "images/open-group-session/20.webp", "Youness Wakrim, founder and surf coach at Samba Surf")}</div>
 <div class="rv-up"><p class="eyebrow">Meet the founder</p><h2>Youness Wakrim</h2><p class="muted" style="font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:.85rem">Founder &amp; surf coach</p>
  <p class="lede">The passionate surfer behind the Samba experience — and one of the coaches you'll meet on the beach.</p>
  <div class="actions"><a class="btn btn--wa" href="{wa("Hi Youness! I'd like to book a surf lesson.")}" target="_blank" rel="noopener">{I['wa']} Message the team</a><a class="btn btn--line" href="{INSTA}" target="_blank" rel="noopener">{I['insta']} Instagram</a></div></div>
</div></section>
'''
    h += reviews_section(R, n=4, start=3)
    h += cta_band(R, "Come surf with the Samba family", "Beginner, improving or experienced — there's a lesson for you. Message us and we'll find the right one.")
    h += footer(R)
    write(p, h)

def faq_page():
    p, R = "faq.html", ""
    extra = [("Do you offer surf lessons for kids?", "Yes, from age 6. Children need to be accompanied by an adult, and private group lessons are a great option for families."),
]
    items = FAQ + extra
    h = head(R, p, "Surf Lessons in Taghazout – FAQ | Samba Surf Shop & School",
             "Answers to common questions about surf lessons in Taghazout: experience, swimming, what's included, what to bring, meeting point, age limits and booking.",
             schema=[crumbs_schema([("Home", ""), ("FAQ", p)]), faq_schema(items)])
    h += header(R, p)
    h += phero(R, [("FAQ", None)], "Good to know", "Surf lessons in <span class='hl'>Taghazout</span>: questions &amp; answers", "Everything you need to know before your surf lesson in Taghazout. Planning your trip? See our <a href='learn-to-surf-taghazout.html' style='text-decoration:underline'>guide to learning to surf in Taghazout</a>. Can't find your answer? Message us.",
               "images/open-group-session/2.webp", "Surf students getting ready on the beach in Taghazout")
    h += f'<section class="sec"><div class="wrap">{faq_html(items, center=True)}<div class="center" style="margin-top:36px"><a class="btn btn--wa" href="{wa("Hi Samba! I have a question.")}" target="_blank" rel="noopener">{I["wa"]} Ask us on WhatsApp</a></div></div></section>\n'
    h += book_section(R)
    h += footer(R)
    write(p, h)

def gallery():
    p, R = "gallery.html", ""
    cats = [("open-group-session", "surf", "Surf lesson in Taghazout"), ("private-surf-coaching", "surf", "Private surf lesson in Taghazout"),
            ("private-group-surf", "surf", "Private group surf lesson in Taghazout"), ("sand-dunes", "dunes", "Sandboarding and sunset at the dunes near Taghazout"),
            ("paradise-valley", "valley", "Paradise Valley near Taghazout"), ("surf-skate", "skate", "Surf skate in Taghazout"), ("shop", "shop", "Samba Surf Shop in Taghazout")]
    data = []
    for folder, c, alt in cats:
        files = sorted(glob.glob(f"{ROOT}/images/{folder}/*.webp"), key=lambda f: int(os.path.basename(f).split(".")[0]))
        for f in files:
            rel = os.path.relpath(f, ROOT); w, hh = dims(rel)
            data.append({"s": rel, "t": rel.replace("images/", "images/thumbs/", 1), "c": c, "a": alt, "w": w, "h": hh})
    # interleave a bit so "All" starts varied
    import itertools
    groups = [list(g) for _, g in itertools.groupby(data, key=lambda x: x["c"])]
    mixed = [x for tpl in itertools.zip_longest(*groups) for x in tpl if x]
    h = head(R, p, "Photo Gallery – Surf Lessons & Adventures in Taghazout | Samba Surf",
             "Photos from Samba Surf lessons, sandboarding at the dunes, Paradise Valley trips, surf skate and our surf shop in Taghazout, Morocco.",
             schema=[crumbs_schema([("Home", ""), ("Gallery", p)])])
    h += header(R, p)
    h += phero(R, [("Gallery", None)], "Gallery", "Moments from the <span class='hl'>water</span> &amp; beyond",
               "Real photos of our guests, our crew and the places we go. Tap any photo to see it bigger.",
               "images/galery-hero.webp", "Two surfers walking along Taghazout beach with their boards")
    btns = [("all", "All"), ("surf", "Surf lessons"), ("dunes", "Sandboarding"), ("valley", "Paradise Valley"), ("skate", "Surf skate"), ("shop", "The shop")]
    h += '<section class="sec" style="padding-top:48px"><div class="wrap"><div class="filters" role="group" aria-label="Filter photos">' + "".join(
        f'<button type="button" data-cat="{c}" aria-pressed="{"true" if c=="all" else "false"}">{n}</button>' for c, n in btns) + '</div><div class="masonry" id="gallery"></div><div class="center" style="margin-top:28px"><button class="btn btn--line" id="galMore" type="button">Load more photos</button></div></div></section>\n'
    h += '<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><img alt=""><button class="lb__x" type="button" aria-label="Close">×</button><button class="lb__p" type="button" aria-label="Previous photo">‹</button><button class="lb__n" type="button" aria-label="Next photo">›</button><div class="lb__c"></div></div>\n'
    h += "<script>window.SAMBA_GALLERY=" + json.dumps(mixed, separators=(",", ":")) + ";</script>\n"
    h += cta_band(R, "Want photos like these of you?", "Photos are available on request with any surf lesson. Just ask when you book.", image="images/open-group-session/25.webp", alt="Surfer riding a wave in Taghazout")
    h += footer(R)
    write(p, h)

def contact():
    p, R = "contact.html", ""
    h = head(R, p, "Contact & Book Surf Lessons in Taghazout | Samba Surf Shop & School",
             "Book surf lessons in Taghazout on WhatsApp in under a minute. Samba Surf Shop & School: +212 689 885 266, open daily 9:00–22:00 in the centre of Taghazout.",
             schema=[crumbs_schema([("Home", ""), ("Contact", p)]), BUSINESS])
    h += header(R, p)
    h += phero(R, [("Contact &amp; booking", None)], "Contact &amp; booking", "Book your surf lesson in <span class='hl'>Taghazout</span>",
               "The fastest way to book is WhatsApp — we usually reply within a few minutes.",
               "images/contact-hero.jpg", "Surfers walking along Taghazout beach at sunset",
               actions=f'<a class="btn btn--wa" href="{wa("Hi Samba! I would like to book a surf lesson.")}" target="_blank" rel="noopener">{I["wa"]} Chat on WhatsApp</a><a class="btn btn--ghost" href="#book">Booking form</a>')
    cc = [("wa", "WhatsApp", PHONE, wa("Hi Samba!")), ("phone", "Call us", PHONE, "tel:+212689885266"), ("mail", "Email", EMAIL, f"mailto:{EMAIL}"), ("pin", "Visit the shop", "Taghazout, Agadir", MAPS)]
    h += '<section class="sec" style="padding-bottom:0"><div class="wrap ccards">' + "".join(
        f'<a class="ccard rv-up" data-d="{i+1}" href="{u}"{" target=_blank rel=noopener" if u.startswith("http") else ""}>{I[ic]}<small>{t}</small><b>{v}</b></a>' for i, (ic, t, v, u) in enumerate(cc)) + "</div></section>\n"
    h += book_section(R, sand=False)
    h += f'''<section class="sec sec--sand"><div class="wrap split">
 <div class="rv-up"><p class="eyebrow">Find us</p><h2>Samba Surf Shop, Taghazout</h2>
  <ul class="ticks">
   <li>{I['pin']}<span><b>Address</b><span>{ADDRESS}</span></span></li>
   <li>{I['clock']}<span><b>Opening hours</b><span>Every day, 9:00 – 22:00</span></span></li>
   <li>{I['users']}<span><b>Languages</b><span>English, French, Arabic</span></span></li>
  </ul>
  <a class="btn btn--dark" href="{MAPS}" target="_blank" rel="noopener">{I['pin']} Open in Google Maps</a></div>
 <a class="mapcard rv-up" href="{MAPS}" target="_blank" rel="noopener" aria-label="Open Samba Surf Shop in Google Maps">{img(R, "images/shop/1.webp", "Samba Surf Shop storefront in Taghazout")}<div><p class="eyebrow">Directions</p><h3>Lessons start at the shop</h3><span class="link-arrow" style="color:#fff">Get directions {I['arrow']}</span></div></a>
</div></section>
'''
    h += footer(R)
    write(p, h)

def guide():
    p, R = "learn-to-surf-taghazout.html", ""
    title = "Learn to Surf in Taghazout, Morocco: Beginner's Guide | Samba Surf"
    desc = "Planning to learn to surf in Morocco? Best time to surf in Taghazout, water temperature, getting here from Agadir, where to stay and what your first lesson is like."
    article = {"@context": "https://schema.org", "@type": "Article", "headline": "Learn to surf in Taghazout, Morocco: a beginner's guide",
               "description": desc, "image": SITE + "/" + og_jpg("images/open-group-session/16.webp"), "datePublished": TODAY, "dateModified": TODAY,
               "author": {"@id": SITE + "/#business"}, "publisher": {"@id": SITE + "/#business"}, "mainEntityOfPage": SITE + "/" + p, "inLanguage": "en"}
    gfaq = [("Is Taghazout good for beginners?", "Yes. The famous point breaks around Taghazout are for experienced surfers, but the bay also has sandy beach breaks with gentle whitewater where beginners learn safely."),
            ("When is the best time to learn to surf in Taghazout?", "Any time of year. Summer (June to August) usually has smaller waves and the warmest water — great for first-timers. October to April brings bigger, more consistent swell."),
            ("Do I need a wetsuit in Morocco?", "Yes. The Atlantic stays cool all year — roughly 17°C in winter and around 21–22°C in summer. A wetsuit is included in all our surf lessons."),
            ("How far is Taghazout from Agadir airport?", "About 45–60 minutes by taxi or transfer. Taghazout is roughly 20 km north of Agadir on the coastal road.")]
    h = head(R, p, title, desc, og_img="images/open-group-session/16.webp", schema=[article, crumbs_schema([("Home", ""), ("Learn to surf in Taghazout", p)]), faq_schema(gfaq)])
    h += header(R, p)
    h += phero(R, [("Learn to surf in Taghazout", None)], "Beginner's guide", "Learn to surf in <span class='hl'>Taghazout</span>, Morocco",
               "Everything first-time surfers ask before a trip to Taghazout: when to come, how to get here, where to stay and what your first lesson looks like.",
               "images/open-group-session/16.webp", "Beginner standing up on a soft-top surfboard in Taghazout",
               actions=f'<a class="btn btn--primary" href="courses/open-group-session.html">Beginner surf lessons {I["arrow"]}</a>')
    seasons = [("June – August", "Small to medium, often clean", "≈ 20–22°C", "First-timers and relaxed sessions"),
               ("September – November", "Swell starts to build", "≈ 19–21°C", "Beginners and improvers"),
               ("December – March", "Biggest, most consistent swell", "≈ 17–18°C", "Improvers and experienced surfers; beginners on sheltered beaches"),
               ("April – May", "Medium, mixed", "≈ 18–19°C", "All levels")]
    rows = "".join(f"<tr><th scope='row'>{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in seasons)
    h += f'''<section class="sec"><div class="wrap" style="max-width:860px">
 <div class="prose">
  <div class="rv-up"><p class="eyebrow">Why Taghazout</p><h2>Why learn to surf in Taghazout?</h2>
   <p class="lede">Taghazout is a small fishing village on Morocco's Atlantic coast, about 20 km north of Agadir, and one of the best-known surf destinations in Africa. Waves arrive all year, the sun shines most days, and the coastline mixes world-class point breaks with friendly beach breaks for beginners.</p>
   <p>The famous points — Anchor Point, Hash Point and their neighbours — are for experienced surfers. Beginners learn on sandy beaches with gentle whitewater, where you can stand in waist-deep water. That mix makes Taghazout a great place to start: you learn the basics safely while watching some of Morocco's best surfers nearby.</p>
  </div>

  <h2 class="rv-up">When is the best time to surf in Taghazout?</h2>
  <p class="rv-up">You can learn to surf in Taghazout in any month. The main difference between seasons is wave size and water temperature:</p>
  <div class="rv-up cmp-wrap" role="region" aria-label="Surf seasons in Taghazout" tabindex="0"><table class="cmp"><thead><tr><th scope="col">Season</th><th scope="col">Waves</th><th scope="col">Water</th><th scope="col">Best for</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="muted rv-up" style="font-size:.88rem;margin-top:10px">Typical conditions — every week is different. Swipe sideways on mobile.</p>

  <h2 class="rv-up">Do I need a wetsuit?</h2>
  <p class="rv-up">Yes, all year. The Atlantic here stays cool — around 17°C in winter and 21–22°C in summer. Every Samba surf lesson includes a wetsuit, surfboard, leash and wax, so you only need swimwear, a towel and sunscreen.</p>

  <h2 class="rv-up">How to get to Taghazout</h2>
  <ul class="ticks rv-up">
   <li>{I['pin']}<span><b>Fly into Agadir Al Massira (AGA)</b><span>The nearest airport. The drive to Taghazout takes about 45–60 minutes by taxi or transfer.</span></span></li>
   <li>{I['wave']}<span><b>From Agadir city</b><span>About 20 km north along the coastal road — by taxi, or local buses that run along the coast.</span></span></li>
   <li>{I['users']}<span><b>Coming from Marrakech?</b><span>Most travellers take a bus or car to Agadir, then continue north to Taghazout.</span></span></li>
  </ul>

  <h2 class="rv-up">Where to stay</h2>
  <p class="rv-up"><b>Taghazout village</b> is the most convenient: you can walk to our surf shop, where every lesson starts. <b>Tamraght</b> and <b>Aourir</b> are quieter villages a short drive south, and <b>Agadir</b> has big hotels and the beach promenade. Wherever you stay in the area, you can meet us at the shop in Taghazout.</p>

  <h2 class="rv-up">What happens in your first surf lesson?</h2>
  <ol class="roadmap rv-up">
   <li><h3>Meet &amp; gear up at Samba Surf Shop</h3><p>Get your wetsuit and a soft-top board matched to your size and level.</p></li>
   <li><h3>Beach theory</h3><p>Paddling, the pop-up, balance and ocean safety on the sand.</p></li>
   <li><h3>Into the water</h3><p>About 1.5 hours in waist-deep water with your coach, catching whitewater waves.</p></li>
   <li><h3>Feedback &amp; free surf</h3><p>Tips for next time — then keep the board and practise until the end of the day.</p></li>
  </ol>
  <p class="rv-up"><a class="link-arrow" href="courses/open-group-session.html">Beginner group surf lessons from €25 {I['arrow']}</a> &nbsp; <a class="link-arrow" href="courses/private-surf-coaching.html">Private surf lessons {I['arrow']}</a></p>

  <h2 class="rv-up">Surf safety and etiquette for beginners</h2>
  <ul class="list rv-up">
   <li>Stay in the area your instructor shows you, away from the point breaks.</li>
   <li>Keep hold of your board and never throw it — the leash is not a brake.</li>
   <li>Don't paddle into a wave someone else is already riding.</li>
   <li>Drink water, use sunscreen and take breaks — the Moroccan sun is strong.</li>
  </ul>

  <h2 class="rv-up">More to do around Taghazout</h2>
  <p class="rv-up">On rest days or flat days, try <a class="link-arrow" href="activities/sand-dunes.html">sandboarding at sunset</a>, swim in the natural pools of <a class="link-arrow" href="activities/paradise-valley.html">Paradise Valley</a>, or train your surf moves with a <a class="link-arrow" href="activities/surf-skate.html">surf skate lesson</a>.</p>

  <h2 class="rv-up">Quick answers</h2>
  {faq_html(gfaq)}
 </div>
</div></section>
'''
    h += book_section(R, selected="beginner")
    h += footer(R)
    write(p, h)

def privacy():
    p, R = "privacy.html", ""
    h = head(R, p, "Privacy Policy | Samba Surf Shop & School, Taghazout",
             "How Samba Surf Shop & School handles your data: booking requests on WhatsApp, Google Analytics, Google Ads cookies and your choices.",
             schema=[crumbs_schema([("Home", ""), ("Privacy policy", p)])])
    h += header(R, p)
    h += phero(R, [("Privacy policy", None)], "Your data", "Privacy policy", "How we handle your information when you visit our website or book a surf lesson.",
               "images/open-group-session/2.webp", "Surf students getting ready on the beach in Taghazout")
    sec = lambda t, body: f'<h2>{t}</h2>{body}'
    body = (
        f'<p><strong>Last updated:</strong> [TO CONFIRM: publication date]</p>'
        + sec("Who we are", f'<p>Samba Surf Shop &amp; School, {esc(ADDRESS)}. We are responsible for the personal data collected through sambasurfshop.com.</p><p>Email: {EMAIL}</p><p>Phone and WhatsApp: {PHONE}</p>')
        + sec("Booking requests", '<p>Our booking form does not send or store anything on our website. When you press the WhatsApp button, your phone or computer opens WhatsApp with a message you can edit before sending. We only receive what you choose to send us, such as your name, dates, group size and surf level, and we use it to answer you and organise your lesson.</p>')
        + sec("Messages and calls", '<p>If you contact us by WhatsApp, phone or email, we use your details to reply to you and manage your booking.</p>')
        + sec("Website measurement", '<p>With your consent, we use Google Analytics to understand how visitors use our website, for example which pages are viewed, the type of device and the approximate country.</p>')
        + sec("Advertising measurement", '<p>With your consent, Google Ads cookies tell us whether a visit from one of our ads led to a booking request, a WhatsApp message or a phone call.</p>')
        + sec("Google reviews on our website", '<p>The Google reviews shown on our website are copied once a day from our own Google Business Profile and stored on our website. Your browser does not contact Google to display them.</p>')
        + sec("Your cookie choice", '<p>On your first visit, a banner asks whether you accept Google Analytics and Google Ads cookies. If you reject them, these cookies are not used, and Google only receives limited signals without cookies. You can change your choice at any time with the Cookie settings link at the bottom of every page.</p>')
        + sec("Who receives data", '<ul><li>Google, for Google Analytics and Google Ads, under the Google Privacy Policy.</li><li>WhatsApp, when you choose to contact us on WhatsApp.</li><li>GitHub, which hosts our website and may keep technical logs such as IP addresses for security.</li></ul><p>We do not sell your personal data.</p>')
        + sec("How long we keep data", '<p>Booking messages: [TO CONFIRM]. Google Analytics data: [TO CONFIRM].</p>')
        + sec("Your rights", f'<p>You can ask us to access, correct or delete your personal data, or object to its use, by writing to {EMAIL}. Visitors from the European Union also have rights under the GDPR, including the right to complain to their data protection authority. In Morocco, personal data is protected by Law 09-08, supervised by the CNDP.</p>')
    )
    h += f'<section class="sec"><div class="wrap prose" style="max-width:820px">{body}</div></section>\n'
    h += footer(R)
    write(p, h)

def seo_files():
    pages = ["", "surf-packages.html", "courses/open-group-session.html", "courses/intermediate-surf-lessons.html", "courses/private-surf-coaching.html",
             "courses/private-group-surf.html", "courses/surf-guiding.html", "activities.html", "activities/sand-dunes.html", "activities/paradise-valley.html",
             "activities/surf-skate.html", "about.html", "gallery.html", "faq.html", "contact.html", "learn-to-surf-taghazout.html"]
    import re as _re
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
    for u in pages:
        html_ = open(os.path.join(ROOT, u or "index.html"), encoding="utf-8").read()
        srcs = []
        for m in _re.findall(r'<img src="(?:\.\./)*((?:images|assets)/[^"?]+)"', html_):
            if m not in srcs and "logo" not in m:
                srcs.append(m)
        imgs = "".join(f"<image:image><image:loc>{SITE}/{x}</image:loc></image:image>" for x in srcs[:8])
        sm += f"  <url><loc>{SITE}/{u}</loc><lastmod>{TODAY}</lastmod>{imgs}</url>\n"
    write("sitemap.xml", sm + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write("404.html", head("/", "404.html", "Page not found | Samba Surf Taghazout", "This page doesn't exist. Find surf lessons in Taghazout at Samba Surf Shop & School.").replace('<link rel="canonical" href="https://sambasurfshop.com/404.html">', '<meta name="robots" content="noindex">')
          + header("/", "", solid=True) + f'<section class="sec" style="padding-top:calc(var(--hdr) + 80px);min-height:70vh"><div class="wrap center"><p class="eyebrow">404</p><h1>Wiped out!</h1><p class="lede">This page doesn\'t exist — but the waves do.<br><span lang="fr">Cette page n\'existe pas — mais les vagues, si.</span></p><div class="actions" style="justify-content:center;margin-top:24px"><a class="btn btn--primary" href="/">Back to home</a><a class="btn btn--line" href="/surf-packages.html">See surf lessons</a><a class="btn btn--line" href="/fr/" lang="fr">Accueil en français</a></div></div></section>' + footer("/"))
    m = json.load(open(os.path.join(ROOT, "site.webmanifest")))
    m.update({"background_color": "#FFFAF0", "theme_color": "#14110F", "description": "Surf school and surf shop in Taghazout, Morocco."})
    write("site.webmanifest", json.dumps(m, indent=2))

home(); lesson_pages(); activity_pages(); lessons_hub(); activities_hub(); about(); faq_page(); gallery(); contact(); guide(); privacy(); seo_files()
print("built")
