#!/usr/bin/env python3
"""Build assets/decoder-off.js: extra ingredient, food and E-number names for the Ingredient Decoder,
taken from the Open Food Facts taxonomies (https://world.openfoodfacts.org, data under the ODbL).

The decoder's hand-written rules in assets/decoder.js always win; this list is only consulted for names
those rules don't know. Each name is put in one of the categories below by walking its parents in the
OFF ingredients taxonomy (apple -> fruit, glucose syrup -> added sugar, E202 -> additive...).

Usage: py -3 scripts/make_decoder_off.py [CACHE_DIR]
  CACHE_DIR holds ingredients.json and additives.json from https://static.openfoodfacts.org/data/taxonomies/
  (downloaded there if missing). Default: a folder "off-taxonomies" in the system temp dir.
"""
import json
import re
import sys
import tempfile
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "decoder-off.js"
URL = "https://static.openfoodfacts.org/data/taxonomies/{}.json"

# ---------- categories: id -> (kind, clue, group, title {en,fr,ar}, description {en,fr,ar}) ----------
# kind uses the decoder's own colours: ok (basic food) | kitchen | sugar | warn | sig. group: "food" or "ingredient".
def C(k, clue, group, t, d):
    return {"k": k, "clue": clue, "g": group, "t": t, "d": d}

NOVA1 = {
    "en": " A basic food (NOVA group 1).",
    "fr": " Un aliment de base (groupe NOVA 1).",
    "ar": " غذاء أساسي (المجموعة 1 في تصنيف NOVA).",
}
def food(t, en, fr, ar):
    return C("ok", False, "food", t, {"en": en + NOVA1["en"], "fr": fr + NOVA1["fr"], "ar": ar + NOVA1["ar"]})

