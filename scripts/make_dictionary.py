#!/usr/bin/env python3
"""Build the Factory Dictionary (dictionary/*.html, plus fr/ and ar/ twins).

Usage:
  python scripts/make_dictionary.py pages      # writes dictionary/*.html in every available language
  python scripts/make_dictionary.py check      # checks the data and translations without writing

Content lives in scripts/dictionary_data.py (English) and scripts/i18n/<lang>/dictionary.py (French, Arabic).
After building, run python scripts/make_search_index.py, then python scripts/check_site.py.
"""
from __future__ import annotations

import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dictionary_data import BY_SLUG, CHART_SOURCES, FAMILIES, HEAT_CHART, TERMS  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://zazakariakarfr13-coder.github.io/supermarket-decoder"
LANGS = ("en", "fr", "ar")
PREFIX = {"en": "", "fr": "fr/", "ar": "ar/"}
GUIDE = ("https://zakarfr.gumroad.com/l/supermarket-decoder?utm_source=github_pages&utm_medium=dictionary_page"
         "&utm_campaign=supermarket_decoder&utm_content={slug}")
TEXT_FIELDS = ["term", "short", "what", "why", "changes", "where"]
FREE_FIELDS = ["label"]  # words printed on packs, written for local labels, not number-guarded
E = html.escape

STYLE = """
.dt-tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:18px 0 6px}
.dt-chip{font:inherit;font-size:14px;font-weight:800;border:2px solid var(--line,#E2DCCF);background:var(--paper,#FFFDF8);color:var(--ink,#13321F);border-radius:999px;padding:6px 14px;cursor:pointer}
.dt-chip[aria-pressed="true"]{background:var(--ink,#13321F);border-color:var(--ink,#13321F);color:#fff}
.dt-find{flex:1 1 220px;min-width:0;font:inherit;font-size:16px;padding:9px 14px;border-radius:999px;border:2px solid var(--line,#E2DCCF);background:var(--paper,#FFFDF8);color:var(--ink,#13321F)}
.dt-find:focus{outline:none;border-color:var(--accent,#D9481C)}
.dt-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin:16px 0 26px}
.dt{display:flex;flex-direction:column;gap:4px;background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:14px;padding:14px 16px;text-decoration:none;color:inherit;transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease}
.dt:hover,.dt:focus-visible{transform:translateY(-3px);box-shadow:0 10px 24px rgba(19,50,31,.12);border-color:var(--ink,#13321F)}
.dt .f{font-size:11px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:var(--accent,#D9481C)}
.dt b{font-size:18px;line-height:1.25}
.dt .d{font-size:14.5px;line-height:1.45;color:var(--muted,#5A7363)}
.dt[hidden],.tod[hidden],.dt-tools[hidden]{display:none}
.dt-none{color:var(--muted,#5A7363)}
.tod{display:flex;gap:16px;align-items:flex-start;background:var(--ink,#13321F);color:#F4EFE4;border-radius:16px;padding:18px 20px;margin:22px 0}
.tod .k{font-size:11px;font-weight:900;letter-spacing:.15em;text-transform:uppercase;color:var(--gold,#F2B51C)}
.tod b{display:block;font-size:22px;line-height:1.2;margin:4px 0 6px;color:#fff}
.tod p{margin:0 0 8px;color:#CFE0D4}
.tod a{color:var(--gold,#F2B51C);font-weight:800}
.tod .ico{font-size:34px;line-height:1}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:22px 0}
.fact{background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:12px;padding:12px 14px}
.fact b{display:block;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted,#5A7363);margin-bottom:4px}
.names{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0}
.names li{background:#fff;border:1px solid var(--line,#E2DCCF);border-radius:999px;padding:5px 12px;font-size:14px;font-weight:600;margin:0}
.src{font-size:14.5px}.src li{margin:6px 0}
.heat{margin:18px 0;background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:14px;padding:14px 16px}
.hc{position:relative;display:grid;gap:10px}
.hc-row{display:grid;grid-template-columns:minmax(110px,32%) 1fr;grid-template-areas:"l t" ". v";column-gap:12px;row-gap:2px;align-items:center}
.hc-l{grid-area:l;font-size:14px;font-weight:700;line-height:1.25}
.hc-track{grid-area:t;height:22px;background:#F4EFE4;border-radius:6px;overflow:hidden}
.hc-bar{display:block;height:100%;background:var(--gold,#F2B51C);border-radius:6px}
.hc-bar.hot{background:var(--accent,#D9481C)}
.hc-v{grid-area:v;font-size:13px;font-weight:800;color:var(--ink,#13321F)}
[dir="rtl"] .hc-v{text-align:end}
.heat figcaption{font-size:13.5px;color:var(--muted,#5A7363);margin-top:6px}
.hc-src-h{display:block;margin-top:8px;font-weight:800;color:var(--ink,#13321F)}
.hc-src{font-size:13px;margin:4px 0 0;padding-inline-start:20px}
.pill{display:inline-block;background:var(--accent,#D9481C);color:#fff !important;text-decoration:none;font-weight:800;padding:12px 20px;border-radius:999px}
.pill.ghost{background:transparent;color:var(--ink,#13321F) !important;border:2px solid var(--line,#E2DCCF)}
.cta-row{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 4px}
.appears{font-weight:700}
.vote{background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:16px;padding:14px 18px;margin:22px 0}
.vote h2{margin-top:0}
.sd-sr-only{position:absolute !important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.seen{display:flex;flex-wrap:wrap;gap:12px 16px;align-items:center;background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:14px;padding:14px 16px;margin:12px 0 22px}
.seen p{margin:0;flex:1 1 220px}
@media (prefers-reduced-motion:reduce){.dt{transition:none}.dt:hover,.dt:focus-visible{transform:none}}
"""

