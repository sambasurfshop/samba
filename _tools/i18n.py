#!/usr/bin/env python3
"""Builds the French site from the finished English pages.
   python3 i18n.py collect  -> writes the list of texts to translate (fr_keys.json)
   python3 i18n.py build    -> writes /fr/ pages; fails if any text has no translation
"""
import json, re, os, sys, posixpath
from urllib.parse import urljoin, urlparse, quote, unquote
from bs4 import BeautifulSoup, NavigableString, Tag, Comment, Doctype
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n_map import FR, SITE, public

ROOT = "/home/claude/preview/samba-main"
LETTERS = re.compile(r"[A-Za-zÀ-ÿ]")
SVGTOK = re.compile(r"⟦(\d+)⟧")
ATTRS = ("alt", "aria-label", "placeholder", "title", "label")
META_TR = {("name", "description"), ("property", "og:title"), ("property", "og:description")}
# Text that stays the same in French (names, brands, places, contact details)
KEEP = {
 "Samba Surf Shop & School", "Samba Surf Shop &amp; School", "Samba Surf Shop", "Samba", "Taghazout", "Google", "Tripadvisor", "WhatsApp",
 "Instagram", "Google Maps", "GetYourGuide", "Viator", "Paradise Valley", "Youness Wakrim", "FAQ", "EN", "FR", "English",
 "Version française", "Language / Langue", "sambasurfshop@gmail.com", "+212 689 885 266", "Samba Surf Shop Taghazout", "Samba Surf Taghazout",
 "Tamraght", "Aourir", "Agadir", "Aghroud village", "Surf skate", "Samba Surf", "Taghazout, Agadir", "Sitemap", "Google Business Profile API",
}
def norm(s): return re.sub(r"\s+", " ", s).strip()

def norm_key(s):
    s = norm(s)
    return s.replace(" ,", ",")

def site_path(href, base):
    u = urlparse(urljoin("https://x/" + base, href))
    return u.path.lstrip("/"), u.query, u.fragment

def map_target(path):
    if path in ("", "index.html"): path = "index.html"
    return FR.get(path, path)

def rebase(href, base_en, fr_page):
    if not href or href.startswith(("http:", "https:", "mailto:", "tel:", "data:", "#", "javascript:")):
        return href
    path, q, f = site_path(href, base_en)
    tgt = map_target(path)
    rel = posixpath.relpath(tgt, posixpath.dirname(fr_page) or ".")
    return rel + ("?" + q if q else "") + ("#" + f if f else "")

def mixed(el):
    """An element whose own text is mixed with inline markup (translate as one HTML unit)."""
    has_text = any(isinstance(c, NavigableString) and not isinstance(c, Comment) and LETTERS.search(c) for c in el.children)
    has_el = any(isinstance(c, Tag) and c.name != "svg" for c in el.children)
    return has_text and has_el

