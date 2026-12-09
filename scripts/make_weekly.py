#!/usr/bin/env python3
"""Build Product of the week: weekly/index.html (+ fr/, ar/) and assets/weekly{,.fr,.ar}.json for the ☰ menu.

Usage:
  python scripts/make_weekly.py pages      # writes the pages and the menu JSON in every available language
  python scripts/make_weekly.py check      # checks the data and translations without writing

Content: scripts/weekly_data.py (English) and scripts/i18n/<lang>/weekly.py. The page lists every week, newest
first; assets/nav.js picks "this week" in the browser from today's date (no rebuild needed each Monday).
"""
from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_dictionary as md  # noqa: E402
from weekly_data import BY_SLUG, WEEKS  # noqa: E402

ROOT = md.ROOT
PREFIX = md.PREFIX
E = md.E
GUIDE = ("https://zakarfr.gumroad.com/l/supermarket-decoder?utm_source=github_pages&utm_medium=weekly_page"
         "&utm_campaign=supermarket_decoder&utm_content={slug}")
JSON_FILE = {"en": "assets/weekly.json", "fr": "assets/weekly.fr.json", "ar": "assets/weekly.ar.json"}
MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
    "ar": ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"],
}

STYLE = """
.wk-now{display:flex;gap:14px;align-items:center;background:var(--ink,#13321F);color:#F4EFE4;border-radius:16px;padding:16px 20px;margin:20px 0 26px;text-decoration:none}
.wk-now[hidden]{display:none}
.wk-now .ico{font-size:36px;line-height:1}
.wk-now .k{display:block;font-size:11px;font-weight:900;letter-spacing:.15em;text-transform:uppercase;color:var(--gold,#F2B51C)}
.wk-now b{display:block;font-size:21px;line-height:1.25;color:#fff;margin-top:2px}
.wk-now .go{color:var(--gold,#F2B51C);font-weight:800;font-size:14px}
.wk-now:focus-visible{outline:3px solid var(--gold,#F2B51C);outline-offset:3px}
.wk{background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:16px;padding:16px 20px;margin:0 0 18px}
.wk[hidden]{display:none}
.wk h2{margin:2px 0 6px;font-size:22px}
.wk-date{margin:0;font-size:12px;font-weight:900;letter-spacing:.1em;text-transform:uppercase;color:var(--accent,#D9481C)}
.wk-decode{margin:12px 0 4px}
.wk-decode dt{font-weight:800;margin-top:10px}
.wk-decode dt::before{content:"🏷 ";font-weight:400}
.wk-decode dd{margin:2px 0 0;padding-inline-start:22px}
.wk-decode dd a{font-weight:700;white-space:nowrap}
.wk-see{margin:12px 0 0;font-weight:700}
"""