UI = {
    "en": {
        "header": "Supermarket Decoder · Read · Decode · Swap",
        "foot": "© 2026 Zakaria Froud · <a href=\"../about.html\">About</a> · <a href=\"../sources.html\">Sources and method</a> · Educational content only, not medical or personalised nutrition advice.",
        "fam": {"heat": "Heat treatments", "structure": "Texture and structure", "drying": "Drying and concentrating",
                "living": "Living processes", "packaging": "Preserving and packaging", "measures": "Measures and dates"},
        "fam1": {"heat": "Heat treatment", "structure": "Texture and structure", "drying": "Drying",
                 "living": "Living process", "packaging": "Preserving and packaging", "measures": "Measure"},
        "title": "{term}: what it means in food processing",
        "kicker": "Factory Dictionary · {fam}",
        "what_h": "How it works", "why_h": "Why factories do it", "changes_h": "What it changes in the food",
        "where_h": "Where you meet it", "label_h": "Words you may see on the pack",
        "appears": "See it step by step in How It's Made:", "seen_h": "Seen in the factory", "seen_text": "A short video shows this process step by step.",
        "seen_link": "Watch the video", "new_tab": "(opens in a new tab)",
        "related_h": "Related terms", "sources_h": "Sources",
        "sources_note": "Definitions and numbers on this page come from these sources. Rules differ between countries; check your local food authority.",
        "back": "← All factory terms", "decoder": "Ingredient Decoder",
        "guide": "<strong>Now read the label.</strong> The Supermarket Decoder guide is a 53-page illustrated ebook (PDF) with a 30-second label method. <a href=\"{guide}\" target=\"_blank\" rel=\"noopener\">See it on Gumroad ($9)</a>.",
        "idx_title": "Factory Dictionary: food-processing words explained",
        "idx_desc": "Plain-language definitions of food-processing words: pasteurisation, UHT, homogenisation, extrusion, spray-drying, fermentation, water activity and more.",
        "idx_kicker": "Factory Dictionary",
        "idx_h1": "The Factory Dictionary",
        "idx_lead": "What really happens between the farm and the shelf, one word at a time. Short, sourced definitions of the processes printed, or hidden, behind your food.",
        "tod": "Term of the day", "tod_more": "Read more →",
        "all": "All", "find": "Filter terms", "find_ph": "Type a word, e.g. UHT", "none": "No term matches. Try a shorter word.",
        "idx_more": "<strong>Looking for an additive code like E471?</strong> See the <a href=\"../additives/\">E-number pages</a>, or paste a whole ingredient list into the free <a href=\"../decoder/\">Ingredient Decoder</a>.",
        "idx_note": "This dictionary explains processes; it doesn't rate foods as good or bad. Rules and limits differ between countries.",
        "idx_back": "← All free resources",
        "chart_title": "Heat treatments compared (temperature)",
        "chart_cap": "Minimum temperature and holding time. In general, the hotter the treatment, the shorter the hold. Pasteurisation figures come from US rules, UHT from UK rules.",
        "chart_src": "Chart sources", "deg": "°C",
        "vat": "Batch pasteurisation", "htst": "HTST pasteurisation", "up": "Ultra-pasteurised (US)", "uht": "UHT",
        "t_vat": "30 min", "t_htst": "15 s", "t_up": "2 s", "t_uht": "1 s",
        "ld_set": "Supermarket Decoder Factory Dictionary",
    },
    "fr": {
        "header": "Supermarket Decoder · Lire · Décoder · Remplacer",
        "foot": "© 2026 Zakaria Froud · <a href=\"../about.html\">À propos</a> · <a href=\"../sources.html\">Sources et méthode</a> · Contenu éducatif, pas un avis médical ni nutritionnel personnalisé.",
        "fam": {"heat": "Traitements thermiques", "structure": "Texture et structure", "drying": "Séchage et concentration",
                "living": "Procédés vivants", "packaging": "Conservation et emballage", "measures": "Mesures et dates"},
        "fam1": {"heat": "Traitement thermique", "structure": "Texture et structure", "drying": "Séchage",
                 "living": "Procédé vivant", "packaging": "Conservation et emballage", "measures": "Mesure"},
        "title": "{term} : ce que ça veut dire dans l’industrie alimentaire",
        "kicker": "Dictionnaire de l’usine · {fam}",
        "what_h": "Comment ça marche", "why_h": "Pourquoi les usines le font", "changes_h": "Ce que ça change dans l’aliment",
        "where_h": "Où vous le rencontrez", "label_h": "Mots que vous pouvez voir sur l’emballage",
        "appears": "Voir les étapes dans « Comment c’est fait » :", "seen_h": "Vu à l’usine", "seen_text": "Une courte vidéo montre ce procédé étape par étape.",
        "seen_link": "Voir la vidéo", "new_tab": "(s’ouvre dans un nouvel onglet)",
        "related_h": "Termes proches", "sources_h": "Sources",
        "sources_note": "Les définitions et les chiffres de cette page viennent de ces sources (en anglais). Les règles varient selon les pays : vérifiez auprès de votre autorité alimentaire.",
        "back": "← Tous les termes de l’usine", "decoder": "Décodeur d’ingrédients",
        "guide": "<strong>Passez maintenant à l’étiquette.</strong> Le guide Supermarket Decoder est un ebook illustré de 53 pages (PDF, en anglais) avec une méthode pour lire une étiquette en 30 secondes. <a href=\"{guide}\" target=\"_blank\" rel=\"noopener\">Le voir sur Gumroad (9 $)</a>.",
        "idx_title": "Dictionnaire de l’usine : les mots de la transformation alimentaire expliqués",
        "idx_desc": "Des définitions simples des mots de la transformation alimentaire : pasteurisation, UHT, homogénéisation, extrusion, fermentation, activité de l’eau…",
        "idx_kicker": "Dictionnaire de l’usine",
        "idx_h1": "Le Dictionnaire de l’usine",
        "idx_lead": "Ce qui se passe vraiment entre la ferme et le rayon, un mot à la fois. Des définitions courtes et sourcées des procédés écrits, ou cachés, derrière vos aliments.",
        "tod": "Le terme du jour", "tod_more": "Lire la suite →",
        "all": "Tous", "find": "Filtrer les termes", "find_ph": "Tapez un mot, ex. UHT", "none": "Aucun terme ne correspond. Essayez un mot plus court.",
        "idx_more": "<strong>Vous cherchez un code d’additif comme E471 ?</strong> Consultez les <a href=\"../additives/\">fiches additifs</a>, ou collez une liste d’ingrédients entière dans le <a href=\"../decoder/\">Décodeur d’ingrédients</a> gratuit.",
        "idx_note": "Ce dictionnaire explique des procédés ; il ne classe pas les aliments en bons ou mauvais. Les règles et les limites varient selon les pays.",
        "idx_back": "← Toutes les ressources gratuites",
        "chart_title": "Les traitements thermiques comparés (température)",
        "chart_cap": "Température minimale et temps de maintien. En général, plus le traitement est chaud, plus le maintien est court. Pasteurisation selon les règles américaines ; UHT selon les règles britanniques.",
        "chart_src": "Sources du graphique (en anglais)", "deg": "°C",
        "vat": "Pasteurisation en cuve", "htst": "Pasteurisation HTST", "up": "Ultra-pasteurisé (États-Unis)", "uht": "UHT",
        "t_vat": "30 min", "t_htst": "15 s", "t_up": "2 s", "t_uht": "1 s",
        "ld_set": "Dictionnaire de l’usine Supermarket Decoder",
    },
    "ar": {
        "header": "Supermarket Decoder · اقرأ · فكّك · استبدل",
        "foot": "© 2026 Zakaria Froud · <a href=\"../about.html\">من نحن</a> · <a href=\"../sources.html\">المصادر والمنهج</a> · محتوى تعليمي، وليس نصيحة طبية أو غذائية شخصية.",
        "fam": {"heat": "المعالجات الحرارية", "structure": "القوام والبنية", "drying": "التجفيف والتركيز",
                "living": "عمليات حيّة", "packaging": "الحفظ والتعبئة", "measures": "مقاييس وتواريخ"},
        "fam1": {"heat": "معالجة حرارية", "structure": "القوام والبنية", "drying": "تجفيف",
                 "living": "عملية حيّة", "packaging": "الحفظ والتعبئة", "measures": "مقياس"},
        "title": "{term}: ماذا يعني في تصنيع الغذاء",
        "kicker": "قاموس المصنع · {fam}",
        "what_h": "كيف تعمل", "why_h": "لماذا تقوم بها المصانع", "changes_h": "ماذا تغيّر في الطعام",
        "where_h": "أين تصادفها", "label_h": "كلمات قد تراها على العبوة",
        "appears": "شاهد الخطوات في «كيف يُصنع»:", "seen_h": "من داخل المصنع", "seen_text": "فيديو قصير يعرض هذه العملية خطوة بخطوة.",
        "seen_link": "شاهد الفيديو", "new_tab": "(يُفتح في علامة تبويب جديدة)",
        "related_h": "مصطلحات ذات صلة", "sources_h": "المصادر",
        "sources_note": "التعاريف والأرقام في هذه الصفحة مأخوذة من هذه المصادر (بالإنجليزية). تختلف القواعد من بلد إلى آخر، فراجع هيئة سلامة الغذاء المحلية.",
        "back": "→ كل مصطلحات المصنع", "decoder": "مفكّك المكوّنات",
        "guide": "<strong>والآن اقرأ الملصق.</strong> دليل Supermarket Decoder كتاب إلكتروني مصوّر من 53 صفحة (PDF، بالإنجليزية) فيه طريقة لقراءة الملصق في 30 ثانية. <a href=\"{guide}\" target=\"_blank\" rel=\"noopener\">اطّلع عليه في Gumroad (9 $)</a>.",
        "idx_title": "قاموس المصنع: كلمات تصنيع الغذاء بشرح مبسّط",
        "idx_desc": "تعاريف بلغة بسيطة للكلمات التي تقف وراء تصنيع الغذاء: البسترة، وUHT، والتجانس، والبثق، والتجفيف بالرذاذ، والتخمير، والنشاط المائي، والبريكس وغيرها.",
        "idx_kicker": "قاموس المصنع",
        "idx_h1": "قاموس المصنع",
        "idx_lead": "ما يحدث فعلًا بين المزرعة والرفّ، كلمة كلمة. تعاريف قصيرة وموثّقة للعمليات المكتوبة، أو المخفية، خلف طعامك.",
        "tod": "مصطلح اليوم", "tod_more": "اقرأ المزيد ←",
        "all": "الكل", "find": "تصفية المصطلحات", "find_ph": "اكتب كلمة، مثل UHT", "none": "لا يوجد مصطلح مطابق. جرّب كلمة أقصر.",
        "idx_more": "<strong>تبحث عن رمز إضافة مثل E471؟</strong> راجع <a href=\"../additives/\">صفحات الإضافات</a>، أو الصق قائمة مكوّنات كاملة في <a href=\"../decoder/\">مفكّك المكوّنات</a> المجاني.",
        "idx_note": "يشرح هذا القاموس العمليات، ولا يصنّف الأطعمة إلى جيدة أو سيئة. تختلف القواعد والحدود من بلد إلى آخر.",
        "idx_back": "→ كل الموارد المجانية",
        "chart_title": "مقارنة المعالجات الحرارية (درجة الحرارة)",
        "chart_cap": "أدنى درجة حرارة ومدة الإبقاء. وبوجه عام، كلما ارتفعت الحرارة قصرت مدة الإبقاء. أرقام البسترة من القواعد الأمريكية، وأرقام UHT من القواعد البريطانية.",
        "chart_src": "مصادر الرسم البياني (بالإنجليزية)", "deg": "°م",
        "vat": "بسترة في حوض", "htst": "بسترة HTST", "up": "فائق البسترة (الولايات المتحدة)", "uht": "UHT",
        "t_vat": "30 دقيقة", "t_htst": "15 ثانية", "t_up": "2 ثانية", "t_uht": "1 ثانية",
        "ld_set": "قاموس المصنع من Supermarket Decoder",
    },
}