CATS = {
    "fruit": food({"en": "Fruit", "fr": "Fruit", "ar": "فاكهة"},
                  "A fruit, or a simple part of one.", "Un fruit, ou une simple partie d’un fruit.", "فاكهة أو جزء بسيط منها."),
    "veg": food({"en": "Vegetable", "fr": "Légume", "ar": "خضار"},
                "A vegetable, or a simple part of one.", "Un légume, ou une simple partie d’un légume.", "خضار أو جزء بسيط منها."),
    "legume": food({"en": "Pulse or legume", "fr": "Légumineuse", "ar": "بقوليات"},
                   "Beans, lentils, peas or another pulse.", "Haricots, lentilles, pois ou autre légumineuse.", "فاصوليا أو عدس أو بازلاء أو بقوليات أخرى."),
    "grain": food({"en": "Grain", "fr": "Céréale", "ar": "حبوب"},
                  "A cereal grain, whole or simply milled or flaked.", "Une céréale, entière ou simplement moulue ou en flocons.", "حبوب كاملة أو مطحونة أو مرقّقة ببساطة."),
    "nut": food({"en": "Nut", "fr": "Fruit à coque", "ar": "مكسرات"},
                "A nut. Check the allergy box if you avoid nuts.", "Un fruit à coque. Vérifiez la case allergènes si vous les évitez.", "من المكسرات. راجع خانة مسببات الحساسية إن كنت تتجنبها."),
    "seed": food({"en": "Seed", "fr": "Graine", "ar": "بذور"},
                 "An edible seed.", "Une graine comestible.", "بذور صالحة للأكل."),
    "herb": food({"en": "Herb or spice", "fr": "Herbe ou épice", "ar": "أعشاب أو توابل"},
                 "A herb or spice, used for flavour in small amounts.", "Une herbe ou une épice, utilisée en petite quantité pour le goût.", "أعشاب أو توابل تُستعمل بكميات صغيرة لإضفاء النكهة."),
    "mushroom": food({"en": "Mushroom", "fr": "Champignon", "ar": "فطر"},
                     "An edible mushroom.", "Un champignon comestible.", "فطر صالح للأكل."),
    "algae": food({"en": "Seaweed or algae", "fr": "Algue", "ar": "طحالب"},
                  "An edible seaweed or alga.", "Une algue comestible.", "طحالب صالحة للأكل."),
    "egg": food({"en": "Egg", "fr": "Œuf", "ar": "بيض"},
                "Egg, or part of an egg. A common allergen.", "Œuf, ou une partie de l’œuf. Un allergène courant.", "بيض أو جزء منه. من مسببات الحساسية الشائعة."),
    "meat": food({"en": "Meat", "fr": "Viande", "ar": "لحم"},
                 "Meat or offal. If the name says cured, smoked or reformed, it has been processed.",
                 "Viande ou abats. Si le nom dit salé, fumé ou reconstitué, elle a été transformée.",
                 "لحم أو أحشاء. إذا ذُكر أنه مُملّح أو مُدخّن أو مُعاد تشكيله فقد خضع للمعالجة."),
    "poultry": food({"en": "Poultry", "fr": "Volaille", "ar": "دواجن"},
                    "Chicken, turkey, duck or other poultry.", "Poulet, dinde, canard ou autre volaille.", "دجاج أو ديك رومي أو بط أو دواجن أخرى."),
    "fish": food({"en": "Fish", "fr": "Poisson", "ar": "سمك"},
                 "A fish. A common allergen.", "Un poisson. Un allergène courant.", "سمك. من مسببات الحساسية الشائعة."),
    "seafood": food({"en": "Shellfish", "fr": "Fruits de mer", "ar": "مأكولات بحرية"},
                    "A shellfish (crustacean or mollusc). Both are common allergens.", "Un crustacé ou un mollusque. Deux allergènes courants.", "قشريات أو رخويات، وكلاهما من مسببات الحساسية الشائعة."),
    "dairy": C("ok", False, "food", {"en": "Dairy", "fr": "Produit laitier", "ar": "ألبان"},
               {"en": "A milk ingredient, such as milk, cream, butter or cheese. Milk is a common allergen.",
                "fr": "Un ingrédient laitier : lait, crème, beurre ou fromage. Le lait est un allergène courant.",
                "ar": "مكوّن من الحليب مثل الحليب أو القشدة أو الزبدة أو الجبن. الحليب من مسببات الحساسية الشائعة."}),
    "plant": food({"en": "Plant food", "fr": "Aliment végétal", "ar": "غذاء نباتي"},
                  "An edible plant or a simple part of one.", "Une plante comestible, ou une simple partie d’une plante.", "نبات صالح للأكل أو جزء بسيط منه."),
    "juice": C("ok", False, "ingredient", {"en": "Juice or purée", "fr": "Jus ou purée", "ar": "عصير أو هريس"},
               {"en": "Fruit or vegetable pressed into juice or blended into purée. Juice in a sweet product counts towards its sugars.",
                "fr": "Fruit ou légume pressé en jus ou mixé en purée. Dans un produit sucré, le jus compte dans les sucres.",
                "ar": "فاكهة أو خضار معصورة أو مهروسة. في المنتجات الحلوة يُحتسب العصير ضمن السكريات."}),
    "concentrate": C("sig", True, "ingredient", {"en": "Concentrate", "fr": "Concentré", "ar": "مركّز"},
                     {"en": "Juice or another food with most of its water removed, often to add sweetness or flavour cheaply. Fruit juice concentrate used to sweeten is an industrial ingredient in NOVA.",
                      "fr": "Jus ou autre aliment dont on a retiré la plus grande partie de l’eau, souvent pour sucrer ou aromatiser à bas prix. Le jus concentré utilisé pour sucrer est un ingrédient industriel selon NOVA.",
                      "ar": "عصير أو غذاء نُزع منه معظم الماء، غالبًا لإضافة الحلاوة أو النكهة بتكلفة أقل. العصير المركّز المستعمل للتحلية مكوّن صناعي حسب NOVA."}),
    "sugar": C("sugar", False, "ingredient", {"en": "Sugar", "fr": "Sucre", "ar": "سكر"},
               {"en": "A form of added sugar. Count how many sugar names appear in the list.",
                "fr": "Une forme de sucre ajouté. Comptez combien de noms de sucre apparaissent dans la liste.",
                "ar": "شكل من أشكال السكر المضاف. احسب عدد أسماء السكر في القائمة."}),
    "sugar_ind": C("sugar", True, "ingredient", {"en": "Industrial sugar", "fr": "Sucre industriel", "ar": "سكر صناعي"},
                   {"en": "A sugar made in a factory, usually from starch (syrups, dextrose, fructose, maltodextrin). Still sugar, and an industrial ingredient in NOVA.",
                    "fr": "Un sucre fabriqué en usine, en général à partir d’amidon (sirops, dextrose, fructose, maltodextrine). C’est toujours du sucre, et un ingrédient industriel selon NOVA.",
                    "ar": "سكر يُصنع في المصانع غالبًا من النشا (شراب الغلوكوز، الدكستروز، الفركتوز، المالتودكسترين). يبقى سكرًا، وهو مكوّن صناعي حسب NOVA."}),
    "oil": C("kitchen", False, "ingredient", {"en": "Oil or fat", "fr": "Huile ou matière grasse", "ar": "زيت أو دهون"},
             {"en": "A cooking oil or fat. On its own, a kitchen staple; check the type and how high it sits in the list.",
              "fr": "Une huile ou une matière grasse de cuisine. Seule, c’est un produit de base ; regardez le type et sa place dans la liste.",
              "ar": "زيت أو دهون للطبخ. وحدها مادة مطبخ أساسية؛ انظر إلى نوعها وموقعها في القائمة."}),
    "oil_ind": C("sig", True, "ingredient", {"en": "Industrial fat", "fr": "Matière grasse industrielle", "ar": "دهون صناعية"},
                 {"en": "A fat changed in a factory (hydrogenated, interesterified or fractionated) to make it harder or more stable. An industrial ingredient in NOVA.",
                  "fr": "Une graisse modifiée en usine (hydrogénée, interestérifiée ou fractionnée) pour la rendre plus dure ou plus stable. Un ingrédient industriel selon NOVA.",
                  "ar": "دهون عُدّلت في المصنع (مهدرجة أو مُعاد أسترتها أو مُجزّأة) لتصبح أصلب أو أكثر ثباتًا. مكوّن صناعي حسب NOVA."}),
    "flour": C("kitchen", False, "ingredient", {"en": "Flour", "fr": "Farine", "ar": "دقيق"},
               {"en": "Ground grain, nuts or pulses. A kitchen staple.",
                "fr": "Céréales, fruits à coque ou légumineuses moulus. Un produit de base de cuisine.",
                "ar": "حبوب أو مكسرات أو بقوليات مطحونة. مادة مطبخ أساسية."}),
    "starch": C("kitchen", False, "ingredient", {"en": "Starch", "fr": "Amidon", "ar": "نشا"},
                {"en": "Plain starch extracted from a grain or root. Used to thicken.",
                 "fr": "Amidon simple extrait d’une céréale ou d’une racine. Sert à épaissir.",
                 "ar": "نشا بسيط مستخرج من الحبوب أو الجذور. يُستعمل للتكثيف."}),
    "starch_ind": C("sig", True, "ingredient", {"en": "Modified starch", "fr": "Amidon modifié", "ar": "نشا معدّل"},
                    {"en": "Starch changed in a factory so it survives heating, freezing or long storage. An industrial ingredient in NOVA.",
                     "fr": "Amidon modifié en usine pour résister à la cuisson, à la congélation ou à une longue conservation. Un ingrédient industriel selon NOVA.",
                     "ar": "نشا عُدّل في المصنع ليتحمّل الطهي أو التجميد أو التخزين الطويل. مكوّن صناعي حسب NOVA."}),
    "protein": C("sig", True, "ingredient", {"en": "Protein isolate", "fr": "Protéine isolée", "ar": "بروتين معزول"},
                 {"en": "Protein extracted from milk, soy, pea, wheat or another food (isolates, concentrates, hydrolysates, whey, caseinates). An industrial ingredient in NOVA.",
                  "fr": "Protéine extraite du lait, du soja, du pois, du blé ou d’un autre aliment (isolats, concentrés, hydrolysats, lactosérum, caséinates). Un ingrédient industriel selon NOVA.",
                  "ar": "بروتين مستخرج من الحليب أو الصويا أو البازلاء أو القمح أو غيرها (معزول، مركّز، متحلل، مصل اللبن، كازينات). مكوّن صناعي حسب NOVA."}),
    "fibre": C("sig", True, "ingredient", {"en": "Added fibre", "fr": "Fibres ajoutées", "ar": "ألياف مضافة"},
               {"en": "Fibre extracted from a plant, or made from starch, and added to raise the fibre figure or change the texture. An industrial ingredient in NOVA.",
                "fr": "Fibres extraites d’une plante, ou fabriquées à partir d’amidon, ajoutées pour augmenter la teneur en fibres ou changer la texture. Un ingrédient industriel selon NOVA.",
                "ar": "ألياف مستخرجة من نبات أو مصنوعة من النشا، تُضاف لرفع نسبة الألياف أو لتغيير القوام. مكوّن صناعي حسب NOVA."}),
    "flavour": C("sig", True, "ingredient", {"en": "Flavouring", "fr": "Arôme", "ar": "منكّه"},
                 {"en": "A flavouring. Flavourings are one of NOVA's markers of ultra-processing.",
                  "fr": "Un arôme. Les arômes font partie des marqueurs d’ultra-transformation de NOVA.",
                  "ar": "منكّه. المنكّهات من علامات المعالجة الفائقة في تصنيف NOVA."}),
    "nutrient": C("warn", False, "ingredient", {"en": "Added nutrients", "fr": "Nutriments ajoutés", "ar": "مغذيات مضافة"},
                  {"en": "A vitamin, mineral or amino acid added to the food, sometimes by law.",
                   "fr": "Une vitamine, un minéral ou un acide aminé ajouté à l’aliment, parfois par obligation légale.",
                   "ar": "فيتامين أو معدن أو حمض أميني يُضاف إلى الغذاء، وأحيانًا بحكم القانون."}),
    "enzyme": C("warn", False, "ingredient", {"en": "Enzyme", "fr": "Enzyme", "ar": "إنزيم"},
                {"en": "A protein that helps make the food, such as rennet in cheese. Many are processing aids and do little in the final food.",
                 "fr": "Une protéine qui aide à fabriquer l’aliment, comme la présure du fromage. Beaucoup sont des auxiliaires technologiques.",
                 "ar": "بروتين يساعد في صنع الغذاء مثل المنفحة في الجبن. كثير منها مساعدات تصنيع لا تؤدي دورًا يُذكر في المنتج النهائي."}),
    "extract": C("warn", False, "ingredient", {"en": "Extract", "fr": "Extrait", "ar": "مستخلص"},
                 {"en": "A concentrated extract of a plant or food, used for flavour, colour or a claimed benefit.",
                  "fr": "Un extrait concentré de plante ou d’aliment, utilisé pour le goût, la couleur ou un bienfait annoncé.",
                  "ar": "مستخلص مركّز من نبات أو غذاء، يُستعمل للنكهة أو اللون أو لفائدة مُعلنة."}),
    "compound": C("warn", False, "ingredient", {"en": "Compound ingredient", "fr": "Ingrédient composé", "ar": "مكوّن مركّب"},
                  {"en": "A ready-made ingredient with its own recipe (a sauce, chocolate, dough, filling...). Look inside its brackets for what it contains.",
                   "fr": "Un ingrédient tout prêt qui a sa propre recette (sauce, chocolat, pâte, garniture...). Regardez entre ses parenthèses ce qu’il contient.",
                   "ar": "مكوّن جاهز له وصفته الخاصة (صلصة، شوكولاتة، عجينة، حشوة...). انظر بين قوسيه لمعرفة محتواه."}),
    "kitchen": C("kitchen", False, "ingredient", {"en": "Kitchen staple", "fr": "Produit de cuisine", "ar": "مادة مطبخ"},
                 {"en": "A traditional kitchen ingredient such as salt, vinegar, wine or stock.",
                  "fr": "Un ingrédient de cuisine traditionnel : sel, vinaigre, vin ou bouillon.",
                  "ar": "مكوّن مطبخ تقليدي مثل الملح أو الخل أو النبيذ أو المرق."}),
    "basic": C("ok", False, "ingredient", {"en": "Basic ingredient", "fr": "Ingrédient de base", "ar": "مكوّن أساسي"},
               {"en": "A simple ingredient such as water, coffee, tea, yeast or a culture.",
                "fr": "Un ingrédient simple : eau, café, thé, levure ou ferment.",
                "ar": "مكوّن بسيط مثل الماء أو القهوة أو الشاي أو الخميرة أو الخمائر."}),
}