UI = {
    "en": {
        "title": "Product of the week: one everyday food label, decoded",
        "desc": "Each week, one everyday supermarket product and the words on its label, decoded in plain language: UHT milk, sliced bread, bagged salad, canned chickpeas and more.",
        "kicker": "Product of the week", "h1": "Product of the week",
        "lead": "One everyday product a week, and the words on its pack explained. Come back each Monday for a new one; past weeks stay below.",
        "now": "This week", "soon": "Coming soon", "from": "From {date}", "go": "Decode it →",
        "week_of": "Week of {date}", "more": "Read more", "see": "See how it's made, step by step →",
        "note": "These pages explain label words; they don't rate products as good or bad. Labels differ between brands and countries.",
        "guide": md.UI["en"]["guide"], "back": "← All free resources",
    },
    "fr": {
        "title": "Le produit de la semaine : une étiquette courante, décodée",
        "desc": "Chaque semaine, un produit courant du supermarché et les mots de son étiquette, expliqués simplement : lait UHT, pain de mie, salade en sachet et plus.",
        "kicker": "Le produit de la semaine", "h1": "Le produit de la semaine",
        "lead": "Un produit courant par semaine, et les mots de son emballage expliqués. Revenez chaque lundi pour un nouveau ; les semaines passées restent en dessous.",
        "now": "Cette semaine", "soon": "Bientôt", "from": "À partir du {date}", "go": "Le décoder →",
        "week_of": "Semaine du {date}", "more": "En savoir plus", "see": "Voir comment c’est fait, étape par étape →",
        "note": "Ces pages expliquent les mots des étiquettes ; elles ne classent pas les produits en bons ou mauvais. Les étiquettes varient selon les marques et les pays.",
        "guide": md.UI["fr"]["guide"], "back": "← Toutes les ressources gratuites",
    },
    "ar": {
        "title": "منتج الأسبوع: فكّ رموز ملصق غذاء يومي",
        "desc": "كل أسبوع، منتج يومي من المتجر والكلمات المكتوبة على ملصقه بشرح بسيط: حليب UHT، وخبز التوست، والسلطة في أكياس، والحمّص المعلَّب، وغيرها.",
        "kicker": "منتج الأسبوع", "h1": "منتج الأسبوع",
        "lead": "منتج يومي واحد كل أسبوع، مع شرح الكلمات المكتوبة على عبوته. عُد كل يوم اثنين لمنتج جديد؛ وتبقى الأسابيع الماضية في الأسفل.",
        "now": "هذا الأسبوع", "soon": "قريبًا", "from": "ابتداءً من {date}", "go": "فكّك ملصقه ←",
        "week_of": "أسبوع {date}", "more": "اقرأ المزيد", "see": "شاهد كيف يُصنع خطوة بخطوة ←",
        "note": "تشرح هذه الصفحات كلمات الملصقات، ولا تصنّف المنتجات إلى جيدة أو سيئة. تختلف الملصقات من علامة تجارية إلى أخرى ومن بلد إلى آخر.",
        "guide": md.UI["ar"]["guide"], "back": "→ كل الموارد المجانية",
    },
}


def date_text(iso: str, lang: str) -> str:
    d = datetime.date.fromisoformat(iso)
    day = "1er" if lang == "fr" and d.day == 1 else str(d.day)
    return f"{day} {MONTHS[lang][d.month - 1]} {d.year}"


def localized(lang: str, overlay: dict | None = None) -> list[dict]:
    """The weeks in `lang`: English entries with text from scripts/i18n/<lang>/weekly.py."""
    if lang == "en":
        return WEEKS
    if overlay is None:
        import importlib
        overlay = importlib.import_module(f"i18n.{lang}.weekly").TR
    from i18n import guard
    unknown = set(overlay) - set(BY_SLUG)
    if unknown:
        raise ValueError(f"{lang}: unknown weekly slugs {sorted(unknown)}")
    out = []
    for w in WEEKS:
        tr = overlay.get(w["slug"])
        if tr is None:
            raise ValueError(f"{lang}/{w['slug']}: missing translation")
        b = dict(w)
        for f in ("product", "summary"):
            if f not in tr:
                raise ValueError(f"{lang}/{w['slug']}.{f}: missing")
            guard.same(f"{lang}/{w['slug']}.{f}", w[f], tr[f])
            b[f] = tr[f]
        rows = tr.get("decode")
        if not isinstance(rows, list) or len(rows) != len(w["decode"]):
            raise ValueError(f"{lang}/{w['slug']}.decode: {len(rows) if isinstance(rows, list) else 'no'} rows, English has {len(w['decode'])}")
        b["decode"] = []
        for i, ((label, text, link), (tl, tt)) in enumerate(zip(w["decode"], rows)):
            guard.same(f"{lang}/{w['slug']}.decode[{i}].label", label, tl)
            guard.same(f"{lang}/{w['slug']}.decode[{i}].text", text, tt)
            b["decode"].append((tl, tt, link))
        out.append(b)
    return out


def available_langs() -> list[str]:
    import importlib.util
    return ["en"] + [l for l in ("fr", "ar") if importlib.util.find_spec(f"i18n.{l}.weekly")]