ICON = {"heat": "🔥", "structure": "🧱", "drying": "💨", "living": "🦠", "packaging": "📦", "measures": "📏"}


def localized(lang: str, overlay: dict | None = None) -> list[dict]:
    """The terms in `lang`: English entries with text fields from scripts/i18n/<lang>/dictionary.py."""
    if lang == "en":
        return TERMS
    if overlay is None:
        import importlib
        overlay = importlib.import_module(f"i18n.{lang}.dictionary").TR
    from i18n import guard
    unknown = set(overlay) - set(BY_SLUG)
    if unknown:
        raise ValueError(f"{lang}: unknown dictionary slugs {sorted(unknown)}")
    out = []
    for t in TERMS:
        tr = overlay.get(t["slug"])
        if tr is None:
            raise ValueError(f"{lang}/{t['slug']}: missing translation")
        b = dict(t)
        for f in TEXT_FIELDS:
            where = f"{lang}/{t['slug']}.{f}"
            if f not in tr:
                raise ValueError(f"{where}: missing")
            (guard.same_list if isinstance(t[f], list) else guard.same)(where, t[f], tr[f])
            b[f] = tr[f]
        for f in FREE_FIELDS:
            if not tr.get(f):
                raise ValueError(f"{lang}/{t['slug']}.{f}: missing")
            b[f] = tr[f]
        out.append(b)
    return out