# ancestor (OFF id) -> category, most specific first. The first ancestor found on the way up wins.
ANCESTORS = [
    ("en:flavouring", "flavour"), ("en:added-sugar", "sugar"), ("en:sweetener", "sugar"),
    ("en:fiber", "fibre"), ("en:protein", "protein"), ("en:vitamins", "nutrient"), ("en:minerals", "nutrient"),
    ("en:amino-acids", "nutrient"), ("en:nucleotides", "nutrient"), ("en:enzyme", "enzyme"),
    ("en:fruit-juice-concentrate", "concentrate"), ("en:concentrate", "concentrate"),
    ("en:juice", "juice"), ("en:puree", "juice"),
    ("en:starch", "starch"), ("en:flour", "flour"), ("en:margarine", "oil"), ("en:oil-and-fat", "oil"),
    ("en:chocolate", "compound"), ("en:sauce", "compound"), ("en:preparation", "compound"), ("en:coating", "compound"),
    ("en:filling", "compound"), ("en:dough", "compound"), ("en:biscuit", "compound"), ("en:bread", "compound"),
    ("en:jam", "compound"), ("en:condiment", "compound"), ("en:mustard", "compound"),
    ("en:broth", "kitchen"), ("en:fond", "kitchen"), ("en:salt", "kitchen"), ("en:vinegar", "kitchen"), ("en:alcohol", "kitchen"),
    ("en:essential-oil", "extract"), ("en:extract", "extract"),
    ("en:water", "basic"), ("en:coffee", "basic"), ("en:yeast", "basic"), ("en:ferment", "basic"),
    ("en:dairy", "dairy"), ("en:egg", "egg"),
    ("en:shellfish", "seafood"), ("en:fish", "fish"), ("en:poultry", "poultry"), ("en:meat", "meat"),
    ("en:mushroom", "mushroom"), ("en:algae", "algae"), ("en:nut", "nut"), ("en:seed", "seed"),
    ("en:herb", "herb"), ("en:spice", "herb"), ("en:legume", "legume"), ("en:pulse", "legume"), ("en:soya", "legume"),
    ("en:rice", "grain"), ("en:cereal", "grain"), ("en:fruit", "fruit"), ("en:vegetable", "veg"), ("en:plant", "plant"),
]
RANK = {a: i for i, (a, _) in enumerate(ANCESTORS)}
CAT_OF = dict(ANCESTORS)