def week_html(w: dict, lang: str) -> str:
    T = UI[lang]
    rows = "".join(f'<dt>{E(label)}</dt><dd>{E(text)} <a href="../{link}.html">{T["more"]}</a></dd>' for label, text, link in w["decode"])
    see = f'<p class="wk-see"><a href="../{w["see"]}.html">{T["see"]}</a></p>' if w.get("see") else ""
    return (f'<article class="wk" id="{w["slug"]}" data-start="{w["start"]}">'
            f'<p class="wk-date" data-date="{E(date_text(w["start"], lang))}">{E(T["week_of"].format(date=date_text(w["start"], lang)))}</p>'
            f'<h2 id="{w["slug"]}-title"><span aria-hidden="true">{w["icon"]}</span> {E(w["product"])}</h2><p>{E(w["summary"])}</p>'
            f'<dl class="wk-decode">{rows}</dl>{see}</article>')


def page(lang: str = "en", items: list | None = None) -> str:
    T = UI[lang]
    items = items or localized(lang)
    weeks = "".join(week_html(w, lang) for w in sorted(items, key=lambda w: w["start"], reverse=True))
    utm = "weekly" if lang == "en" else f"weekly-{lang}"
    # The "this week" box is filled by assets/nav.js (currentWeek); its texts travel in data attributes.
    now = (f'<a class="wk-now" id="wk-now" hidden href="#" data-from="{E(T["from"])}" data-soon="{E(T["soon"])}">'
           f'<span class="ico" aria-hidden="true"></span><span><span class="k">{E(T["now"])}</span><b></b>'
           f'<span class="go">{E(T["go"])}</span></span></a>')
    return md.head(T["title"], T["desc"], "weekly/", lang, og_type="website", style=STYLE) + f"""
<div class="kicker">{E(T['kicker'])}</div>
<h1>{E(T['h1'])}</h1>
<p class="lead">{E(T['lead'])}</p>
{now}
{weeks}
<div class="note">{T['note']}</div>
<div class="note" style="margin-top:18px">{T['guide'].format(guide=E(GUIDE.format(slug=utm)))}</div>
<p><a class="back" href="../free-resources/">{T['back']}</a></p>
""" + md.foot(lang)


def menu_json(lang: str) -> str:
    """Small file for the ☰ menu box on every page: the label, and each week's start, title, link and icon."""
    weeks = [{"s": w["start"], "d": date_text(w["start"], lang), "t": w["product"], "u": f"{PREFIX[lang]}weekly/#{w['slug']}", "i": w["icon"]}
             for w in localized(lang)]
    T = UI[lang]
    return json.dumps({"label": T["now"], "soon": T["soon"], "from": T["from"], "weeks": weeks}, ensure_ascii=False, indent=1) + "\n"


def check() -> None:
    for w in WEEKS:
        for link in [link for _, _, link in w["decode"]] + ([w["see"]] if w.get("see") else []):
            if not (ROOT / f"{link}.html").exists():
                raise ValueError(f"{w['slug']}: link {link} has no page")
    for lang in ("fr", "ar"):
        assert set(UI[lang]) == set(UI["en"]), lang
    for lang in available_langs():
        localized(lang)


def build() -> None:
    import i18n_pages
    check()
    for lang in available_langs():
        out = ROOT / PREFIX[lang] / "weekly"
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(lang), encoding="utf-8", newline="\n")
        (ROOT / JSON_FILE[lang]).write_text(menu_json(lang), encoding="utf-8", newline="\n")
    i18n_pages.main([])
    print(f"wrote weekly pages and menu data ({', '.join(available_langs())})")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "pages":
        build()
    elif len(sys.argv) >= 2 and sys.argv[1] == "check":
        check()
        print(f"ok: {len(WEEKS)} weeks, languages {available_langs()}")
    else:
        sys.exit(__doc__)
