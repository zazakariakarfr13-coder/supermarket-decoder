/* Supermarket Decoder: ☰ menu (table of contents) on every page + site search on the homepage.
   Reads assets/search-index.json (or .fr.json / .ar.json, made by scripts/make_search_index.py) and speaks
   the page's language (<html lang>). Plain script, no build step. */
(function () {
  "use strict";

  // Lowercase, drop French accents and Arabic short vowels, even out Arabic letter forms, and drop a
  // leading "ال" (the), so "edulco" finds "Édulcorants" and "سكر" finds "السكر".
  function fold(s) {
    return String(s).toLowerCase()
      .replace(/œ/g, "oe").replace(/æ/g, "ae")
      .normalize("NFD").replace(/[̀-ͯ]/g, "").normalize("NFC")
      .replace(/[ً-ْٰـ]/g, "")
      .replace(/[أإآٱ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي")
      .replace(/(^|[^\p{L}\p{N}])ال(?=\p{L}{2})/gu, "$1");
  }
  function words(s) { return s.split(/[^\p{L}\p{N}]+/u); }

  // Ranking shared with Keep or Toss: name start > word start > anywhere in name > keyword word start.
  function match(pages, query, limit) {
    var q = fold(query.trim());
    if (!q) return [];
    var scored = [];
    pages.forEach(function (p) {
      var n = fold(p.t), k = fold(p.k || ""), score = -1;
      if (n.indexOf(q) === 0) score = 0;
      else if (words(n).some(function (w) { return w.indexOf(q) === 0; })) score = 1;
      else if (n.indexOf(q) >= 0) score = 2;
      else if (words(k).some(function (w) { return w.indexOf(q) === 0; })) score = 3;
      else if (k.indexOf(q) >= 0) score = 4;
      if (score >= 0) scored.push([score, p]);
    });
    scored.sort(function (a, b) { return a[0] - b[0] || a[1].t.localeCompare(b[1].t); });
    return scored.slice(0, limit).map(function (x) { return x[1]; });
  }

  // Main sections shown in the top bar, in order; labels for each language in T.sec.
  var SECTIONS = ["decoder", "dictionary", "how-its-made", "additives", "factory-vs-kitchen", "play", "free-resources"];
  // "fr/additives/e471.html" -> "additives"; the homepage and pages outside the sections -> null.
  function sectionOf(pathAfterBase) {
    var first = String(pathAfterBase).replace(/^\/+/, "").replace(/^(fr|ar)(\/|$)/, "").split("/")[0];
    return SECTIONS.indexOf(first) >= 0 ? first : null;
  }

  // Product of the week: the latest week whose start (ISO date, s) is on or before today. Before the first week
  // starts, the soonest one (shown as "from <date>"), so the queue isn't given away. No weeks: null.
  function currentWeek(weeks, todayISO) {
    var sorted = weeks.slice().sort(function (a, b) { return a.s < b.s ? -1 : a.s > b.s ? 1 : 0; });
    var started = sorted.filter(function (w) { return w.s <= todayISO; });
    return started.length ? started[started.length - 1] : (sorted[0] || null);
  }
  function todayISO() {
    var d = new Date(), p = function (n) { return (n < 10 ? "0" : "") + n; };
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate());
  }

  if (typeof module !== "undefined" && module.exports) module.exports = { match: match, fold: fold, sectionOf: sectionOf, SECTIONS: SECTIONS, currentWeek: currentWeek };
  if (typeof document === "undefined") return;

  var me = document.currentScript;
  if (!me) return;
  var base = new URL("..", me.src); // assets/nav.js -> site root
  var lang = (document.documentElement.lang || "en").slice(0, 2);
  if (lang !== "fr" && lang !== "ar") lang = "en";
  var pre = lang === "en" ? "" : lang + "/";

  var T = {
    en: { menu: "Menu", contents: "Site contents", onPage: "On this page", verdict: "Verdict", score: "Kitchen score",
          guide: "The guide", guideTitle: "Read any label in 30 seconds", guideText: "53-page illustrated ebook with a printable cheat-sheet.",
          buy: "Get it · $9", guideLang: "", tools: "Free tools", more: "More in ", side: "More on this site",
          decoder: ["Ingredient Decoder", "paste or scan a label"], additives: ["E-number lookup", "what each code does"],
          fvk: ["Factory vs. Kitchen", "can you make it at home?"], kot: ["Keep or Toss", "how long food lasts"],
          dict: ["Factory Dictionary", "what happens inside food factories"], hm: ["How It's Made", "how foods are made, step by step"],
          home: "Supermarket Decoder home", nav: "Main sections", sec: { "decoder": "Decoder", "dictionary": "Dictionary", "how-its-made": "How It's Made", "additives": "E-numbers", "factory-vs-kitchen": "Factory vs. Kitchen", "play": "Play", "free-resources": "Free guides" },
          search: "Search the site", searchPh: "Search: sugar, E471, UHT…", searchBtn: "Search", close: "Close search",
          noMatch: "No match. Try a simpler word, like “sugar” or “E471”.", showing1: "Showing 1 matching page.",
          showingN: "Showing {n} matching pages.", none: "No matching pages found.", cover: "Cover of the Supermarket Decoder ebook" },
    fr: { menu: "Menu", contents: "Contenu du site", onPage: "Sur cette page", verdict: "Verdict", score: "Score cuisine",
          guide: "Le guide", guideTitle: "Lire une étiquette en 30 secondes", guideText: "Ebook illustré de 53 pages avec une fiche mémo à imprimer.",
          buy: "Le prendre · 9 $", guideLang: "En anglais.", tools: "Outils gratuits", more: "Plus dans : ", side: "Plus sur ce site",
          decoder: ["Décodeur d’ingrédients", "collez ou scannez une étiquette"], additives: ["Fiches additifs (E)", "à quoi sert chaque code"],
          fvk: ["Usine ou cuisine", "peut-on le faire maison ?"], kot: ["Keep or Toss", "combien de temps se garde un aliment"],
          dict: ["Dictionnaire de l’usine", "ce qui se passe dans les usines alimentaires"], hm: ["Comment c’est fait", "la fabrication des aliments, étape par étape"],
          home: "Accueil Supermarket Decoder", nav: "Rubriques principales", sec: { "decoder": "Décodeur", "dictionary": "Dictionnaire", "how-its-made": "Comment c’est fait", "additives": "Additifs (E)", "factory-vs-kitchen": "Usine ou cuisine", "play": "Jouer", "free-resources": "Guides gratuits" },
          search: "Rechercher sur le site", searchPh: "Rechercher : sucre, E471, UHT…", searchBtn: "Rechercher", close: "Fermer la recherche",
          noMatch: "Aucun résultat. Essayez un mot plus simple, comme « sucre » ou « E471 ».", showing1: "1 page trouvée.",
          showingN: "{n} pages trouvées.", none: "Aucune page trouvée.", cover: "Couverture de l’ebook Supermarket Decoder" },
    ar: { menu: "القائمة", contents: "محتويات الموقع", onPage: "في هذه الصفحة", verdict: "الحكم", score: "نقاط المطبخ",
          guide: "الدليل", guideTitle: "اقرأ أي ملصق في 30 ثانية", guideText: "كتاب إلكتروني مصوّر من 53 صفحة مع ورقة ملخّص للطباعة.",
          buy: "احصل عليه · 9 $", guideLang: "باللغة الإنجليزية.", tools: "أدوات مجانية", more: "المزيد في: ", side: "المزيد في هذا الموقع",
          decoder: ["مفكّك المكوّنات", "الصق ملصقًا أو امسحه"], additives: ["دليل الإضافات (E)", "وظيفة كل رمز"],
          fvk: ["المصنع أم المطبخ", "هل يمكن صنعه في البيت؟"], kot: ["Keep or Toss", "كم يدوم الطعام"],
          dict: ["قاموس المصنع", "ما يحدث داخل مصانع الغذاء"], hm: ["كيف يُصنع", "صنع الأغذية خطوة بخطوة"],
          home: "الصفحة الرئيسية لـ Supermarket Decoder", nav: "الأقسام الرئيسية", sec: { "decoder": "المفكّك", "dictionary": "القاموس", "how-its-made": "كيف يُصنع", "additives": "الإضافات (E)", "factory-vs-kitchen": "المصنع أم المطبخ", "play": "العب", "free-resources": "أدلة مجانية" },
          search: "ابحث في الموقع", searchPh: "ابحث: سكر أو E471 أو UHT…", searchBtn: "بحث", close: "إغلاق البحث",
          noMatch: "لا نتيجة. جرّب كلمة أبسط، مثل «سكر» أو «E471».", showing1: "صفحة واحدة مطابقة.",
          showingN: "عدد الصفحات المطابقة: {n}.", none: "لا توجد صفحات مطابقة.", cover: "غلاف كتاب Supermarket Decoder الإلكتروني" }
  }[lang];

  var css = document.createElement("link");
  css.rel = "stylesheet";
  css.href = new URL("assets/nav.css", base).href;
  document.head.appendChild(css);
  document.body.classList.add("has-sd-menu");

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function href(p) { return new URL(p.u, base).href; }

  /* ---------- side column on wide screens (pages with <body class="with-side">) ----------
     Space is reserved by site.css, so building it here never shifts the page. */
  function slug(s) { return String(s).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 50); }
  function buildSide() {
    var main = document.querySelector("main");
    if (!main || !document.body.classList.contains("with-side")) return null;
    var hs = [].slice.call(main.querySelectorAll("h2")).filter(function (h) { return !h.closest("[hidden],[data-no-toc]"); });
    var used = {};
    hs.forEach(function (h, i) {
      if (!h.id) { var id = slug(h.textContent) || "section-" + i; while (document.getElementById(id) || used[id]) id += "-" + i; h.id = id; }
      used[h.id] = 1;
    });
    var key = location.pathname.split("/").filter(Boolean).slice(-2).join("/").replace(/\.html$/, "") || "page";
    var box = "", stick = "";
    if (hs.length >= 2) {
      stick += '<nav class="sd-box sd-toc" aria-label="' + esc(T.onPage) + '"><div class="sd-bh">' + esc(T.onPage) + '</div><ol>' +
        hs.map(function (h) { return '<li><a href="#' + esc(h.id) + '">' + esc(h.textContent) + "</a></li>"; }).join("") + "</ol></nav>";
    }
    var v = main.querySelector(".verdict"), stamp = v && v.querySelector(".stamp"), num = v && v.querySelector(".num");
    if (stamp && num) {
      var vc = (v.className.match(/\b(yes|sortof|noway)\b/) || ["", ""])[1];
      box += '<div class="sd-box sd-verdict ' + vc + '"><div class="sd-bh">' + esc(T.verdict) + '</div><b>' + esc(stamp.textContent) +
        "</b><span>" + esc(T.score) + " " + esc(num.textContent) + "</span></div>";
    }
    stick += '<div class="sd-box sd-cta"><img src="https://public-files.gumroad.com/nbbfx502vssnurktwmojzb6uuqz2" alt="' + esc(T.cover) + '" width="62" height="88" loading="lazy">' +
      '<div><div class="sd-bh">' + esc(T.guide) + '</div><b>' + esc(T.guideTitle) + '</b><p>' + esc(T.guideText) +
      (T.guideLang ? ' <span class="guide-lang">' + esc(T.guideLang) + '</span>' : '') + '</p>' +
      '<a class="sd-btn" href="https://zakarfr.gumroad.com/l/supermarket-decoder?utm_source=github_pages&amp;utm_medium=sidebar&amp;utm_campaign=supermarket_decoder&amp;utm_content=' +
      encodeURIComponent(key + (lang === "en" ? "" : "-" + lang)) + '" target="_blank" rel="noopener">' + esc(T.buy) + '</a></div></div>';
    var tools = [["decoder/", "🔍", T.decoder[0], T.decoder[1]],
                 ["additives/", "🧪", T.additives[0], T.additives[1]],
                 ["dictionary/", "📖", T.dict[0], T.dict[1]],
                 ["how-its-made/", "🥛", T.hm[0], T.hm[1]],
                 ["factory-vs-kitchen/", "🏭", T.fvk[0], T.fvk[1]]];
    box += '<div class="sd-box sd-tools"><div class="sd-bh">' + esc(T.tools) + '</div><ul>' + tools.map(function (t) {
      return '<li><a href="' + esc(new URL(pre + t[0], base).href) + '"><span aria-hidden="true">' + t[1] + "</span><span><b>" + esc(t[2]) +
        "</b><small>" + esc(t[3]) + "</small></span></a></li>";
    }).join("") + '<li><a href="https://zazakariakarfr13-coder.github.io/keep-or-toss/' + pre + '?utm_source=supermarket-decoder&amp;utm_medium=referral&amp;utm_campaign=sidebar">' +
      '<span aria-hidden="true">🧊</span><span><b>' + esc(T.kot[0]) + '</b><small>' + esc(T.kot[1]) + '</small></span></a></li></ul></div>';
    box += '<div class="sd-box sd-rel" hidden><div class="sd-bh"></div><ul></ul></div>';
    var aside = document.createElement("aside");
    aside.className = "sd-side";
    aside.setAttribute("aria-label", T.side);
    aside.innerHTML = '<div class="sd-side-in">' + box + '<div class="sd-stick">' + stick + "</div></div>";
    main.appendChild(aside);
    if (hs.length >= 2 && "IntersectionObserver" in window) {
      var links = aside.querySelectorAll(".sd-toc a");
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          [].forEach.call(links, function (a) { a.classList.toggle("on", a.getAttribute("href") === "#" + e.target.id); });
        });
      }, { rootMargin: "0px 0px -70% 0px" });
      hs.forEach(function (h) { io.observe(h); });
    }
    return aside;
  }

  function fillRelated(data, aside) {
    if (!aside) return;
    var here = location.href.split("#")[0].split("?")[0].replace(/index\.html$/, "");
    var me = data.pages.filter(function (p) { return href(p).replace(/index\.html$/, "") === here; })[0];
    if (!me) return;
    var more = data.pages.filter(function (p) { return p.g === me.g && p !== me; }).slice(0, 6);
    if (!more.length) return;
    var box = aside.querySelector(".sd-rel");
    box.querySelector(".sd-bh").textContent = T.more + me.g;
    box.querySelector("ul").innerHTML = more.map(function (p) {
      return '<li><a href="' + esc(href(p)) + '">' + esc(p.t) + "</a></li>";
    }).join("");
    box.hidden = false;
  }
  weeklyPage();
  var side = buildSide();

  /* ---------- top bar: brand, main sections, site search and the ☰ menu (every page) ----------
     The page's own plain <header> stays in the HTML for readers without JavaScript; CSS hides it once the bar exists. */
  function buildTop() {
    var here = sectionOf(location.href.split("#")[0].split("?")[0].slice(base.href.length));
    var links = SECTIONS.map(function (sec) {
      var cur = sec === here ? ' aria-current="page"' : "";
      return '<li><a href="' + esc(new URL(pre + sec + "/", base).href) + '"' + cur + ">" + esc(T.sec[sec]) + "</a></li>";
    }).join("");
    var top = document.createElement("div"); // a div, so page styles written for <header> don't leak into the bar
    top.className = "sd-top";
    top.innerHTML = '<div class="sd-top-in">' +
      '<a class="sd-brand" href="' + esc(new URL(pre, base).href) + '" aria-label="' + esc(T.home) + '"><span class="sd-logo" aria-hidden="true">SD</span>' +
      '<span class="sd-name">Supermarket <b>Decoder</b></span></a>' +
      '<nav class="sd-links" aria-label="' + esc(T.nav) + '"><ul>' + links + "</ul></nav>" +
      '<div class="sd-q" role="search"><label class="sd-sr-only" for="sd-q">' + esc(T.search) + "</label>" +
      '<input id="sd-q" type="search" placeholder="' + esc(T.searchPh) + '" autocomplete="off" aria-controls="sd-q-results">' +
      '<ul id="sd-q-results" class="sd-results" hidden></ul><p id="sd-q-status" class="sd-sr-only" aria-live="polite"></p></div>' +
      '<button type="button" class="sd-q-btn" aria-expanded="false" aria-controls="sd-q" aria-label="' + esc(T.searchBtn) + '">' +
      '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg></button>' +
      '<div class="sd-menu-slot"></div></div>';
    // after the skip link (so it stays the first thing keyboard users reach), else after the language switcher
    var sw = document.querySelector("body > .skip") || document.querySelector("body > .lang-switch");
    if (sw) sw.insertAdjacentElement("afterend", top); else document.body.insertBefore(top, document.body.firstChild);
    document.body.classList.add("has-sd-top");
    var btn = top.querySelector(".sd-q-btn"), input = top.querySelector("#sd-q");
    btn.addEventListener("click", function () {
      var open = !top.classList.contains("searching");
      top.classList.toggle("searching", open);
      btn.setAttribute("aria-expanded", String(open));
      btn.setAttribute("aria-label", open ? T.close : T.searchBtn);
      if (open) input.focus();
    });
    var cur = top.querySelector('.sd-links a[aria-current="page"]');
    function showCurrent() { // bring the current section into view on phones; rect maths works the same in LTR and RTL
      if (!cur) return;
      var ul = cur.closest("ul"), cr = cur.getBoundingClientRect(), ur = ul.getBoundingClientRect();
      if (cr.left < ur.left) ul.scrollLeft += cr.left - ur.left - 16;
      else if (cr.right > ur.right) ul.scrollLeft += cr.right - ur.right + 16;
    }
    // measure only once nav.css has loaded (it is added by this script, so it may still be loading)
    if (css.sheet) showCurrent(); else css.addEventListener("load", showCurrent);
    window.addEventListener("load", showCurrent);
    function shade() { top.classList.toggle("scrolled", window.scrollY > 4); }
    window.addEventListener("scroll", shade, { passive: true });
    shade();
    return top;
  }
  var topBar = buildTop();

  /* ---------- gentle reveal for cards marked .sd-reveal (skipped when reduced motion is asked for) ---------- */
  if ("IntersectionObserver" in window && !(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches)) {
    var rv = [].slice.call(document.querySelectorAll(".sd-reveal"));
    if (rv.length) {
      document.documentElement.classList.add("sd-anim");
      var rio = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); rio.unobserve(e.target); } });
      }, { rootMargin: "0px 0px -8% 0px" });
      rv.forEach(function (el) { rio.observe(el); });
    }
  }

  function buildMenu(data) {
    var here = location.href.split("#")[0].split("?")[0].replace(/index\.html$/, "");
    var groups = data.groups.map(function (g) {
      var items = data.pages.filter(function (p) { return p.g === g; }).map(function (p) {
        var url = href(p), cur = url.replace(/index\.html$/, "") === here ? ' aria-current="page"' : "";
        return '<li><a href="' + esc(url) + '"' + cur + ">" + esc(p.t) + "</a></li>";
      }).join("");
      return items ? '<li class="sd-group"><span class="sd-h">' + esc(g) + "</span><ul>" + items + "</ul></li>" : "";
    }).join("");
    var menu = document.createElement("details");
    menu.className = "sd-menu";
    menu.innerHTML =
      '<summary aria-label="' + esc(T.menu) + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>' +
      "<span>" + esc(T.menu) + "</span></summary>" +
      '<nav class="sd-panel" aria-label="' + esc(T.contents) + '"><ul class="sd-list">' + groups + "</ul></nav>";
    var slot = topBar && topBar.querySelector(".sd-menu-slot");
    (slot || document.body).appendChild(menu);
    addWeekBox(menu.querySelector(".sd-panel"));
    document.addEventListener("click", function (e) { if (menu.open && !menu.contains(e.target)) menu.open = false; });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); }
    });
  }

  /* ---------- product of the week: box at the top of the ☰ panel, and "this week" on weekly/ ---------- */
  function addWeekBox(panel) {
    fetch(new URL(lang === "en" ? "assets/weekly.json" : "assets/weekly." + lang + ".json", base).href)
      .then(function (r) { return r.json(); })
      .then(function (data) {
        var w = currentWeek(data.weeks, todayISO());
        if (!w || !panel) return;
        var a = document.createElement("a");
        a.className = "sd-week";
        a.href = new URL(w.u, base).href;
        var soon = w.s > todayISO();
        a.innerHTML = '<span aria-hidden="true">' + esc(w.i) + '</span><span><small>' + esc(soon ? data.soon : data.label) + "</small><b>" + esc(w.t) +
          "</b>" + (soon ? "<small>" + esc(data.from.replace("{date}", w.d)) + "</small>" : "") + "</span>";
        panel.insertBefore(a, panel.firstChild);
      })
      .catch(function () { /* the box is an extra */ });
  }
  function weeklyPage() { // runs before the side column is built, so hidden future weeks stay out of "On this page"
    var box = document.getElementById("wk-now");
    if (!box) return;
    var arts = [].slice.call(document.querySelectorAll("article.wk[data-start]"));
    var today = todayISO();
    var w = currentWeek(arts.map(function (el) { return { s: el.getAttribute("data-start"), el: el }; }), today);
    if (!w) return;
    // weeks that haven't started yet stay hidden (they are all in the HTML for readers without JS),
    // except one a link points straight at
    var target = location.hash.slice(1);
    try { target = decodeURIComponent(target); } catch (e) { /* malformed hash: keep it as it is */ }
    target = target.replace(/-title$/, "");
    arts.forEach(function (el) { if (el !== w.el && el.id !== target && el.getAttribute("data-start") > today) el.hidden = true; });
    box.href = "#" + w.el.id;
    box.querySelector(".ico").textContent = (w.el.querySelector("h2 [aria-hidden]") || {}).textContent || "";
    var h2 = w.el.querySelector("h2").cloneNode(true), ic = h2.querySelector("[aria-hidden]");
    if (ic) ic.remove();
    var title = h2.textContent.trim();
    if (w.s > today) { // not started yet: "Coming soon" instead of "This week", with the start date
      box.querySelector(".k").textContent = box.getAttribute("data-soon");
      box.querySelector(".go").textContent = box.getAttribute("data-from").replace("{date}", w.el.querySelector(".wk-date").getAttribute("data-date"));
    }
    box.querySelector("b").textContent = title;
    box.hidden = false;
  }

  function wireBox(data, input, list, status) {
    if (!input || !list || !status) return;
    var box = input.parentNode;
    function render() {
      var query = input.value.trim();
      var hits = match(data.pages, query, 8);
      list.innerHTML = hits.map(function (p) {
        return '<li><a href="' + esc(href(p)) + '"><span class="sd-r-t">' + esc(p.t) + '</span><span class="sd-r-g">' +
          esc(p.g) + "</span></a></li>";
      }).join("") || (query ? '<li class="sd-none">' + esc(T.noMatch) + '</li>' : "");
      list.hidden = !query;
      status.textContent = !query ? "" : hits.length
        ? (hits.length === 1 ? T.showing1 : T.showingN.replace("{n}", hits.length))
        : T.none;
    }
    input.addEventListener("input", render);
    input.addEventListener("keydown", function (e) {
      if (e.key === "Enter") { var a = list.querySelector("a"); if (a) { e.preventDefault(); location.href = a.href; } }
      if (e.key === "Escape") { input.value = ""; render(); }
    });
    document.addEventListener("click", function (e) {
      if (!box.contains(e.target)) list.hidden = true;
    });
    input.addEventListener("focus", render);
  }
  function wireSearch(data) {
    wireBox(data, document.getElementById("sd-search"), document.getElementById("sd-results"), document.getElementById("sd-search-status"));
    wireBox(data, document.getElementById("sd-q"), document.getElementById("sd-q-results"), document.getElementById("sd-q-status"));
  }

  fetch(new URL(lang === "en" ? "assets/search-index.json" : "assets/search-index." + lang + ".json", base).href)
    .then(function (r) { return r.json(); })
    .then(function (data) { buildMenu(data); wireSearch(data); fillRelated(data, side); })
    .catch(function () { /* menu and search are extras; the page works without them */ });
})();