def available_langs() -> list[str]:
    import importlib.util
    return ["en"] + [l for l in ("fr", "ar") if importlib.util.find_spec(f"i18n.{l}.dictionary")]


def _utm(slug: str, lang: str) -> str:
    return slug if lang == "en" else f"{slug}-{lang}"


def _desc(text: str) -> str:
    return text if len(text) <= 158 else text[:155].rsplit(" ", 1)[0] + "…"


def head(title: str, desc: str, path: str, lang: str, og_type: str = "article", extra: str = "", style: str | None = None) -> str:
    url = f"{SITE}/{PREFIX[lang]}{path}"
    up = "../" if lang == "en" else "../../"
    html_tag = {"en": '<html lang="en">', "fr": '<html lang="fr">', "ar": '<html lang="ar" dir="rtl">'}[lang]
    return f"""<!doctype html>
{html_tag}<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(title)} | Supermarket Decoder</title>
  <meta name="description" content="{E(desc)}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Supermarket Decoder">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{E(title)}">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:image" content="{SITE}/assets/share/articles.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Supermarket Decoder: {E(title)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{SITE}/assets/share/articles.png">
  <meta name="theme-color" content="#13321F">
  <link rel="stylesheet" href="{up}assets/site.css">
  <style>{STYLE if style is None else style}</style>{extra}
</head><body class="with-side"><header><a href="../index.html">{UI[lang]['header']}</a></header><main>"""


