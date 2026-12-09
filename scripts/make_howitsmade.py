#!/usr/bin/env python3
"""Build How It's Made (how-its-made/*.html, plus fr/ and ar/ twins).

Usage:
  python scripts/make_howitsmade.py pages      # writes how-its-made/*.html in every available language
  python scripts/make_howitsmade.py check      # checks the data and translations without writing

Content lives in scripts/howitsmade_data.py (English) and scripts/i18n/<lang>/howitsmade.py (French, Arabic).
Dictionary term pages show "Appears in" links computed from the steps, so run make_dictionary.py pages after
this. Then python scripts/make_search_index.py and python scripts/check_site.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_dictionary as md  # noqa: E402
from howitsmade_data import BY_SLUG, LINK, PROCESSES, links, plain  # noqa: E402

ROOT = md.ROOT
PREFIX = md.PREFIX
E = md.E
GUIDE = ("https://zakarfr.gumroad.com/l/supermarket-decoder?utm_source=github_pages&utm_medium=howitsmade_page"
         "&utm_campaign=supermarket_decoder&utm_content={slug}")
TEXT_FIELDS = ["title", "product", "short", "intro"]

STYLE = """
.hm-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin:18px 0 26px}
.hm-card{display:flex;flex-direction:column;gap:6px;background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:14px;padding:16px 18px;text-decoration:none;color:inherit;transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease}
.hm-card:hover,.hm-card:focus-visible{transform:translateY(-3px);box-shadow:0 10px 24px rgba(19,50,31,.12);border-color:var(--ink,#13321F)}
.hm-card .ico{font-size:34px;line-height:1}
.hm-card b{font-size:19px;line-height:1.25}
.hm-card .d{font-size:14.5px;line-height:1.45;color:var(--muted,#5A7363)}
.hm-card .n{font-size:12px;font-weight:900;letter-spacing:.1em;text-transform:uppercase;color:var(--accent,#D9481C)}
.hm-steps{list-style:none;counter-reset:hm;margin:18px 0 26px;padding:0}
.hm-step{position:relative;counter-increment:hm;padding-inline-start:58px;padding-bottom:22px;margin:0}
.hm-step::before{content:counter(hm);position:absolute;inset-inline-start:0;top:0;width:40px;height:40px;border-radius:50%;background:var(--ink,#13321F);color:#fff;display:grid;place-items:center;font-weight:900;font-size:17px}
.hm-step::after{content:"";position:absolute;inset-inline-start:19px;top:44px;bottom:2px;width:2px;background:var(--line,#E2DCCF)}
.hm-step:last-child::after{display:none}
.hm-step h3{margin:7px 0 4px;font-size:19px;line-height:1.3}
.hm-step p{margin:0 0 8px}
.hm-step a.dl,.hm-intro a.dl{color:inherit;font-weight:700;text-decoration:underline;text-decoration-style:dotted;text-decoration-thickness:2px;text-underline-offset:3px}
.hm-step a.dl:hover,.hm-step a.dl:focus-visible,.hm-intro a.dl:hover,.hm-intro a.dl:focus-visible{text-decoration-style:solid;color:var(--accent,#D9481C)}
.hm-label{border-inline-start:4px solid var(--gold,#F2B51C);padding-block:4px;padding-inline:12px 0;font-size:15.5px}
.hm-label b{color:var(--accent,#D9481C)}
.chips{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:6px 0 0}
.chips li{margin:0}
.chips a{display:inline-block;background:#fff;border:1px solid var(--line,#E2DCCF);border-radius:999px;padding:4px 11px;font-size:13.5px;font-weight:700;color:var(--ink,#13321F);text-decoration:none}
.chips a:hover,.chips a:focus-visible{border-color:var(--ink,#13321F);text-decoration:underline}
.chips-k{margin:6px 0 0;font-size:12px;font-weight:800;color:var(--muted,#5A7363)}
.seen{display:flex;flex-wrap:wrap;gap:12px 16px;align-items:center;background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:14px;padding:14px 16px;margin:12px 0 22px}
.seen p{margin:0;flex:1 1 220px}
.pill{display:inline-block;background:var(--accent,#D9481C);color:#fff !important;text-decoration:none;font-weight:800;padding:12px 20px;border-radius:999px}
.src{font-size:14.5px}.src li{margin:6px 0}
@media (prefers-reduced-motion:reduce){.hm-card{transition:none}.hm-card:hover,.hm-card:focus-visible{transform:none}}
"""

UI = {
    "en": {
        "title": "{title}: how it's made, step by step",
        "kicker": "How It's Made",
        "steps_h": "The steps", "terms_k": "Factory words:", "label_k": "On the label:",
        "variants_h": "Other versions", "seen_h": "Seen in the factory",
        "seen_text": "A short video shows this process.", "seen_link": "Watch the video", "new_tab": "(opens in a new tab)",
        "sources_h": "Sources",
        "sources_note": "The steps and numbers on this page come from these sources. Factories differ, and rules differ between countries.",
        "back": "← All products", "dict": "Factory Dictionary",
        "guide": md.UI["en"]["guide"],
        "idx_title": "How It's Made: how supermarket foods are made, step by step",
        "idx_desc": "Step-by-step guides to how everyday foods are made: milk, butter, yogurt, wheat flour and instant coffee, with each step linked to the Factory Dictionary.",
        "idx_h1": "How It's Made",
        "idx_lead": "Follow a product from the farm or field to the shelf. Each step is short, sourced and linked to the factory words it uses.",
        "steps_n": "{n} steps",
        "idx_note": "These pages explain processes; they don't rate foods as good or bad. Factories and rules differ between countries.",
        "idx_more": "<strong>Met a word you don't know?</strong> Every factory word is explained in the <a href=\"../dictionary/\">Factory Dictionary</a>.",
        "idx_back": "← All free resources",
    },
    "fr": {
        "title": "{title} : comment c’est fait, étape par étape",
        "kicker": "Comment c’est fait",
        "steps_h": "Les étapes", "terms_k": "Mots de l’usine :", "label_k": "Sur l’étiquette :",
        "variants_h": "Autres versions", "seen_h": "Vu à l’usine",
        "seen_text": "Une courte vidéo montre ce procédé.", "seen_link": "Voir la vidéo", "new_tab": "(s’ouvre dans un nouvel onglet)",
        "sources_h": "Sources",
        "sources_note": "Les étapes et les chiffres de cette page viennent de ces sources (en anglais). Les usines varient, et les règles changent selon les pays.",
        "back": "← Tous les produits", "dict": "Dictionnaire de l’usine",
        "guide": md.UI["fr"]["guide"],
        "idx_title": "Comment c’est fait : la fabrication des aliments, étape par étape",
        "idx_desc": "La fabrication d’aliments courants étape par étape : lait, beurre, yaourt, farine de blé et café soluble, chaque étape reliée au Dictionnaire de l’usine.",
        "idx_h1": "Comment c’est fait",
        "idx_lead": "Suivez un produit de la ferme ou du champ jusqu’au rayon. Chaque étape est courte, sourcée et reliée aux mots de l’usine qu’elle utilise.",
        "steps_n": "{n} étapes",
        "idx_note": "Ces pages expliquent des procédés ; elles ne classent pas les aliments en bons ou mauvais. Les usines et les règles varient selon les pays.",
        "idx_more": "<strong>Un mot vous échappe ?</strong> Chaque mot de l’usine est expliqué dans le <a href=\"../dictionary/\">Dictionnaire de l’usine</a>.",
        "idx_back": "← Toutes les ressources gratuites",
    },
    "ar": {
        "title": "{title}: طريقة الصنع خطوة بخطوة",
        "kicker": "كيف يُصنع",
        "steps_h": "الخطوات", "terms_k": "كلمات المصنع:", "label_k": "على الملصق:",
        "variants_h": "أنواع أخرى", "seen_h": "من داخل المصنع",
        "seen_text": "فيديو قصير يعرض هذه العملية.", "seen_link": "شاهد الفيديو", "new_tab": "(يُفتح في علامة تبويب جديدة)",
        "sources_h": "المصادر",
        "sources_note": "الخطوات والأرقام في هذه الصفحة مأخوذة من هذه المصادر (بالإنجليزية). تختلف المصانع، وتختلف القواعد من بلد إلى آخر.",
        "back": "→ كل المنتجات", "dict": "قاموس المصنع",
        "guide": md.UI["ar"]["guide"],
        "idx_title": "كيف يُصنع: طريقة صنع أغذية المتجر خطوة بخطوة",
        "idx_desc": "شروح خطوة بخطوة لطريقة صنع أغذية يومية: الحليب والزبدة والياغورت ودقيق القمح والقهوة الفورية، مع ربط كل خطوة بقاموس المصنع.",
        "idx_h1": "كيف يُصنع",
        "idx_lead": "تابِع المنتج من المزرعة أو الحقل إلى رفّ المتجر. كل خطوة قصيرة وموثّقة ومرتبطة بكلمات المصنع التي تستعملها.",
        "steps_n": "عدد الخطوات: {n}",
        "idx_note": "تشرح هذه الصفحات العمليات، ولا تصنّف الأطعمة إلى جيدة أو سيئة. تختلف المصانع والقواعد من بلد إلى آخر.",
        "idx_more": "<strong>صادفت كلمة لا تعرفها؟</strong> كل كلمات المصنع مشروحة في <a href=\"../dictionary/\">قاموس المصنع</a>.",
        "idx_back": "→ كل الموارد المجانية",
    },
}


def localized(lang: str, overlay: dict | None = None) -> list[dict]:
    """The processes in `lang`: English entries with text from scripts/i18n/<lang>/howitsmade.py."""
    if lang == "en":
        return PROCESSES
    if overlay is None:
        import importlib
        overlay = importlib.import_module(f"i18n.{lang}.howitsmade").TR
    from i18n import guard
    unknown = set(overlay) - set(BY_SLUG)
    if unknown:
        raise ValueError(f"{lang}: unknown How It's Made slugs {sorted(unknown)}")
    out = []
    for p in PROCESSES:
        tr = overlay.get(p["slug"])
        if tr is None:
            raise ValueError(f"{lang}/{p['slug']}: missing translation")
        b = dict(p)
        for f in TEXT_FIELDS:
            where = f"{lang}/{p['slug']}.{f}"
            if f not in tr:
                raise ValueError(f"{where}: missing")
            guard.same(where, p[f], tr[f])
            same_links(where, p[f], tr[f])
            b[f] = tr[f]
        steps = tr.get("steps")
        if not isinstance(steps, list) or len(steps) != len(p["steps"]):
            raise ValueError(f"{lang}/{p['slug']}.steps: {len(steps) if isinstance(steps, list) else 'no'} steps, English has {len(p['steps'])}")
        b["steps"] = []
        for i, (s, ts) in enumerate(zip(p["steps"], steps)):
            for f in ("name", "text", "label"):
                where = f"{lang}/{p['slug']}.steps[{i}].{f}"
                if f == "label" and not s.get("label"):
                    if ts.get("label"):
                        raise ValueError(f"{where}: English has no label line")
                    continue
                guard.same(where, s[f], ts.get(f))
                same_links(where, s[f], ts[f])
            b["steps"].append(dict(s, name=ts["name"], text=ts["text"], **({"label": ts["label"]} if s.get("label") else {})))
        labels = tr.get("variants", [])
        guard.same_list(f"{lang}/{p['slug']}.variants", [label for label, _ in p.get("variants", [])], labels)
        b["variants"] = [(t, slug) for t, (_, slug) in zip(labels, p.get("variants", []))]
        out.append(b)
    return out


def same_links(where: str, en: str, xx: str) -> None:
    """A translation links the same Dictionary entries as the English text (order may differ)."""
    if sorted(links(en)) != sorted(links(xx)):
        raise ValueError(f"{where}: Dictionary links differ: {sorted(links(en))} vs {sorted(links(xx))}")


def rich(text: str) -> str:
    """Escaped text with [word](slug) turned into links to the Factory Dictionary."""
    return LINK.sub(lambda m: f'<a class="dl" href="../dictionary/{m.group(2)}.html">{m.group(1)}</a>', E(text))


def available_langs() -> list[str]:
    import importlib.util
    return ["en"] + [l for l in ("fr", "ar") if importlib.util.find_spec(f"i18n.{l}.howitsmade")]


def _desc(p: dict) -> str:
    """short + whole sentences of the intro while they fit; cut with "…" only if no full sentence fits."""
    import re
    text = p["short"]
    for sentence in re.split(r"(?<=[.!?؟])\s+", plain(p["intro"])):
        if len(text) + 1 + len(sentence) > 160:
            break
        text += " " + sentence
    if len(text) >= 110:
        return text
    full = p["short"] + " " + plain(p["intro"])
    return full[:155].rsplit(" ", 1)[0] + "…"


def head(title: str, desc: str, path: str, lang: str, og_type: str = "article") -> str:
    return md.head(title, desc, path, lang, og_type=og_type, style=STYLE)


def process_page(p: dict, lang: str = "en", terms: dict | None = None) -> str:
    """One product page. `terms` maps Dictionary slugs to the localized term (for chip labels)."""
    T = UI[lang]
    terms = terms or _terms(lang)
    slug = p["slug"]
    steps = []
    for s in p["steps"]:
        chips = ""
        if s.get("terms"):
            chips = (f'<p class="chips-k">{E(T["terms_k"])}</p><ul class="chips">'
                     + "".join(f'<li><a href="../dictionary/{t}.html">{E(terms[t]["term"])}</a></li>' for t in s["terms"])
                     + "</ul>")
        label = f'<p class="hm-label"><b>{E(T["label_k"])}</b> {rich(s["label"])}</p>' if s.get("label") else ""
        steps.append(f'<li class="hm-step"><h3>{E(s["name"])}</h3><p>{rich(s["text"])}</p>{label}{chips}</li>')
    variants = ""
    if p.get("variants"):
        variants = (f'<h2>{T["variants_h"]}</h2>\n<ul class="chips">'
                    + "".join(f'<li><a href="../dictionary/{v}.html">{E(label)}</a></li>' for label, v in p["variants"]) + "</ul>\n")
    seen = ""
    if p.get("episode"):  # a plain link to the reel: no third-party embed script
        seen = (f'<h2>{T["seen_h"]}</h2>\n<div class="seen"><p>{T["seen_text"]}</p>'
                f'<a class="pill" href="{E(p["episode"])}" target="_blank" rel="noopener">{T["seen_link"]}'
                f' <span class="sd-sr-only">{T["new_tab"]}</span></a></div>\n')
    sources = "".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a></li>' for n, u in p["sources"])
    title = T["title"].format(title=p["product"])
    utm = slug if lang == "en" else f"{slug}-{lang}"
    return head(title, _desc(p), f"how-its-made/{slug}.html", lang) + f"""
<div class="kicker">{E(T['kicker'])}</div>
<h1>{E(p['title'])}</h1>
<p class="lead">{E(p['short'])}</p>
<p class="hm-intro">{rich(p['intro'])}</p>
<h2>{T['steps_h']}</h2>
<ol class="hm-steps">{''.join(steps)}</ol>
{variants}{seen}<h2>{T['sources_h']}</h2>
<p class="note">{T['sources_note']}</p>
<ol class="src">{sources}</ol>
<div class="note" style="margin-top:22px">{T['guide'].format(guide=E(GUIDE.format(slug=utm)))}</div>
<p><a class="back" href="index.html">{T['back']}</a> · <a class="back" href="../dictionary/">{T['dict']}</a></p>
""" + md.foot(lang)


def _terms(lang: str) -> dict:
    return {t["slug"]: t for t in md.localized(lang)}


def index_page(lang: str = "en", items: list | None = None) -> str:
    T = UI[lang]
    items = items or PROCESSES
    cards = "".join(
        f'<a class="hm-card sd-reveal" href="{p["slug"]}.html"><span class="ico" aria-hidden="true">{p["icon"]}</span>'
        f'<b>{E(p["title"])}</b><span class="d">{E(p["short"])}</span><span class="n">{E(T["steps_n"].format(n=len(p["steps"])))}</span></a>'
        for p in items)
    return head(T["idx_title"], T["idx_desc"], "how-its-made/", lang, og_type="website") + f"""
<div class="kicker">{E(T['kicker'])}</div>
<h1>{T['idx_h1']}</h1>
<p class="lead">{T['idx_lead']}</p>
<div class="hm-grid">{cards}</div>
<div class="panel"><p>{T['idx_more']}</p></div>
<div class="note">{T['idx_note']}</div>
<p><a class="back" href="../free-resources/">{T['idx_back']}</a></p>
""" + md.foot(lang)


def check_process(p: dict) -> None:
    slug = p["slug"]
    if len(p["steps"]) < 4:
        raise ValueError(f"{slug}.steps: needs at least 4")
    for f in ("title", "product", "short"):
        if links(p[f]):
            raise ValueError(f"{slug}.{f}: no Dictionary links here (plain text only)")
    bad = set(links(p["intro"])) - set(md.BY_SLUG)
    if bad:
        raise ValueError(f"{slug}.intro: unknown Dictionary terms {sorted(bad)}")
    for s in p["steps"]:
        bad = (set(s.get("terms", [])) | set(links(s["text"])) | set(links(s.get("label", "")))) - set(md.BY_SLUG)
        if bad:
            raise ValueError(f"{slug}.steps: unknown Dictionary terms {sorted(bad)}")
        i = s.get("numbers_source")
        if i is not None and not 0 <= i < len(p["sources"]):
            raise ValueError(f"{slug}.steps: numbers_source {i} out of range")
    if not p["sources"] or not all(u.startswith("https://") for _, u in p["sources"]):
        raise ValueError(f"{slug}.sources: need https sources")
    if p.get("episode", "") and not p["episode"].startswith("https://"):
        raise ValueError(f"{slug}.episode: must be empty or an https link")


def check() -> None:
    for p in PROCESSES:
        check_process(p)
    for lang in ("fr", "ar"):
        assert set(UI[lang]) == set(UI["en"]), lang
    for lang in available_langs():
        localized(lang)


def build_pages() -> None:
    import i18n_pages
    check()
    written = 0
    for lang in available_langs():
        items = localized(lang)
        terms = _terms(lang)
        out = ROOT / PREFIX[lang] / "how-its-made"
        out.mkdir(parents=True, exist_ok=True)
        for p in items:
            (out / f"{p['slug']}.html").write_text(process_page(p, lang, terms), encoding="utf-8", newline="\n")
        (out / "index.html").write_text(index_page(lang, items), encoding="utf-8", newline="\n")
        written += len(items) + 1
    i18n_pages.main([])
    print(f"wrote {written} How It's Made pages ({', '.join(available_langs())})")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "pages":
        build_pages()
    elif len(sys.argv) >= 2 and sys.argv[1] == "check":
        check()
        print(f"ok: {len(PROCESSES)} processes, languages {available_langs()}")
    else:
        sys.exit(__doc__)