def unit_html(el, base):
    svgs = []
    parts = []
    for c in el.children:
        if isinstance(c, Tag) and c.name == "svg":
            svgs.append(str(c)); parts.append(f"⟦{len(svgs)-1}⟧"); continue
        if isinstance(c, Tag):
            c2 = BeautifulSoup(str(c), "html.parser")
            for a in c2.find_all(href=True):
                if not a["href"].startswith(("http", "mailto", "tel", "#")):
                    pth, q, f = site_path(a["href"], base)
                    a["href"] = "/" + pth + ("?" + q if q else "") + ("#" + f if f else "")
            for sv in c2.find_all("svg"):
                svgs.append(str(sv)); sv.replace_with(f"⟦{len(svgs)-1}⟧")
            parts.append(str(c2))
        else:
            parts.append(str(c).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    return norm_key("".join(parts)), svgs

class Tr:
    def __init__(self, table, collect=False):
        self.t = table; self.collect = collect; self.keys = {}; self.missing = {}
    def get(self, key, kind, page):
        if not LETTERS.search(key) or key in KEEP or re.fullmatch(r"[A-Z★]{1,3}", key):
            return None
        if self.collect:
            self.keys.setdefault(key, (kind, page)); return self.t.get(key)
        v = self.t.get(key)
        if v is None:
            self.missing.setdefault(key, (kind, page))
        return v

def translate_page(en_path, tr):
    fr_path = FR[en_path]
    html = open(os.path.join(ROOT, en_path), encoding="utf-8").read()
    soup = BeautifulSoup(html, "html.parser")
    soup.html["lang"] = "fr"

    # 1) visible text
    def walk(el):
        for c in list(el.children):
            if isinstance(c, (Comment, Doctype)):
                continue
            if isinstance(c, Tag):
                if c.name in ("script", "style", "svg") or c.get("translate") == "no":
                    continue
                if mixed(c):
                    key, svgs = unit_html(c, en_path)
                    v = tr.get(key, "html", en_path)
                    if v:
                        v = SVGTOK.sub(lambda m: svgs[int(m.group(1))], v)
                        c.clear()
                        for n in list(BeautifulSoup(v, "html.parser").contents):
                            c.append(n)
                    continue
                walk(c)
            elif isinstance(c, NavigableString):
                raw = str(c); key = norm_key(raw)
                m = re.fullmatch(r"€\s?(\d+(?:[.,]\d+)?)", key)
                if m:  # French price format: 35 €
                    c.replace_with(raw.replace(key, m.group(1) + "\u00a0€")); continue
                v = tr.get(key, "text", en_path)
                if v:
                    lead = raw[:len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
                    c.replace_with(lead + v + trail)
    walk(soup)

    # 2) attributes
    for el in soup.find_all(True):
        if el.find_parent(attrs={"translate": "no"}) or el.get("translate") == "no":
            continue
        for a in ATTRS:
            if el.has_attr(a) and isinstance(el[a], str):
                v = tr.get(norm_key(el[a]), "attr:" + a, en_path)
                if v: el[a] = v
        if el.name == "meta":
            for k, val in META_TR:
                if el.get(k) == val:
                    v = tr.get(norm_key(el["content"]), "meta", en_path)
                    if v: el["content"] = v
            if el.get("property") == "og:locale":
                el["content"] = "fr_FR"
                alt = soup.new_tag("meta"); alt["property"] = "og:locale:alternate"; alt["content"] = "en_GB"; el.insert_after(alt)
            if el.get("property") == "og:url":
                el["content"] = public(fr_path)
        if el.name == "link" and el.get("rel") == ["canonical"]:
            el["href"] = public(fr_path)

    # 3) WhatsApp messages
    for a in soup.find_all("a", href=re.compile(r"^https://wa\.me/")):
        u = urlparse(a["href"]); q = dict(x.split("=", 1) for x in u.query.split("&") if "=" in x)
        if "text" in q:
            txt = unquote(q["text"]); v = tr.get(norm_key(txt), "whatsapp", en_path)
            if v: a["href"] = f"https://wa.me{u.path}?text={quote(v)}"

    # 4) structured data + gallery data
    def tr_json(o, parent_type=None):
        if isinstance(o, dict):
            t = o.get("@type"); t = "+".join(t) if isinstance(t, list) else t
            for k, v in list(o.items()):
                if k in ("name", "description", "headline", "text", "serviceType") and isinstance(v, str):
                    r = tr.get(norm_key(v), "schema", en_path)
                    if r: o[k] = r
                elif k == "touristType" and isinstance(v, list):
                    o[k] = [tr.get(norm_key(x), "schema", en_path) or x for x in v]
                elif k in ("url", "item", "mainEntityOfPage") and isinstance(v, str) and v.startswith(SITE) and "LocalBusiness" not in (t or "") and t != "WebSite":
                    pth = v[len(SITE):].lstrip("/") or "index.html"
                    if pth in FR: o[k] = public(FR[pth])
                else:
                    tr_json(v, t)
            if t == "Article": o["inLanguage"] = "fr"
        elif isinstance(o, list):
            for x in o: tr_json(x, parent_type)
    for sc in soup.find_all("script", type="application/ld+json"):
        d = json.loads(sc.string); tr_json(d)
        sc.string = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    for sc in soup.find_all("script"):
        if sc.string and sc.string.startswith("window.SAMBA_GALLERY="):
            data = json.loads(sc.string[len("window.SAMBA_GALLERY="):].rstrip(";"))
            for x in data:
                x["a"] = tr.get(norm_key(x["a"]), "gallery-alt", en_path) or x["a"]
                for k in ("s", "t"):
                    if k in x: x[k] = rebase(x[k], en_path, fr_path)
            sc.string = "window.SAMBA_GALLERY=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";"

    # 5) links & files -> French pages / correct relative paths
    for el in soup.find_all(True):
        if el.get("data-lang"):
            continue
        for a in ("href", "src"):
            if el.has_attr(a):
                if el.name == "link" and el.get("rel") in (["canonical"], ["alternate"]):
                    continue
                el[a] = rebase(el[a], en_path, fr_path)
        for a in ("srcset", "imagesrcset"):
            if el.has_attr(a):
                el[a] = ", ".join(" ".join([rebase(p.split()[0], en_path, fr_path)] + p.split()[1:]) for p in el[a].split(","))
    # 6) language switcher
    for a in soup.find_all("a", attrs={"data-lang": True}):
        if a["data-lang"] == "en":
            a["href"] = posixpath.relpath(en_path, posixpath.dirname(fr_path)); del a["aria-current"]
        else:
            a["href"] = posixpath.relpath(fr_path, posixpath.dirname(fr_path)); a["aria-current"] = "true"
    return fr_path, str(soup)

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "build"
    table = {}
    if os.path.exists(os.path.join(os.path.dirname(__file__), "fr_dict.py")):
        sys.path.insert(0, os.path.dirname(__file__)); import fr_dict; table = fr_dict.T
    tr = Tr(table, collect=(mode == "collect"))
    out = {}
    for en in FR:
        fr, html = translate_page(en, tr); out[fr] = html
    if mode == "collect":
        todo = [(k, v[0], v[1]) for k, v in tr.keys.items() if k not in table]
        json.dump(todo, open(os.path.join(os.path.dirname(__file__), "fr_keys.json"), "w"), ensure_ascii=False, indent=0)
        print(f"{len(tr.keys)} texts found, {len(todo)} still need French")
        return
    if tr.missing:
        print(f"ERROR: {len(tr.missing)} texts have no French translation:")
        for k, (kind, page) in list(tr.missing.items())[:40]: print(f"  [{kind}] {page}: {k[:110]}")
        sys.exit(1)
    for fr, html in out.items():
        p = os.path.join(ROOT, fr); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(html)
    print(f"French site written: {len(out)} pages")
    write_sitemap()

def write_sitemap():
    """Both languages, each page listing its twin (hreflang), plus page images."""
    TODAY = "2026-11-16"
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for en, fr in FR.items():
        html = open(os.path.join(ROOT, en), encoding="utf-8").read()
        imgs = []
        for m in re.findall(r'<img src="(?:\.\./)*((?:images|assets)/[^"?]+)"', html):
            if m not in imgs and "logo" not in m: imgs.append(m)
        img_xml = "".join(f"<image:image><image:loc>{SITE}/{x}</image:loc></image:image>" for x in imgs[:8])
        alts = (f'<xhtml:link rel="alternate" hreflang="en" href="{public(en)}"/>'
                f'<xhtml:link rel="alternate" hreflang="fr" href="{public(fr)}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{public(en)}"/>')
        for page in (en, fr):
            sm.append(f"  <url><loc>{public(page)}</loc><lastmod>{TODAY}</lastmod>{alts}{img_xml}</url>")
    sm.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    print(f"Sitemap: {2 * len(FR)} pages (English + French)")

if __name__ == "__main__":
    main()