def foot(lang: str, script: str = "") -> str:
    up = "../" if lang == "en" else "../../"
    return f"""</main><footer>{UI[lang]['foot']}</footer>{script}<script defer src="{up}assets/nav.js"></script></body></html>
"""


def heat_chart(lang: str) -> str:
    """Bar chart of minimum temperatures on a 0–150 °C scale, in HTML so text stays readable on phones and in RTL."""
    T = UI[lang]
    rows = []
    for key, temp, tkey in sorted(HEAT_CHART, key=lambda r: r[1]):
        hot = " hot" if temp >= 100 else ""
        rows.append(f'<div class="hc-row"><span class="hc-l">{E(T[key])}</span><span class="hc-track">'
                    f'<span class="hc-bar{hot}" style="width:{temp / 150 * 100:.1f}%"></span></span>'
                    f'<span class="hc-v" dir="ltr">{temp} {T["deg"]} · <bdi>{E(T[tkey])}</bdi></span></div>')
    return (f'<figure class="heat" role="group" aria-label="{E(T["chart_title"])}"><div class="hc">' + "".join(rows)
            + f'</div><figcaption>{E(T["chart_cap"])}<span class="hc-src-h">{E(T["chart_src"])}</span><ol class="src hc-src">'
            + "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a></li>' for n, u in CHART_SOURCES)
            + '</ol></figcaption></figure>')


