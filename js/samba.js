/* Samba Surf — site script (no libraries). */
(function () {
  "use strict";
  var WA = "212689885266";
  var SCRIPT_SRC = document.currentScript && document.currentScript.src;
  /* Language: French pages have <html lang="fr"> */
  var IS_FR = (document.documentElement.lang || "").toLowerCase().indexOf("fr") === 0;
  var LOC = IS_FR ? "fr-FR" : "en-GB";
  var TXT = IS_FR ? {
    hi: "Bonjour Samba ! Je souhaite réserver :", date: "Date", flexible: "Flexible", time: "Horaire", people: "Personnes",
    level: "Niveau de surf", name: "Nom", notes: "Remarques", avail: "Est-ce disponible ?",
    estimate: "Total estimé", person: "personne", persons: "personnes", onRequest: "Sur demande", confirm: "Nous confirmons le prix sur WhatsApp",
    reviews: "avis Google", onGoogle: "sur Google", rated: function (r) { return "Note de " + r + " sur 5"; },
    more: "Lire la suite", less: "Réduire", review: "Avis Google", user: "Utilisateur Google",
    ckMsg: "Cookies Google Analytics et Google Ads pour mesurer notre site et nos annonces.",
    ckAccept: "Accepter", ckReject: "Refuser", ckMore: "Politique de confidentialité", ckLink: "confidentialite.html", ckLabel: "Choix des cookies"
  } : {
    hi: "Hi Samba! I'd like to book:", date: "Date", flexible: "Flexible", time: "Time", people: "People",
    level: "Surf level", name: "Name", notes: "Notes", avail: "Is this available?",
    estimate: "Estimated total", person: "person", persons: "people", onRequest: "On request", confirm: "We'll confirm the price on WhatsApp",
    reviews: "Google reviews", onGoogle: "on Google", rated: function (r) { return "Rated " + r + " out of 5"; },
    more: "Read more", less: "Show less", review: "Google review", user: "Google user",
    ckMsg: "We use Google Analytics and Google Ads cookies to measure our site and ads.",
    ckAccept: "Accept", ckReject: "Reject", ckMore: "Privacy policy", ckLink: "privacy.html", ckLabel: "Cookie choice"
  };
  function euro(n) { return IS_FR ? n + " €" : "€" + n; }

  /* Google Ads conversions (labels from the Google Ads account; one tap = one conversion) */
  var ADS_CONV = {
    booking: "AW-17595297428/HHQZCMmD5sMdEJTdi8ZB",   // Booking request (WhatsApp form) - primary
    whatsapp: "AW-17595297428/IgcyCLu-w5IdEJTdi8ZB",  // WhatsApp click (direct) - secondary
    phone: "AW-17595297428/1Dx6CNPl58MdEJTdi8ZB"      // Phone click - secondary
  };
  var adsLast = {};
  function adsConversion(kind, done) {
    var now = Date.now();
    if (typeof window.gtag !== "function" || (adsLast[kind] && now - adsLast[kind] < 2000)) { if (done) done(); return; }
    adsLast[kind] = now;
    var p = { send_to: ADS_CONV[kind], transport_type: "beacon" };
    if (done) p.event_callback = done;
    window.gtag("event", "conversion", p);
  }

  /* Where the visitor came from, shown as "Ref: ..." in the WhatsApp message, so a chat can be matched to a booking.
     Nothing is stored: the code only travels in the page address (?src=...). Partners can use e.g. ?src=azoul */
  var REF = (function () {
    var q = new URLSearchParams(location.search), src = (q.get("src") || "").toLowerCase();
    if (/^[a-z0-9-]{2,16}$/.test(src)) return src;
    if (q.get("gclid") || q.get("gbraid") || q.get("wbraid")) return "ad";
    if (/gbp|gmb|maps/i.test([q.get("utm_source"), q.get("utm_medium"), q.get("utm_campaign")].join(" "))) return "maps";
    if (/^https?:\/\/(www\.)?(google|bing|duckduckgo|ecosia)\.[a-z.]+(\/|$)/i.test(document.referrer)) return "search";
    return "";
  })();
  function refLine() { return REF ? "Ref: " + REF.toUpperCase() : ""; }
  if (REF) {
    document.querySelectorAll('a[href*="wa.me/"]').forEach(function (a) {
      try {
        var u = new URL(a.href), t = u.searchParams.get("text") || "";
        a.href = u.origin + u.pathname + "?text=" + encodeURIComponent((t ? t + "\n\n" : "") + refLine());
      } catch (e) {}
    });
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href]");
      if (!a || a.origin !== location.origin || a.hasAttribute("download") || (a.getAttribute("href") || "").charAt(0) === "#") return;
      try { var u = new URL(a.href); u.searchParams.set("src", REF); a.href = u.href; } catch (err) {}
    }, true);
  }
  document.documentElement.classList.add("js");

  /* Header: solid background after scrolling */
  var hdr = document.querySelector(".hdr");
  function onScroll() {
    if (!hdr || hdr.classList.contains("hdr--solid")) return;
    hdr.classList.toggle("is-solid", window.scrollY > 40);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Mobile menu */
  var burger = document.querySelector(".burger");
  if (burger) {
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", open);
      if (hdr) hdr.classList.toggle("is-solid", open || window.scrollY > 40);
    });
    document.querySelectorAll(".mnav a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("menu-open");
        burger.setAttribute("aria-expanded", false);
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && document.body.classList.contains("menu-open")) burger.click();
    });
  }

  /* Reveal on scroll: large screens only, and only for blocks below the first screen.
     On phones everything is visible at once, so nothing looks empty while scrolling. */
  if ("IntersectionObserver" in window && window.matchMedia("(min-width: 901px)").matches &&
      !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var vh = window.innerHeight, later = [].filter.call(document.querySelectorAll(".rv-up"), function (el) {
      return el.getBoundingClientRect().top > vh;
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    });
    later.forEach(function (el) { el.classList.add("wait"); io.observe(el); });
  }

  /* Sideways-scrolling strips: load their photos as soon as the strip is near the screen */
  var strips = document.querySelectorAll(".marquee,.steps");
  function loadAll(c) { c.querySelectorAll('img[loading="lazy"]').forEach(function (i) { i.loading = "eager"; }); }
  if ("IntersectionObserver" in window) {
    var so = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) { loadAll(e.target); so.unobserve(e.target); } });
    }, { rootMargin: "600px 0px" });
    strips.forEach(function (c) { so.observe(c); });
  } else { strips.forEach(loadAll); }

  /* WhatsApp button: show its label briefly once */
  var wa = document.querySelector(".wa");
  if (wa) {
    setTimeout(function () { wa.classList.add("is-peek"); }, 2500);
    setTimeout(function () { wa.classList.remove("is-peek"); }, 7000);
  }

  /* Count WhatsApp clicks in Google Analytics */
  document.addEventListener("click", function (e) {
    if (typeof window.gtag !== "function" || !e.target.closest) return;
    var a = e.target.closest("a[href]"); if (!a) return;
    var h = a.getAttribute("href") || "", ev = null;
    if (h.indexOf("wa.me") > -1) ev = "whatsapp_click";
    else if (h.indexOf("tel:") === 0) ev = "phone_click";
    else if (h.indexOf("mailto:") === 0) ev = "email_click";
    else if (/maps\.app\.goo\.gl|google\.[a-z.]+\/maps/.test(h)) ev = "directions_click";
    else if (/tripadvisor|getyourguide|viator|instagram/.test(h)) ev = "profile_click";
    if (ev) window.gtag("event", ev, { lead_source: REF || "direct", link_text: (a.textContent || a.getAttribute("aria-label") || "").trim().slice(0, 60), link_url: h.slice(0, 100), page_path: location.pathname });
    if (ev === "whatsapp_click" && !a.closest("#bookForm")) adsConversion("whatsapp");
    else if (ev === "phone_click") adsConversion("phone");
  });

  /* Booking form -> WhatsApp */
  var form = document.getElementById("bookForm");
  if (form) {
    var svc = form.querySelector("#bf-service");
    var ppl = form.querySelector("#bf-people");
    var date = form.querySelector("#bf-date");
    var lvlWrap = form.querySelector("#bf-level-wrap");
    var est = form.querySelector("#bf-est");
    var estLbl = form.querySelector("#bf-est-lbl");

    var d = new Date(); d.setMinutes(d.getMinutes() - d.getTimezoneOffset());
    if (date) date.min = d.toISOString().slice(0, 10);

    // preselect from ?service= or #book-xxx
    try {
      var want = new URLSearchParams(location.search).get("service");
      if (want) for (var i = 0; i < svc.options.length; i++) if (svc.options[i].value === want) svc.selectedIndex = i;
    } catch (err) {}

    function update() {
      var opt = svc.options[svc.selectedIndex];
      var price = parseFloat(opt.getAttribute("data-price") || "0");
      var surf = opt.getAttribute("data-surf") === "1";
      var n = Math.max(1, parseInt(ppl.value || "1", 10));
      if (lvlWrap) lvlWrap.classList.toggle("field--hide", !surf);
      if (price > 0) {
        est.textContent = euro(price * n);
        estLbl.textContent = TXT.estimate + " · " + euro(price) + " × " + n + " " + (n > 1 ? TXT.persons : TXT.person);
      } else {
        est.textContent = TXT.onRequest;
        estLbl.textContent = TXT.confirm;
      }
    }
    svc.addEventListener("change", update);
    ppl.addEventListener("input", update);
    form.querySelectorAll(".stepper button").forEach(function (b) {
      b.addEventListener("click", function () {
        var v = Math.max(1, Math.min(30, (parseInt(ppl.value || "1", 10)) + (b.dataset.step === "+" ? 1 : -1)));
        ppl.value = v; update();
      });
    });
    update();

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var v = function (id) { var el = form.querySelector(id); return el ? el.value.trim() : ""; };
      var opt = svc.options[svc.selectedIndex];
      var sep = IS_FR ? " : " : ": ";
      var lines = [
        TXT.hi,
        "• " + opt.text.replace(/\s+—.*$/, ""),
        "• " + TXT.date + sep + (v("#bf-date") ? new Date(v("#bf-date") + "T12:00").toLocaleDateString(LOC, { weekday: "short", day: "numeric", month: "short", year: "numeric" }) : TXT.flexible),
        "• " + TXT.time + sep + v("#bf-time"),
        "• " + TXT.people + sep + v("#bf-people")
      ];
      if (opt.getAttribute("data-surf") === "1") lines.push("• " + TXT.level + sep + v("#bf-level"));
      lines.push("• " + TXT.name + sep + v("#bf-name"));
      if (v("#bf-notes")) lines.push("• " + TXT.notes + sep + v("#bf-notes"));
      lines.push("", TXT.avail);
      if (REF) lines.push("", refLine());
      var url = "https://wa.me/" + WA + "?text=" + encodeURIComponent(lines.join("\n"));
      if (typeof window.gtag === "function") window.gtag("event", "booking_form_submit", { service: opt.value, lead_source: REF || "direct" });
      // Count the booking request in Google Ads, then open WhatsApp (never waits more than 0.8 s)
      var opened = false;
      var openWa = function () { if (opened) return; opened = true; window.location.href = url; };
      adsConversion("booking", openWa);
      setTimeout(openWa, 800);
    });
  }

  /* Gallery: filters, load more, lightbox */
  var gal = document.getElementById("gallery");
  if (gal && window.SAMBA_GALLERY) {
    var data = window.SAMBA_GALLERY, cat = "all", shown = 0, PAGE = 24, list = [];
    var more = document.getElementById("galMore");
    function filtered() { return data.filter(function (x) { return cat === "all" || x.c === cat; }); }
    // Masonry: photos go into real columns (each added to the shortest one)
    var cols = [], heights = [];
    function colCount() { var w = gal.clientWidth; return w < 560 ? 2 : w < 900 ? 3 : 4; }
    function makeCols() {
      gal.innerHTML = ""; cols = []; heights = [];
      for (var i = 0, n = colCount(); i < n; i++) { var c = document.createElement("div"); c.className = "masonry__col"; gal.appendChild(c); cols.push(c); heights.push(0); }
    }
    function place(a, x) {
      var k = 0; for (var i = 1; i < cols.length; i++) if (heights[i] < heights[k] - 0.01) k = i;
      cols[k].appendChild(a); heights[k] += x.h / x.w;
    }
    function item(x, idx) {
      var a = document.createElement("a");
      a.href = x.s; a.dataset.i = idx;
      var im = document.createElement("img");
      im.alt = x.a; im.width = x.w; im.height = x.h; im.decoding = "async";
      im.loading = "lazy"; im.src = x.t || x.s;
      a.appendChild(im);
      return a;
    }
    function render(reset) {
      if (reset) { shown = 0; list = filtered(); makeCols(); }
      list.slice(shown, shown + PAGE).forEach(function (x, i) { place(item(x, shown + i), x); });
      shown = Math.min(list.length, shown + PAGE);
      more.hidden = shown >= list.length;
    }
    var rt;
    window.addEventListener("resize", function () {
      clearTimeout(rt);
      rt = setTimeout(function () {
        if (colCount() === cols.length) return;
        var nodes = [].slice.call(gal.querySelectorAll("a")).sort(function (p, q) { return p.dataset.i - q.dataset.i; });
        makeCols(); nodes.forEach(function (n) { place(n, list[+n.dataset.i]); });
      }, 150);
    });
    document.querySelectorAll(".filters button").forEach(function (b) {
      b.addEventListener("click", function () {
        document.querySelectorAll(".filters button").forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true"); cat = b.dataset.cat; render(true);
      });
    });
    more.addEventListener("click", function () { render(false); });
    render(true);

    var lb = document.getElementById("lb"), lbImg = lb.querySelector("img"), lbC = lb.querySelector(".lb__c"), cur = 0;
    function show(i) { cur = (i + list.length) % list.length; lbImg.src = list[cur].s; lbImg.alt = list[cur].a; lbC.textContent = (cur + 1) + " / " + list.length; }
    gal.addEventListener("click", function (e) {
      var a = e.target.closest("a"); if (!a) return; e.preventDefault();
      show(+a.dataset.i); lb.classList.add("open"); document.body.style.overflow = "hidden"; lb.querySelector(".lb__x").focus();
    });
    function close() { lb.classList.remove("open"); document.body.style.overflow = ""; }
    lb.querySelector(".lb__x").addEventListener("click", close);
    lb.querySelector(".lb__p").addEventListener("click", function () { show(cur - 1); });
    lb.querySelector(".lb__n").addEventListener("click", function () { show(cur + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close(); if (e.key === "ArrowLeft") show(cur - 1); if (e.key === "ArrowRight") show(cur + 1);
    });
    var sx = null;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1)); sx = null; });
  }


  /* ---------- Live Google reviews (data/google-reviews.json, synced daily) ---------- */
  (function () {
    var hooks = document.querySelectorAll("[data-gr-list],[data-gr-chip],[data-gr-trust],[data-gr-summary]");
    if (!hooks.length || !window.fetch) return;
    var root = (SCRIPT_SRC || "").replace(/js\/samba\.js.*$/, "");
    fetch(root + "data/google-reviews.json", { cache: "no-cache" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) { if (valid(d)) render(d); })
      .catch(function () { /* keep the no-number fallback */ });

    function valid(d) {
      return d && d.status === "ok" && typeof d.averageRating === "number" && d.averageRating > 0 && d.averageRating <= 5 &&
        typeof d.totalReviewCount === "number" && d.totalReviewCount > 0 && Array.isArray(d.reviews);
    }
    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
    function fmtRating(x) { var r = (Math.round(x * 10) / 10).toFixed(1); return IS_FR ? r.replace(".", ",") : r; }
    function fmtCount(n) { return n.toLocaleString(IS_FR ? "fr-FR" : "en-US"); }
    function stars(node, rating) {
      node.innerHTML = "";
      node.classList.add("gstars");
      node.setAttribute("role", "img");
      node.setAttribute("aria-label", TXT.rated(fmtRating(rating)));
      var fill = el("span", "gstars__fill"); fill.style.width = Math.max(0, Math.min(100, rating / 5 * 100)) + "%";
      node.appendChild(fill);
    }
    function monthYear(iso) {
      var dt = new Date(iso); if (isNaN(dt)) return "";
      return dt.toLocaleDateString(LOC, { month: "short", year: "numeric" });
    }
    function initials(name) {
      var p = name.trim().split(/\s+/).filter(Boolean);
      return ((p[0] || "G")[0] + (p.length > 1 ? p[p.length - 1][0] : "")).toUpperCase();
    }
    function set(sel, val) { document.querySelectorAll('[data-gr="' + sel + '"]').forEach(function (n) { n.textContent = val; }); }

    function render(d) {
      var rating = fmtRating(d.averageRating), count = fmtCount(d.totalReviewCount);
      set("rating", rating);
      set("count", count);
      set("chipText", count + " " + TXT.reviews);
      set("trustTitle", rating + " " + TXT.onGoogle);
      set("trustSub", count + " " + TXT.reviews);
      document.querySelectorAll('[data-gr="stars"]').forEach(function (n) { stars(n, d.averageRating); });
      document.querySelectorAll("[data-gr-summary],[data-gr-chip],[data-gr-write]").forEach(function (n) { n.hidden = false; });
      document.querySelectorAll("[data-gr-fallback]").forEach(function (n) { n.hidden = true; });
      if (d.profileUrl) document.querySelectorAll("[data-gr-link]").forEach(function (a) { a.href = d.profileUrl; });
      document.querySelectorAll("[data-gr-write]").forEach(function (p) {
        if (d.writeReviewUrl) p.querySelector("a").href = d.writeReviewUrl; else p.hidden = true;
      });

      var withText = d.reviews.filter(function (r) { return r && r.text && r.text.trim() && r.rating >= 1 && r.rating <= 5; });
      if (!withText.length) return;
      document.querySelectorAll("[data-gr-list]").forEach(function (list) {
        var limit = parseInt(list.getAttribute("data-gr-limit") || "4", 10);
        var frag = document.createDocumentFragment();
        withText.slice(0, limit).forEach(function (r) { frag.appendChild(card(r, d.profileUrl)); });
        list.innerHTML = ""; list.appendChild(frag);
      });
    }

    function card(r, link) {
      var fig = el("figure", "quote quote--live rv-up in");
      var head = el("div", "quote__head");
      var st = el("div"); stars(st, r.rating); head.appendChild(st);
      head.appendChild(el("span", "quote__src", "Google"));
      fig.appendChild(head);
      var bq = el("blockquote", "quote__text");
      bq.textContent = "“" + r.text.trim() + "”";
      fig.appendChild(bq);
      if (r.text.length > 240) {
        bq.classList.add("is-clamped");
        var more = el("button", "quote__more", TXT.more);
        more.type = "button";
        more.setAttribute("aria-expanded", "false");
        more.addEventListener("click", function () {
          var open = bq.classList.toggle("is-clamped") === false;
          more.textContent = open ? TXT.less : TXT.more;
          more.setAttribute("aria-expanded", open);
        });
        fig.appendChild(more);
      }
      var cap = el("figcaption");
      var av = el("i", null, initials(r.name || TXT.user)); av.setAttribute("aria-hidden", "true");
      var who = el("span"); who.appendChild(el("b", null, r.name || TXT.user));
      who.appendChild(document.createTextNode(monthYear(r.date) ? TXT.review + " · " + monthYear(r.date) : TXT.review));
      cap.appendChild(av); cap.appendChild(who);
      fig.appendChild(cap);
      return fig;
    }
  })();

  var y = document.getElementById("yr"); if (y) y.textContent = new Date().getFullYear();
  /* ---------- Cookie consent (Google Consent Mode v2; defaults are set in <head>) ---------- */
  (function () {
    var KEY = "samba_consent_v1", AGE = 1000 * 60 * 60 * 24 * 182;
    function saved() {
      try { var c = JSON.parse(localStorage.getItem(KEY) || "null"); if (c && Date.now() - c.t < AGE) return c; } catch (e) {}
      return null;
    }
    function choose(granted) {
      try { localStorage.setItem(KEY, JSON.stringify({ g: granted, t: Date.now() })); } catch (e) {}
      var v = granted ? "granted" : "denied";
      if (typeof window.gtag === "function") window.gtag("consent", "update", { ad_storage: v, ad_user_data: v, ad_personalization: v, analytics_storage: v });
      var b = document.getElementById("ck"); if (b) b.parentNode.removeChild(b);
      window.removeEventListener("resize", room);
      document.documentElement.classList.remove("ck-on");
    }
    /* Keep the booking buttons free: the page and the WhatsApp button move up by the banner's height */
    function room() {
      var b = document.getElementById("ck"); if (!b) return;
      document.documentElement.style.setProperty("--ck-h", b.offsetHeight + 12 + "px");
      document.documentElement.classList.add("ck-on");
    }
    function show() {
      if (document.getElementById("ck")) return;
      var root = (SCRIPT_SRC || "").replace(/js\/samba\.js.*$/, "");
      var link = root + (IS_FR ? "fr/" : "") + TXT.ckLink;
      var b = document.createElement("div");
      b.id = "ck"; b.className = "ck"; b.setAttribute("role", "region"); b.setAttribute("aria-label", TXT.ckLabel);
      var p = document.createElement("p"); p.textContent = TXT.ckMsg + " ";
      var a = document.createElement("a"); a.href = link; a.textContent = TXT.ckMore; p.appendChild(a);
      var btns = document.createElement("div"); btns.className = "ck__btns";
      var no = document.createElement("button"); no.type = "button"; no.className = "btn btn--ghost btn--sm"; no.textContent = TXT.ckReject;
      var yes = document.createElement("button"); yes.type = "button"; yes.className = "btn btn--primary btn--sm"; yes.textContent = TXT.ckAccept;
      no.addEventListener("click", function () { choose(false); });
      yes.addEventListener("click", function () { choose(true); });
      btns.appendChild(no); btns.appendChild(yes);
      b.appendChild(p); b.appendChild(btns);
      document.body.appendChild(b);
      room(); window.addEventListener("resize", room);
    }
    document.querySelectorAll("[data-consent-open]").forEach(function (l) {
      l.addEventListener("click", function (e) { e.preventDefault(); show(); });
    });
    if (!saved()) show();
  })();
})();