NEGATED = re.compile(r"\bnon[- ]?(hydrogen|modif|interester|fraction)|\bnot (hydrogen|modif)|\bunmodified|\bnative", re.I)
NATURAL_SYRUP = re.compile(r"maple|agave|date|birch|coconut|honey|carob|fig|elderberry|grenadine|orgeat|drink syrup", re.I)
IND_SUGAR = re.compile(r"syrup|dextrose|fructose|glucose|maltodextrin|invert|dextrin|maltose|isoglucose|polydextrose|oligofructose|trehalose|isomalt", re.I)
IND_FAT = re.compile(r"hydrogenat|interesterif|fractionat|shortening", re.I)
IND_STARCH = re.compile(r"modified|pregelatini|oxidi[sz]ed|acetylated|hydroxypropyl", re.I)
PROTEIN_DAIRY = re.compile(r"whey|casein|caseinate|milk protein|lactose|permeate|lactoserum|milk mineral", re.I)
PROCESSED_MEAT = re.compile(r"mechanically separated|mechanically recovered|reformed", re.I)

# OFF additive classes -> the decoder's function keys (assets/decoder.js F)
FN = {"colour": "col", "preservative": "pre", "antioxidant": "aox", "acidity-regulator": "acd", "acid": "acd",
      "emulsifier": "emu", "thickener": "thk", "stabiliser": "thk", "gelling-agent": "gel", "sweetener": "swt",
      "humectant": "hum", "raising-agent": "rai", "anti-caking-agent": "ant", "flavour-enhancer": "fen",
      "glazing-agent": "glz", "flour-treatment-agent": "flr", "packaging-gas": "gas", "firming-agent": "fir",
      "sequestrant": "seq", "bulking-agent": "blk", "foaming-agent": "foam", "anti-foaming-agent": "foam",
      "carrier": "car", "propellant": "prop", "emulsifying-salts": "emu", "modified-starch": "mst"}