def card(t: dict, lang: str, href: str, reveal: bool = True) -> str:
    T = UI[lang]
    cls = "dt sd-reveal" if reveal else "dt"
    return (f'<a class="{cls}" data-fam="{t["family"]}" href="{href}"><span class="f">{ICON[t["family"]]} {E(T["fam1"][t["family"]])}</span>'
            f'<b>{E(t["term"])}</b><span class="d">{E(t["short"])}</span></a>')


def _vote(lang: str, vote_url: str | None) -> str:
    import make_play  # imported here: make_play imports this module
    return make_play.vote_block(lang, vote_url)


def appears_in(slug: str, lang: str = "en") -> list[tuple[str, str]]:
    """How It's Made pages whose steps use this term: [(product name in `lang`, relative link)]."""
    import importlib.util
    import make_howitsmade as mh  # imported here: make_howitsmade imports this module
    if lang != "en" and not importlib.util.find_spec(f"i18n.{lang}.howitsmade"):
        lang = "en"
    return [(p["product"], f"../how-its-made/{p['slug']}.html") for p in mh.localized(lang)
            if any(slug in s.get("terms", []) for s in p["steps"])]


def term_page(t: dict, lang: str = "en", items: dict | None = None, vote_url: str | None = None) -> str:
    T = UI[lang]
    items = items or BY_SLUG
    slug = t["slug"]
    title = T["title"].format(term=t["term"])
    ld = {"@context": "https://schema.org", "@type": "DefinedTerm", "name": t["term"], "description": t["short"],
          "inDefinedTermSet": {"@type": "DefinedTermSet", "name": T["ld_set"], "url": f"{SITE}/{PREFIX[lang]}dictionary/"},
          "url": f"{SITE}/{PREFIX[lang]}dictionary/{slug}.html"}
    extra = f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    where = "".join(f"<li>{E(w)}</li>" for w in t["where"])
    appears = "".join(f'\n<p class="appears">{E(T["appears"])} ' + " · ".join(
        f'<a href="{E(u)}">{E(n)}</a>' for n, u in links) + "</p>" for links in [appears_in(t["slug"], lang)] if links)
    label = "".join(f"<li>{E(w)}</li>" for w in t["label"])
    related = "".join(card(items[r], lang, f"{r}.html", reveal=False) for r in t["related"])
    sources = "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a></li>' for n, u in t["sources"])
    chart = heat_chart(lang) if t["family"] == "heat" else ""
    seen = ""
    if t.get("episode"):  # a plain link to the reel: no third-party embed script
        seen = (f'<h2>{T["seen_h"]}</h2>\n<div class="seen"><p>{T["seen_text"]}</p>'
                f'<a class="pill" href="{E(t["episode"])}" target="_blank" rel="noopener">{T["seen_link"]}'
                f' <span class="sd-sr-only">{T["new_tab"]}</span></a></div>\n')
    return head(title, _desc(t["short"] + " " + t["why"]), f"dictionary/{slug}.html", lang, extra=extra) + f"""
<div class="kicker">{E(T['kicker'].format(fam=T['fam1'][t['family']]))}</div>
<h1>{E(t['term'])}</h1>
<p class="lead">{E(t['short'])}</p>
<h2>{T['what_h']}</h2>
<p>{E(t['what'])}</p>
{chart}
<h2>{T['why_h']}</h2>
<p>{E(t['why'])}</p>
<h2>{T['changes_h']}</h2>
<p>{E(t['changes'])}</p>
<h2>{T['where_h']}</h2>
<ul>{where}</ul>{appears}
<h2>{T['label_h']}</h2>
<ul class="names">{label}</ul>
{seen}<h2>{T['related_h']}</h2>
<div class="dt-grid">{related}</div>
<h2>{T['sources_h']}</h2>
<p class="note">{T['sources_note']}</p>
<ol class="src">{sources}</ol>
{_vote(lang, vote_url)}<div class="note" style="margin-top:22px">{T['guide'].format(guide=E(GUIDE.format(slug=_utm(slug, lang))))}</div>
<p><a class="back" href="index.html">{T['back']}</a> · <a class="back" href="../decoder/">{T['decoder']}</a></p>
""" + foot(lang)


