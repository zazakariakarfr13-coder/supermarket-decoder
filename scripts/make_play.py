#!/usr/bin/env python3
"""Build the daily game "Which is more processed?": play/index.html (+ fr/, ar/).

Usage:
  python scripts/make_play.py pages      # writes the pages in every available language
  python scripts/make_play.py check      # checks the data and translations without writing

Content: scripts/game_data.py (English) and scripts/i18n/<lang>/game.py. The rounds travel as JSON in the page;
assets/play.js picks today's round in the browser. Without JavaScript the page lists every round with its answer
in a <details> element.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_additives as ma  # noqa: E402
import make_dictionary as md  # noqa: E402
from game_data import BY_SLUG, PLAY_START, ROUNDS, S_FAO_NOVA, VOTE_FORM_URL  # noqa: E402

ROOT = md.ROOT
PREFIX = md.PREFIX
E = md.E
GUIDE = ("https://zakarfr.gumroad.com/l/supermarket-decoder?utm_source=github_pages&utm_medium=play_page"
         "&utm_campaign=supermarket_decoder&utm_content={slug}")

STYLE = """
#pl-app{margin:18px 0 26px}
#pl-app[hidden],#pl-all[hidden],#pl-all-note[hidden],#pl-all-h[hidden]{display:none}
.pl-no{margin:0;font-size:12px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:var(--accent,#D9481C)}
#pl-app h2{margin:4px 0 14px}
.pl-pair{display:grid;grid-template-columns:1fr auto 1fr;gap:12px;align-items:stretch}
.pl-pick{display:flex;flex-direction:column;gap:8px;text-align:start;font:inherit;color:var(--ink,#13321F);background:var(--paper,#FFFDF8);border:2px solid var(--line,#E2DCCF);border-radius:16px;padding:16px 18px;cursor:pointer;transition:border-color .15s ease,box-shadow .15s ease}
.pl-pick:hover,.pl-pick:focus-visible{border-color:var(--ink,#13321F);box-shadow:0 8px 22px rgba(19,50,31,.12);outline:none}
.pl-pick:focus-visible{outline:3px solid var(--gold,#F2B51C);outline-offset:2px}
.pl-name{font-size:19px;font-weight:800;line-height:1.25}
.pl-ing{font-size:14.5px;line-height:1.45;color:var(--muted,#5A7363)}
.pl-ing b{color:var(--ink,#13321F)}
.pl-or{align-self:center;font-weight:900;color:var(--accent,#D9481C)}
.pl-hint{font-size:14px;color:var(--muted,#5A7363)}
.pl-result{background:var(--paper,#FFFDF8);border:2px solid var(--line,#E2DCCF);border-radius:16px;padding:16px 20px;outline:none}
.pl-result.ok{border-color:#2F7D4A}.pl-result.no{border-color:var(--accent,#D9481C)}
.pl-verdict{font-size:22px;font-weight:900;margin:0 0 6px}
.pl-share-btn{font:inherit;font-weight:800;border:0;border-radius:999px;padding:10px 18px;background:var(--accent,#D9481C);color:#fff;cursor:pointer}
.pl-share-btn:focus-visible{outline:3px solid var(--gold,#F2B51C);outline-offset:2px}
.pl-copied{font-size:14px;color:var(--muted,#5A7363);word-break:break-all}
.pl-next{font-size:14px;color:var(--muted,#5A7363);margin-bottom:0}
.pl-list{padding-inline-start:22px}
.pl-list>li{margin:0 0 16px}
.pl-list details{margin-top:4px}
.pl-list summary{cursor:pointer;font-weight:800;color:var(--accent,#D9481C)}
.nova{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:12px 0 18px;padding:0;list-style:none}
.nova li{margin:0;background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:12px;padding:10px 12px;font-size:14.5px}
.nova b{display:block}
.src{font-size:14.5px}
.vote{background:var(--paper,#FFFDF8);border:1px solid var(--line,#E2DCCF);border-radius:16px;padding:14px 18px;margin:22px 0}
.vote h2{margin-top:0}
.sd-sr-only{position:absolute !important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.pill{display:inline-block;background:var(--accent,#D9481C);color:#fff !important;text-decoration:none;font-weight:800;padding:12px 20px;border-radius:999px}
@media (max-width:620px){.pl-pair{grid-template-columns:1fr}.pl-or{justify-self:center}}
@media (prefers-reduced-motion:reduce){.pl-pick{transition:none}}
"""

UI = {
    "en": {
        "title": "Which is more processed? A daily food game",
        "desc": "A daily two-product game: read two ingredient lists and pick the more processed one, using the NOVA food-processing groups. One new pair every day.",
        "kicker": "Daily game", "h1": "Which is more processed?",
        "lead": "Two products, two ingredient lists. Pick the one that is more processed, using the NOVA food-processing groups. A new pair every day.",
        "game": "Game #{n}", "question": "Which one is more processed?", "or": "or", "ingredients": "Ingredients:",
        "hint": "Tap a product. You get one answer a day.",
        "right": "Right!", "wrong": "Not this time.", "answer": "The more processed one is: {name}.",
        "learn": "Learn more:", "share": "Share my result", "copied": "Copied! Paste it anywhere.",
        "tomorrow": "Come back tomorrow for a new pair.",
        "all_h": "Every pair, with answers", "all_note": "Your browser runs without JavaScript, so here is every pair. Open \"Show the answer\" when you have chosen.",
        "show": "Show the answer",
        "nova_h": "How the answer is decided",
        "nova_text": "NOVA sorts foods into four groups by the extent and purpose of processing. The answer is always the product in the higher group.",
        "g1": "Group 1: unprocessed or minimally processed foods", "g2": "Group 2: processed culinary ingredients",
        "g3": "Group 3: processed foods", "g4": "Group 4: ultra-processed foods",
        "nova_note": "NOVA describes processing, not nutrition: two foods in the same group can be very different, and the game doesn't say any food is good or bad. Read more in the <a href=\"../articles/nova-food-processing-levels.html\">NOVA article</a>.",
        "sources_h": "Source",
        "sources_note": "The groups come from the NOVA classification as described in this report. FAO notes that publishing it is not a validation of NOVA.",
        "vote_h": "What should we decode next?", "vote_text": "Tell us which product, label word or additive you'd like explained next. The form opens on another site.",
        "vote_btn": "Make a suggestion", "new_tab": "(opens in a new tab)",
        "guide": md.UI["en"]["guide"], "back": "← All free resources",
    },
    "fr": {
        "title": "Lequel est le plus transformé ? Un jeu quotidien",
        "desc": "Un jeu quotidien à deux produits : lisez deux listes d’ingrédients et choisissez le plus transformé, selon les groupes NOVA. Une nouvelle paire chaque jour.",
        "kicker": "Jeu du jour", "h1": "Lequel est le plus transformé ?",
        "lead": "Deux produits, deux listes d’ingrédients. Choisissez le plus transformé, selon les groupes de transformation NOVA. Une nouvelle paire chaque jour.",
        "game": "Partie n° {n}", "question": "Lequel est le plus transformé ?", "or": "ou", "ingredients": "Ingrédients :",
        "hint": "Touchez un produit. Une seule réponse par jour.",
        "right": "Bonne réponse !", "wrong": "Pas cette fois.", "answer": "Le plus transformé est : {name}.",
        "learn": "En savoir plus :", "share": "Partager mon résultat", "copied": "Copié ! Collez-le où vous voulez.",
        "tomorrow": "Revenez demain pour une nouvelle paire.",
        "all_h": "Toutes les paires, avec les réponses", "all_note": "Votre navigateur fonctionne sans JavaScript : voici toutes les paires. Ouvrez « Voir la réponse » une fois votre choix fait.",
        "show": "Voir la réponse",
        "nova_h": "Comment la réponse est déterminée",
        "nova_text": "NOVA classe les aliments en quatre groupes selon l’ampleur et le but de leur transformation. La réponse est toujours le produit du groupe le plus élevé.",
        "g1": "Groupe 1 : aliments non transformés ou peu transformés", "g2": "Groupe 2 : ingrédients culinaires transformés",
        "g3": "Groupe 3 : aliments transformés", "g4": "Groupe 4 : aliments ultra-transformés",
        "nova_note": "NOVA décrit la transformation, pas la valeur nutritionnelle : deux aliments du même groupe peuvent être très différents, et le jeu ne dit d’aucun aliment qu’il est bon ou mauvais. Pour aller plus loin, lisez l’<a href=\"../articles/nova-food-processing-levels.html\">article sur NOVA</a>.",
        "sources_h": "Source",
        "sources_note": "Les groupes viennent de la classification NOVA telle que décrite dans ce rapport (en anglais). La FAO précise que sa publication ne vaut pas validation de NOVA.",
        "vote_h": "Que décoder ensuite ?", "vote_text": "Dites-nous quel produit, quel mot lu sur une étiquette ou quel additif vous aimeriez que nous expliquions ensuite. Le formulaire s’ouvre sur un autre site.",
        "vote_btn": "Faire une suggestion", "new_tab": "(s’ouvre dans un nouvel onglet)",
        "guide": md.UI["fr"]["guide"], "back": "← Toutes les ressources gratuites",
    },
    "ar": {
        "title": "أيّهما أكثر معالجة؟ لعبة غذائية يومية",
        "desc": "لعبة يومية بمنتجين: اقرأ قائمتَي مكوّنات واختر المنتج الأكثر معالجة، حسب مجموعات NOVA لمعالجة الأغذية. زوج جديد كل يوم.",
        "kicker": "لعبة اليوم", "h1": "أيّهما أكثر معالجة؟",
        "lead": "منتجان وقائمتا مكوّنات. اختر المنتج الأكثر معالجة، حسب مجموعات NOVA لمعالجة الأغذية. زوج جديد كل يوم.",
        "game": "اللعبة رقم {n}", "question": "أيّهما أكثر معالجة؟", "or": "أم", "ingredients": "المكوّنات:",
        "hint": "اضغط على منتج. لك إجابة واحدة في اليوم.",
        "right": "إجابة صحيحة!", "wrong": "لم تُصب هذه المرة.", "answer": "الأكثر معالجة هو: {name}.",
        "learn": "اعرف المزيد:", "share": "شارك نتيجتي", "copied": "تم النسخ! الصقها أينما شئت.",
        "tomorrow": "عُد غدًا لزوج جديد.",
        "all_h": "كل الأزواج مع الإجابات", "all_note": "متصفّحك يعمل دون JavaScript، لذا إليك كل الأزواج. افتح «أظهر الإجابة» بعد أن تختار.",
        "show": "أظهر الإجابة",
        "nova_h": "كيف تُحدَّد الإجابة",
        "nova_text": "يصنّف نظام NOVA الأغذية في أربع مجموعات حسب مدى معالجتها والغرض من هذه المعالجة. والإجابة دائمًا هي المنتج الذي في المجموعة الأعلى.",
        "g1": "المجموعة 1: أغذية غير معالَجة أو قليلة المعالجة", "g2": "المجموعة 2: مكوّنات طبخ معالَجة",
        "g3": "المجموعة 3: أغذية معالَجة", "g4": "المجموعة 4: أغذية فائقة المعالجة",
        "nova_note": "يصف نظام NOVA المعالجة لا القيمة الغذائية: فقد يختلف غذاءان من المجموعة نفسها اختلافًا كبيرًا، ولا تقول اللعبة إن أي غذاء جيد أو سيئ. اقرأ المزيد في <a href=\"../articles/nova-food-processing-levels.html\">مقال NOVA</a>.",
        "sources_h": "المصدر",
        "sources_note": "المجموعات مأخوذة من تصنيف NOVA كما يصفه هذا التقرير (بالإنجليزية). وتوضّح الفاو أن نشره لا يعني المصادقة على صحة نظام NOVA.",
        "vote_h": "ماذا نفكّك في المرة القادمة؟", "vote_text": "أخبرنا بما تودّ أن نشرحه في المرة القادمة: منتج، أو كلمة على الملصق، أو إضافة غذائية. تُفتح الاستمارة في موقع آخر.",
        "vote_btn": "قدّم اقتراحًا", "new_tab": "(يُفتح في علامة تبويب جديدة)",
        "guide": md.UI["ar"]["guide"], "back": "→ كل الموارد المجانية",
    },
}


def localized(lang: str, overlay: dict | None = None) -> list[dict]:
    """The rounds in `lang`: English entries with names, ingredients and explanations from scripts/i18n/<lang>/game.py."""
    if lang == "en":
        return ROUNDS
    if overlay is None:
        import importlib
        overlay = importlib.import_module(f"i18n.{lang}.game").TR
    from i18n import guard
    unknown = set(overlay) - set(BY_SLUG)
    if unknown:
        raise ValueError(f"{lang}: unknown game rounds {sorted(unknown)}")
    out = []
    for r in ROUNDS:
        tr = overlay.get(r["slug"])
        if tr is None:
            raise ValueError(f"{lang}/{r['slug']}: missing translation")
        b = dict(r)
        for side in ("a", "b"):
            if side not in tr:
                raise ValueError(f"{lang}/{r['slug']}.{side}: missing")
            for f in ("name", "ingredients"):
                guard.same(f"{lang}/{r['slug']}.{side}.{f}", r[side][f], tr[side].get(f))
            b[side] = dict(name=tr[side]["name"], ingredients=tr[side]["ingredients"])
        if "why" not in tr:
            raise ValueError(f"{lang}/{r['slug']}.why: missing")
        guard.same(f"{lang}/{r['slug']}.why", r["why"], tr["why"])
        b["why"] = tr["why"]
        out.append(b)
    return out


def available_langs() -> list[str]:
    import importlib.util
    return ["en"] + [l for l in ("fr", "ar") if importlib.util.find_spec(f"i18n.{l}.game")]


def link_labels(lang: str) -> dict:
    """'dictionary/uht' -> 'UHT (ultra-high temperature)'; 'additives/e471' -> 'E471 · Mono- and diglycerides', in `lang`."""
    labels = {f"dictionary/{t['slug']}": t["term"] for t in md.localized(lang)}
    labels.update({f"additives/{a['slug']}": f"{a['code']} · {a['short']}" for a in ma.localized(lang)})
    return labels


def check_vote_url(url: str) -> None:
    if url and not url.startswith("https://"):
        raise ValueError(f"VOTE_FORM_URL must be empty or an https link, not {url!r}")


def vote_block(lang: str, url: str | None = None) -> str:
    """"What should we decode next?": a plain link to the owner's form (no embed, no third-party script).
    Empty when there is no form URL (game_data.VOTE_FORM_URL), so the page shows nothing."""
    url = VOTE_FORM_URL if url is None else url
    if not url:
        return ""
    check_vote_url(url)
    T = UI[lang]
    return (f'<section class="vote"><h2>{E(T["vote_h"])}</h2><p>{E(T["vote_text"])}</p>'
            f'<a class="pill" href="{E(url)}" target="_blank" rel="noopener">{E(T["vote_btn"])} '
            f'<span class="sd-sr-only">{E(T["new_tab"])}</span></a></section>\n')


def page(lang: str = "en", items: list | None = None, vote_url: str | None = None) -> str:
    T = UI[lang]
    items = items or localized(lang)
    labels = link_labels(lang)
    up = "../" if lang == "en" else "../../"
    data = {
        "start": PLAY_START,
        "ui": {k: T[k] for k in ("game", "question", "or", "ingredients", "hint", "right", "wrong", "answer", "learn", "share", "copied", "tomorrow")},
        "rounds": [dict(a=r["a"], b=r["b"], answer=r["answer"], why=r["why"],
                        links=[{"t": labels[l], "u": f"../{l}.html"} for l in r["links"]]) for r in items],
    }
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    rows = []
    for r in items:
        links = " · ".join(f'<a href="../{l}.html">{E(labels[l])}</a>' for l in r["links"])
        rows.append(f'<li><p><b>{E(r["a"]["name"])}</b> · {E(T["ingredients"])} {E(r["a"]["ingredients"])}<br>'
                    f'<b>{E(r["b"]["name"])}</b> · {E(T["ingredients"])} {E(r["b"]["ingredients"])}</p>'
                    f'<details><summary>{E(T["show"])}</summary><p><strong>{E(T["answer"].format(name=r[r["answer"]]["name"]))}</strong> '
                    f'{E(r["why"])}</p><p>{E(T["learn"])} {links}</p></details></li>')
    groups = "".join(f"<li><b>{E(T[g].split(':')[0])}</b>{E(T[g].split(':', 1)[1].strip())}</li>" for g in ("g1", "g2", "g3", "g4"))
    utm = "play" if lang == "en" else f"play-{lang}"
    name, url = S_FAO_NOVA
    return md.head(T["title"], T["desc"], "play/", lang, og_type="website", style=STYLE) + f"""
<div class="kicker">{E(T['kicker'])}</div>
<h1>{E(T['h1'])}</h1>
<p class="lead">{E(T['lead'])}</p>
<div id="pl-app" hidden aria-live="polite" data-no-toc></div>
<script type="application/json" id="pl-data">{blob}</script>
{vote_block(lang, vote_url)}<h2 id="pl-all-h">{E(T['all_h'])}</h2>
<p id="pl-all-note" class="note">{E(T['all_note'])}</p>
<ol id="pl-all" class="pl-list">{''.join(rows)}</ol>
<h2>{E(T['nova_h'])}</h2>
<p>{E(T['nova_text'])}</p>
<ul class="nova">{groups}</ul>
<div class="note">{T['nova_note']}</div>
<h2>{E(T['sources_h'])}</h2>
<p class="note">{E(T['sources_note'])}</p>
<ol class="src"><li><a href="{E(url)}" target="_blank" rel="noopener">{E(name)}</a></li></ol>
<div class="note" style="margin-top:18px">{T['guide'].format(guide=E(GUIDE.format(slug=utm)))}</div>
<p><a class="back" href="../free-resources/">{T['back']}</a></p>
""" + md.foot(lang, f'<script defer src="{up}assets/play.js"></script>')


def check() -> None:
    check_vote_url(VOTE_FORM_URL)
    for r in ROUNDS:
        for link in r["links"]:
            if not (ROOT / f"{link}.html").exists():
                raise ValueError(f"{r['slug']}: link {link} has no page")
    for lang in ("fr", "ar"):
        assert set(UI[lang]) == set(UI["en"]), lang
    for lang in available_langs():
        localized(lang)


def build() -> None:
    import i18n_pages
    check()
    for lang in available_langs():
        out = ROOT / PREFIX[lang] / "play"
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(page(lang), encoding="utf-8", newline="\n")
    i18n_pages.main([])
    print(f"wrote play pages ({', '.join(available_langs())})")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "pages":
        build()
    elif len(sys.argv) >= 2 and sys.argv[1] == "check":
        check()
        print(f"ok: {len(ROUNDS)} rounds, languages {available_langs()}")
    else:
        sys.exit(__doc__)