# names never used on their own: too vague to say anything useful
SKIP = {"powder", "extract", "concentrate", "preparation", "mix", "mixture", "natural", "product", "products", "food",
        "ingredient", "ingredients", "other", "various", "base", "filling", "coating", "dough", "paste", "fat", "oil",
        "flavour", "flavouring", "flavor", "flavoring", "sugar", "salt", "water", "juice", "puree", "sauce", "spices",
        "e", "x", "fond"}


def fetch(cache: Path, name: str) -> dict:
    f = cache / f"{name}.json"
    if not f.exists():
        cache.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(URL.format(name), headers={"User-Agent": "SupermarketDecoder-build/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            f.write_bytes(r.read())
    return json.loads(f.read_text(encoding="utf-8"))


def clean(s: str) -> str:
    s = unicodedata.normalize("NFC", str(s)).strip()
    s = re.sub(r"\s+", " ", s)
    return s


def ok_name(s: str) -> bool:
    return 2 < len(s) <= 60 and not re.search(r"[<>{}\[\]\\|_*#@]|https?:", s) and s.lower() not in SKIP


def main():
    cache = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.gettempdir()) / "off-taxonomies"
    ing = fetch(cache, "ingredients")
    add = fetch(cache, "additives")

    # existing E codes in assets/decoder.js (they keep their hand-written names)
    src = (ROOT / "assets" / "decoder.js").read_text(encoding="utf-8")
    known_e = set(re.findall(r'"(\d{3,4}[a-z]?)":\s*\[', src))

    # ---- extra E-numbers ----
    e_extra = {}
    e_names = {}  # lower-case name -> code, to map chemical names typed without a code
    for oid, v in add.items():
        code = (v.get("e_number") or {}).get("en", "")
        names = v.get("name") or {}
        en = names.get("en", "")
        m = re.match(r"^e?(\d{3,4}[a-z]?)", oid.split(":", 1)[1])
        if not m:
            continue
        full = m.group(1)
        def strip(n):
            return clean(re.sub(r"^E\s?\d{3,4}[a-z]*(\([ivx]+\))?\s*[-–:]\s*", "", n, flags=re.I))
        en_n, fr_n = strip(en), strip(names.get("fr", ""))
        if en_n.upper().startswith("E") and re.match(r"^E\d", en_n):
            en_n = ""
        classes = [c.strip().split(":", 1)[-1] for c in ((v.get("additives_classes") or {}).get("en", "")).split(",") if c.strip()]
        fn = next((FN[c] for c in classes if c in FN), None)
        if full not in known_e and code and en_n and full == code:
            e_extra[full] = [en_n, fn] + ([fr_n] if fr_n and fr_n.lower() != en_n.lower() else [])
        for n in (en_n, fr_n):
            if n and ok_name(n) and not re.search(r"\d", n):
                e_names.setdefault(n.lower(), full)

    # ---- ingredient names ----
    def cat_for(oid):
        best, seen, stack = None, set(), [oid]
        depth = {oid: 0}
        found = []
        while stack:
            cur = stack.pop()
            if cur in CAT_OF:
                found.append((depth[cur], RANK[cur], cur))
            for p in (ing.get(cur) or {}).get("parents", []):
                if p not in seen:
                    seen.add(p); depth[p] = depth[cur] + 1; stack.append(p)
        if not found:
            return None
        # nearest ancestor wins; ties broken by the priority list
        found.sort()
        cat = CAT_OF[found[0][2]]
        # spices filed under seeds or plants in OFF (cumin, pepper) read better as spices
        if cat in ("seed", "plant", "veg", "fruit") and any(a in ("en:spice", "en:herb") for _, _, a in found):
            cat = "herb"
        return cat

    entries = {}  # en display name -> [cat, fr, ar]
    for oid, v in ing.items():
        if (v.get("e_number") or {}).get("en"):
            continue  # additives go through the E-number path
        names = v.get("name") or {}
        en = clean(names.get("en", ""))
        if not en or not ok_name(en) or re.search(r"\d", en):
            continue
        cat = cat_for(oid)
        if not cat:
            continue
        nova = (v.get("nova") or {}).get("en")
        if cat == "fruit" and re.search(r"\bsyrup\b", en):
            cat = "sugar"
        if NEGATED.search(en):
            pass
        elif cat == "sugar" and (IND_SUGAR.search(en) or nova == "4") and not NATURAL_SYRUP.search(en):
            cat = "sugar_ind"
        elif cat == "oil" and IND_FAT.search(en):
            cat = "oil_ind"
        elif cat == "starch" and (IND_STARCH.search(en) or nova == "4"):
            cat = "starch_ind"
        elif cat == "dairy" and (PROTEIN_DAIRY.search(en) or nova == "4"):
            cat = "protein"
        elif cat in ("meat", "poultry") and PROCESSED_MEAT.search(en):
            cat = "protein"
        elif cat == "flour" and nova == "4":
            cat = "starch_ind"
        fr = clean(names.get("fr", ""))
        ar = clean(names.get("ar", ""))
        fr = fr if fr and ok_name(fr) and fr.lower() != en.lower() and not re.search(r"\d", fr) else ""
        ar = ar if ar and 1 < len(ar) <= 60 else ""
        key = en.lower()
        if key in entries:
            continue
        entries[key] = [cat, en, fr, ar]

    cat_ids = list(CATS)
    idx = {c: i for i, c in enumerate(cat_ids)}
    rows = []
    for key in sorted(entries):
        cat, en, fr, ar = entries[key]
        row = [idx[cat], en[0].lower() + en[1:] if not en[:2].isupper() else en]
        if fr or ar:
            row.append(fr)
        if ar:
            row.append(ar)
        rows.append(row)

    foods = sum(1 for r in rows if CATS[cat_ids[r[0]]]["g"] == "food")
    others = len(rows) - foods
    data = {
        "source": "Open Food Facts taxonomies (ODbL), https://world.openfoodfacts.org",
        "cats": [CATS[c] for c in cat_ids],
        "names": rows,
        "e": dict(sorted(e_extra.items(), key=lambda kv: (int(re.match(r"\d+", kv[0]).group()), kv[0]))),
        "enames": dict(sorted(e_names.items())),
        "counts": {"foods": foods, "ingredients": others, "additives": len(e_extra), "additive_names": len(e_names)},
    }
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    OUT.write_text("/* Generated by scripts/make_decoder_off.py from the Open Food Facts taxonomies (ODbL). Do not edit.\n"
                   "   Extra names for the Ingredient Decoder; assets/decoder.js only uses them for names its own rules don't know. */\n"
                   f"window.SD_DECODER_OFF = {body};\n", encoding="utf-8", newline="\n")
    print(f"{OUT.relative_to(ROOT)}: {foods} foods, {others} other ingredients, {len(e_extra)} extra E-numbers, "
          f"{len(e_names)} additive names, {OUT.stat().st_size // 1024} KB")
    by = {}
    for r in rows:
        by[cat_ids[r[0]]] = by.get(cat_ids[r[0]], 0) + 1
    print(by)


if __name__ == "__main__":
    main()