INDEX_JS = """<script>
(function () {
  var grid = document.getElementById("dt-grid"); if (!grid) return;
  var cards = [].slice.call(grid.querySelectorAll(".dt")), chips = [].slice.call(document.querySelectorAll(".dt-chip"));
  var find = document.getElementById("dt-find"), none = document.getElementById("dt-none"), fam = "all";
  function norm(s) { return String(s).toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f\\u064b-\\u0652]/g, ""); }
  function apply() {
    var q = norm(find ? find.value.trim() : ""), shown = 0;
    cards.forEach(function (c) {
      var ok = (fam === "all" || c.getAttribute("data-fam") === fam) && (!q || norm(c.textContent).indexOf(q) >= 0);
      c.hidden = !ok; if (ok) shown++;
    });
    if (none) none.hidden = shown > 0;
  }
  chips.forEach(function (b) {
    b.addEventListener("click", function () {
      fam = b.getAttribute("data-fam");
      chips.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      apply();
    });
  });
  if (find) find.addEventListener("input", apply);
  document.getElementById("dt-tools").hidden = false;
  // Term of the day: the same card for every visitor on a given day.
  var box = document.getElementById("tod");
  if (box && cards.length) {
    var day = Math.floor(Date.now() / 86400000), c = cards[day % cards.length];
    box.querySelector("[data-tod=t]").textContent = c.querySelector("b").textContent;
    box.querySelector("[data-tod=d]").textContent = c.querySelector(".d").textContent;
    box.querySelector("[data-tod=a]").href = c.href;
    box.hidden = false;
  }
})();
</script>"""


def index_page(lang: str = "en", items: list | None = None) -> str:
    T = UI[lang]
    items = items or TERMS
    chips = f'<button type="button" class="dt-chip" data-fam="all" aria-pressed="true">{T["all"]}</button>' + "".join(
        f'<button type="button" class="dt-chip" data-fam="{f}" aria-pressed="false">{ICON[f]} {E(T["fam"][f])}</button>' for f in FAMILIES)
    cards = "".join(card(t, lang, f'{t["slug"]}.html') for f in FAMILIES for t in items if t["family"] == f)
    ld = {"@context": "https://schema.org", "@type": "DefinedTermSet", "name": T["ld_set"], "url": f"{SITE}/{PREFIX[lang]}dictionary/",
          "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t["term"], "url": f"{SITE}/{PREFIX[lang]}dictionary/{t['slug']}.html"} for t in items]}
    extra = f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return head(T["idx_title"], T["idx_desc"], "dictionary/", lang, og_type="website", extra=extra) + f"""
<div class="kicker">{T['idx_kicker']}</div>
<h1>{T['idx_h1']}</h1>
<p class="lead">{T['idx_lead']}</p>
<div class="tod" id="tod" hidden><div class="ico" aria-hidden="true">🏭</div><div><div class="k">{T['tod']}</div><b data-tod="t"></b><p data-tod="d"></p><a data-tod="a" href="index.html">{T['tod_more']}</a></div></div>
<div class="dt-tools" id="dt-tools" hidden><label class="sd-sr-only" for="dt-find">{T['find']}</label><input class="dt-find" id="dt-find" type="search" placeholder="{E(T['find_ph'])}" autocomplete="off">{chips}</div>
<div class="dt-grid" id="dt-grid">{cards}</div>
<p class="dt-none" id="dt-none" hidden>{T['none']}</p>
<h2>{T['chart_title']}</h2>
{heat_chart(lang)}
<div class="panel"><p>{T['idx_more']}</p></div>
<div class="note">{T['idx_note']}</div>
<p><a class="back" href="../free-resources/">{T['idx_back']}</a></p>
""" + foot(lang, INDEX_JS)


def check_term(t: dict) -> None:
    slug = t["slug"]
    if t["family"] not in FAMILIES:
        raise ValueError(f"{slug}.family: unknown {t['family']!r}")
    if not set(t["related"]) <= set(BY_SLUG) or slug in t["related"]:
        raise ValueError(f"{slug}.related: bad slugs {t['related']}")
    if not t["sources"] or not all(u.startswith("https://") for _, u in t["sources"]):
        raise ValueError(f"{slug}.sources: need at least one https source")
    if t.get("episode", "") and not t["episode"].startswith("https://"):
        raise ValueError(f"{slug}.episode: must be empty or an https link")


def check() -> None:
    for t in TERMS:
        check_term(t)
    for lang in ("en", "fr", "ar"):
        assert set(UI[lang]) == set(UI["en"]), lang
        assert set(UI[lang]["fam"]) == set(FAMILIES) == set(UI[lang]["fam1"]), lang
    for lang in available_langs():
        localized(lang)


def build_pages() -> None:
    import i18n_pages
    check()
    written = 0
    for lang in available_langs():
        items = localized(lang)
        by = {t["slug"]: t for t in items}
        out = ROOT / PREFIX[lang] / "dictionary"
        out.mkdir(parents=True, exist_ok=True)
        for t in items:
            (out / f"{t['slug']}.html").write_text(term_page(t, lang, by), encoding="utf-8", newline="\n")
        (out / "index.html").write_text(index_page(lang, items), encoding="utf-8", newline="\n")
        written += len(items) + 1
    i18n_pages.main([])
    print(f"wrote {written} dictionary pages ({', '.join(available_langs())})")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "pages":
        build_pages()
    elif len(sys.argv) >= 2 and sys.argv[1] == "check":
        check()
        print(f"ok: {len(TERMS)} terms, languages {available_langs()}")
    else:
        sys.exit(__doc__)
