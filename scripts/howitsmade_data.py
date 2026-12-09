"""Content for How It's Made (how-its-made/*.html): how a supermarket product is made, step by step.

Each entry is written by hand. Rules (same as the Factory Dictionary):
  - Neutral and educational: explain what each step does and why. Don't call it good or bad.
  - Every number must come from a source listed for that process and be in docs/content/verified-sources.md.
    A step that states a number (in its text or its label line) names the source with `numbers_source`
    (an index into `sources`). If no source gives a number, write the step without one.
  - Small-scale FAO manuals describe village or farm practice; say so when a number comes from one.
  - No personal stories; don't copy the paid guide.
  - Every hard or technical word links to its Factory Dictionary entry, written inline as [word](slug).
    A step's Dictionary chips (`terms`) are computed from these links.

Fields: slug, title, product, short (1 sentence, no links), intro (2-3 sentences), steps (list of dict(name,
text, label=optional "On the label" line, numbers_source=index or None)), variants ((label, Dictionary slug),
optional), sources ((title, url)), episode (optional reel URL; "" hides the block).
French and Arabic text lives in scripts/i18n/<lang>/howitsmade.py and must keep the same numbers and links.
"""
import re

from dictionary_data import (S_CGC_MILL, S_CODEX_FLOUR, S_CODEX_MILK, S_EU_COFFEE, S_FAO_DRY, S_FAO_EXTRACT,
                             S_FAO_SSFP9, S_FAO_T9, S_FAO_T10, S_FAO_VILLAGE, S_FAO_WHEAT, S_KSU_TEMPER,
                             S_SPRINGER_DRY)

S_FAO_MILK_PRES = ("FAO Dairy Production and Products: Milk preservation (cooling after milking)",
                   "https://www.fao.org/dairy-production-products/processing/milk-preservation/en")
S_FAO_MILK_TEST = ("FAO Dairy Production and Products: Quality and testing",
                   "https://www.fao.org/dairy-production-products/products/quality-and-testing/en")
S_CODEX_BUTTER = ("Codex Alimentarius: Standard for Butter (CXS 279-1971)",
                  "https://www.fao.org/input/download/standards/170/CXS_279e.pdf")
S_CODEX_FERM = ("Codex Alimentarius: Standard for Fermented Milks (CXS 243-2003)",
                "https://www.fao.org/input/download/standards/400/CXS_243e.pdf")
S_ECFR_FLOUR = ("US Code of Federal Regulations, 21 CFR 137.105: flour",
                "https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-137/section-137.105")
S_FAO_COFFEE = ("FAO and Royal Project Foundation: Global perspectives in coffee quality improvement (R. Viani, 2001)",
                "https://www.fao.org/4/x6938e/x6938e08.htm")

LINK = re.compile(r"\[([^\]]+)\]\(([a-z0-9-]+)\)")


def links(text: str) -> list[str]:
    """Dictionary slugs linked in `text`, in order."""
    return [m.group(2) for m in LINK.finditer(text or "")]


def plain(text: str) -> str:
    """`text` without link markup."""
    return LINK.sub(r"\1", text or "")


S = dict  # one step

PROCESSES = [
    dict(
        slug="milk", title="Milk: from farm to carton", product="Milk", icon="🥛",
        short="How raw milk becomes the pasteurised or long-life milk on the shelf, step by step, from the farm tank to the carton.",
        intro="Milk is cooled on the farm, tested at the dairy, then separated, brought back to a set fat level, [homogenised](homogenisation) and heat-treated. Fresh milk gets a short, gentle heat; long-life milk gets a much stronger one. Each step explains a word you may see on the carton.",
        steps=[
            S(name="Cooling on the farm",
              text="Milk leaves the cow warm. Germs in it are held back only for the first 3 to 4 hours after milking, so the milk is cooled in a farm tank. Cooling it to 4 °C within that time keeps its original quality.",
              numbers_source=0),
            S(name="Collection and testing",
              text="A tanker collects the milk and takes it to the dairy. Before it is accepted, it is checked by smell, taste and sight. Quick tests follow: a small sample is boiled to see if it curdles (milk that is going sour does), and a floating gauge called a lactometer measures how dense the milk is.",
              numbers_source=None),
            S(name="Filtering and cooling at the dairy",
              text="The dairy pumps the milk through a filter, which removes larger dirt particles, and over a plate cooler, then into a storage tank.",
              numbers_source=None),
            S(name="Separating the cream",
              text="A [separator](centrifugal-separation) spins the milk very fast. The cream, which holds the fat, comes out of one pipe and the skim milk out of another. Cream can have 35 to 70% fat; skim milk has less than 0.1%. Some separators also remove dirt.",
              numbers_source=3),
            S(name="Standardising the fat level",
              text="Part of the cream is mixed back into the skim milk until the fat level is exactly right. This is called [standardisation](standardisation). Whole milk has 3 to 5% fat and low-fat milk 1.5 to 1.8%; the extra cream goes to make cream and butter.",
              label="Names like whole, low-fat or skimmed milk, and the fat figure in the nutrition table, are set at this step.",
              numbers_source=3),
            S(name="Homogenisation",
              text="The milk is [homogenised](homogenisation): it is pushed at high pressure through very small openings, which breaks the fat into much smaller droplets. The cream then no longer rises to the top. The milk is heat-treated straight after this step.",
              label="'Homogenised' on the pack means the fat is spread evenly through the milk. No fat is removed.",
              numbers_source=3),
            S(name="Pasteurisation",
              text="The most common method is [HTST](htst). The milk flows in a thin, fast stream through a [heat exchanger](htst) (stacked metal plates), then through a holding tube. The Codex hygiene code sets the minimum: every drop must get the same effect as 72 °C for 15 seconds, or 63 °C for 30 minutes in a tank. To save energy, the hot milk leaving the plates warms the cold milk coming in. A lab test on a natural milk enzyme (alkaline phosphatase) then checks that the heating was enough.",
              label="'Pasteurised' means this heat was used. The milk is not sterile, so it still needs the fridge.",
              numbers_source=1),
            S(name="Or: UHT for long-life milk",
              text="For long-life milk the heat is much stronger: [UHT](uht) treatment is normally between 135 and 150 °C, held just long enough to make the milk [commercially sterile](sterilisation). The heat is applied by mixing steam straight into the milk or through hot plates. The milk is then filled into sterile cartons in a germ-free area ([aseptic filling](aseptic-filling)).",
              label="'UHT' or 'long-life' milk keeps at room temperature until it is opened; after that it goes in the fridge like fresh milk.",
              numbers_source=1),
            S(name="Filling and storage",
              text="Fresh milk is filled into bottles, cartons or pouches and kept cold. A small-scale FAO guide gives [pasteurised](pasteurisation) milk a [shelf life](shelf-life) of 2 to 3 days at 4 °C; factory milk may carry a different date.",
              label="Follow the date and the storage line on the pack ('keep refrigerated', 'once opened, use within…').",
              numbers_source=4),
        ],
        variants=[("UHT (long-life) milk", "uht")],
        sources=[S_FAO_MILK_PRES, S_CODEX_MILK, S_FAO_MILK_TEST, S_FAO_T9, S_FAO_SSFP9],
        episode="",
    ),
    dict(
        slug="butter", title="Butter: from cream to block", product="Butter", icon="🧈",
        short="How cream is churned into butter, step by step, and what the rules say butter must contain.",
        intro="Butter is mostly milk fat with a little water held inside it. The Codex standard says butter has at least 80% milk fat and at most 16% water. Making it means turning cream inside out: from fat drops in water to water drops in fat (an [emulsion](emulsification) of water in fat).",
        steps=[
            S(name="Separating the cream",
              text="A [separator](centrifugal-separation) takes the cream off the milk. A small-scale FAO guide [churns](churning) cream of about 40% fat.",
              numbers_source=4),
            S(name="Pasteurising the cream",
              text="The cream is [pasteurised](pasteurisation). Because of its high fat content, cream needs more heat than milk: the Codex hygiene code sets at least 75 °C for 15 seconds, against 72 °C for milk.",
              numbers_source=3),
            S(name="Cooling and ripening",
              text="For sweet cream butter, the hot cream is cooled as low as possible. For cultured (sour cream) butter, it is ripened: a small-scale FAO guide heats the cream to 80 to 90 °C, cools it to 18 °C, adds about 50 ml of [starter culture](lactic-cultures) for every 1 l of cream and leaves it for 24 hours at 18 °C. The bacteria sour the cream and add flavour.",
              label="'Cultured' or 'lactic' butter is made from soured cream; the cultures may appear in the ingredients.",
              numbers_source=4),
            S(name="Churning",
              text="The cream is beaten in a [churn](churning). This breaks the [emulsion](emulsification) of fat in water: the fat clumps into small butter grains, and a thin liquid called buttermilk is drained off. In the same small-scale FAO guide, churning takes 15 to 60 minutes, and 1 l of cream gives about 300 to 400 g of butter.",
              numbers_source=4),
            S(name="Washing",
              text="The butter grains are rinsed in clean water to wash away the last of the buttermilk, which would make the butter spoil sooner. A small-scale FAO guide adds about the same weight of water as there was buttermilk.",
              numbers_source=None),
            S(name="Salting (or not)",
              text="Salt is worked in for salted butter; unsalted butter skips this step. A small-scale FAO guide uses about 10 g of salt for every 1 kg of butter.",
              label="Codex lets butter be labelled 'salted' or 'unsalted', following each country's rules.",
              numbers_source=4),
            S(name="Working",
              text="The butter is kneaded (worked) until it is smooth and the water is spread in tiny drops all through the fat. The finished butter is a water-in-oil [emulsion](emulsification). The Codex standard sets at least 80% milk fat, at most 16% water and at most 2% other milk solids.",
              label="Codex allows only milk products, salt, starter cultures and drinking water as ingredients of butter.",
              numbers_source=0),
            S(name="Packing and storage",
              text="The butter is shaped into blocks or tubs and wrapped. A small-scale FAO guide stores butter below 10 °C.",
              label="Check the date and 'keep refrigerated' on the pack ([shelf life](shelf-life)).",
              numbers_source=1),
        ],
        variants=[],
        sources=[S_CODEX_BUTTER, S_FAO_SSFP9, S_FAO_VILLAGE, S_CODEX_MILK, S_FAO_T10],
        episode="",
    ),
    dict(
        slug="yogurt", title="Yogurt: from milk to pot", product="Yogurt", icon="🥣",
        short="How milk becomes yogurt, step by step: heating the milk, adding the cultures, a few warm hours and then a cold finish.",
        intro="Yogurt is milk [fermented](fermentation) by two kinds of bacteria. The Codex standard names them: Streptococcus thermophilus and Lactobacillus delbrueckii subsp. bulgaricus. They turn milk sugar into lactic acid, which thickens the milk and gives yogurt its tangy taste.",
        steps=[
            S(name="Preparing the milk",
              text="The milk's fat level is set ([standardisation](standardisation)). The Codex standard also allows yogurt to be made from milk products, such as milk powder mixed back with drinking water.",
              label="Milk powder or skimmed milk powder in the ingredients comes from this step.",
              numbers_source=None),
            S(name="Heating the milk",
              text="The milk is heated to kill unwanted germs, so the yogurt bacteria can grow without competition ([pasteurisation](pasteurisation)). A small-scale FAO guide heats it to 70 °C for 15 to 20 minutes.",
              numbers_source=2),
            S(name="Cooling to a warm temperature",
              text="The milk is cooled to a warm temperature where the yogurt bacteria work well. An FAO guide for village dairies uses between 42 and 45 °C.",
              numbers_source=1),
            S(name="Adding the cultures",
              text="The [starter culture](lactic-cultures), made of the two yogurt bacteria, is added. The same village guide adds about 1%.",
              numbers_source=1),
            S(name="Set or stirred",
              text="Here the path splits. Set yogurt is poured into its pots now, so it thickens in the pot. Stirred yogurt stays in a big tank (a vat), thickens there and is stirred smooth before it is packed.",
              numbers_source=None),
            S(name="Incubation",
              text="The milk is kept warm so the bacteria can grow: this is [incubation](incubation). In the same village guide, it is kept between 42 and 45 °C for 2 to 5 hours. The bacteria turn milk sugar into lactic acid ([fermentation](fermentation)), and the milk thickens into yogurt.",
              numbers_source=1),
            S(name="Reaching the right sourness",
              text="[Fermentation](fermentation) stops when the yogurt is sour enough. The Codex standard sets minimums for yogurt: at least 0.6% acidity (counted as lactic acid) and at least 2.7% milk protein.",
              numbers_source=0),
            S(name="Cooling and storing",
              text="The yogurt is cooled quickly, which slows the bacteria down, and kept cold. A small-scale FAO guide stores it at 4 °C and gives it a [shelf life](shelf-life) of 3 to 8 days below 10 °C.",
              numbers_source=2),
            S(name="Live or heat-treated",
              text="In most yogurt the bacteria stay alive: the Codex standard asks for at least 10 million starter bacteria per gram until the date on the pot. Some yogurts are heated after fermenting so they keep longer; then the bacteria are no longer alive, and the standard allows thickeners such as gelatine and starch.",
              label="Look for 'live cultures' or 'heat-treated after fermentation'. Fruit, sugar and flavourings are listed in flavoured yogurts.",
              numbers_source=0),
        ],
        variants=[],
        sources=[S_CODEX_FERM, S_FAO_VILLAGE, S_FAO_SSFP9],
        episode="",
    ),
    dict(
        slug="wheat-flour", title="Wheat flour: from grain to bag", product="Wheat flour", icon="🌾",
        short="How a mill turns wheat grains into white or wholemeal flour, step by step, and what the 'extraction rate' of a flour means.",
        intro="A wheat grain has a hard outer skin (the bran), a small germ, and a soft white inside called the endosperm. By weight, an FAO guide counts about 83% endosperm, 5% germ, and 10% seed coat plus 2% aleurone layer, which together make the bran. White flour is mostly the endosperm; wholemeal flour keeps the whole grain.",
        steps=[
            S(name="Cleaning",
              text="The wheat is cleaned before it is milled. In the Canadian Grain Commission's test mill, a dockage tester first removes impurities such as stones, straw and other seeds, then a scourer rubs off dust and dirt. US rules describe flour as made from cleaned wheat.",
              numbers_source=None),
            S(name="Conditioning (tempering)",
              text="Water is mixed into the clean grain. This is called [conditioning, or tempering](tempering). It softens the white inside and toughens the bran, so the bran comes off in large flakes instead of breaking into specks. A Kansas State University guide says mixers can add 5 to 7% water in one go. Harder, higher-protein or colder wheat needs longer.",
              numbers_source=4),
            S(name="Resting",
              text="The damp grain rests in bins so the water can soak evenly into each grain. The Canadian Grain Commission's test mill usually rests it overnight, for at least 18 hours, and finds the result is the same for any total time between 12 and 48 hours. The target moisture depends on the wheat: 16.4% for a hard bread wheat, 14.5% for a soft white wheat.",
              numbers_source=5),
            S(name="Break rolls",
              text="The grain passes between pairs of steel rollers with grooves (corrugated rolls) that turn at different speeds. They break the grain open and scrape the white inside off the bran. This is [roller milling](roller-milling); the Canadian Grain Commission's test mill uses 3 break passages.",
              numbers_source=5),
            S(name="Sifting between the rolls",
              text="After each pass, sifters (stacks of shaking sieves) sort the pieces by size: fine flour is taken out, coarse pieces with bran go to the next break roll, and clean pieces of white inside go on to be ground finer.",
              numbers_source=None),
            S(name="Reduction rolls",
              text="Smooth rollers grind the clean pieces of white inside into fine flour. The Canadian Grain Commission's test mill uses 3 reduction passages, then a final sifter separates the last flour from the bran.",
              numbers_source=5),
            S(name="Final sifting and checks",
              text="The flour streams are blended and sifted. The Codex standard lists 98% or more of wheat flour passing through a 212-micron sieve, and at most 15.5% moisture.",
              numbers_source=0),
            S(name="Extraction rate",
              text="The share of the grain that ends up as flour is the [extraction rate](extraction-rate). An FAO guide says industrial milling generally gives 72 to 74% flour. Removing only the coarsest bran for whole-wheat flour can give up to 90%, and milling the whole grain, as in South Asia, 99% or more. The rest, about 25 to 30%, is mill feed (bran, germ and other parts).",
              label="'Wholemeal' or 'whole wheat' flour keeps (almost) all the grain; white flour has a lower extraction rate.",
              numbers_source=1),
            S(name="Treating and packing",
              text="Some flour gets small amounts of [flour treatment agents](flour-treatment-agents), which change how the dough behaves. The Codex standard lists them with limits, for example ascorbic acid (vitamin C) up to 300 mg/kg. It also allows malt, vital wheat gluten, and soy or legume flour, and leaves added vitamins and minerals to each country's law. The flour is then packed in bags.",
              label="Look for 'flour treatment agent' followed by a name, and for added nutrients such as iron or vitamins in fortified flour.",
              numbers_source=0),
            S(name="What is left",
              text="The mill feed goes mostly to animal feed. Advanced mills also sell bran, wheat germ and wheat germ oil as products of their own.",
              numbers_source=None),
        ],
        variants=[],
        sources=[S_CODEX_FLOUR, S_FAO_WHEAT, S_ECFR_FLOUR, S_FAO_EXTRACT, S_KSU_TEMPER, S_CGC_MILL],
        episode="",
    ),
    dict(
        slug="instant-coffee", title="Instant coffee: from bean to powder", product="Instant coffee", icon="☕",
        short="How roasted coffee becomes a powder that dissolves in hot water, step by step: brewing, concentrating and then drying.",
        intro="Instant (soluble) coffee is coffee that has been brewed at a factory and then dried. An FAO paper from 2001 says a little less than 20% of the world's coffee goes into soluble coffee. It is sold as a powder, or in some places as a liquid.",
        steps=[
            S(name="Roasting",
              text="Green coffee beans are roasted. EU rules define coffee extract as made from roasted coffee beans.",
              numbers_source=None),
            S(name="Grinding",
              text="The roasted beans are ground, so the water can reach more of the coffee.",
              numbers_source=None),
            S(name="Brewing (extraction)",
              text="The ground coffee is brewed with hot water in large vessels, making a strong liquid coffee. This is [extraction](extraction). Under EU rules, water must be the only liquid used, and no acid or base may be added to break the coffee down.",
              numbers_source=None),
            S(name="Removing the grounds",
              text="The used grounds are separated from the liquid. EU rules say the extract may keep only the parts of the coffee that dissolve and its aroma, plus coffee oils and the few insoluble bits that are technically impossible to remove.",
              numbers_source=None),
            S(name="Concentrating",
              text="Part of the water is removed so the liquid coffee is thicker and quicker to dry ([concentration](concentration)).",
              numbers_source=None),
            S(name="Drying: spray or freeze",
              text="The coffee is dried in one of two ways. [Spray-drying](spray-drying) sprays it into hot air, making a fine powder. [Freeze-drying](freeze-drying) freezes it and removes the ice under a vacuum at a low temperature; it keeps more of the aroma than spray-drying.",
              label="'Freeze-dried' on the jar names this drying method.",
              numbers_source=None),
            S(name="What the rules ask",
              text="EU rules set how much coffee solids each form must contain: at least 95% for dried coffee extract (the powder), 70 to 85% for a paste and 15 to 55% for a liquid. Only the liquid may have added sugars, up to 12%.",
              label="Plain instant coffee lists only coffee: the powder may contain nothing that did not come from extracting the coffee.",
              numbers_source=3),
            S(name="Purity checks",
              text="Labs can check that soluble coffee is pure coffee by measuring certain sugars in it. The FAO paper gives the maximum found in pure coffee: about 2.1% total glucose and 0.4% total xylose.",
              numbers_source=0),
            S(name="Packing",
              text="The powder is packed in airtight jars or sachets, because it takes up moisture from the air (see [water activity](water-activity)).",
              numbers_source=None),
        ],
        variants=[("Spray-drying", "spray-drying"), ("Freeze-drying", "freeze-drying")],
        sources=[S_FAO_COFFEE, S_SPRINGER_DRY, S_FAO_DRY, S_EU_COFFEE],
        episode="",
    ),
]

for _p in PROCESSES:  # Dictionary chips (and "Appears in" on term pages) come from the inline links
    for _s in _p["steps"]:
        _s["terms"] = list(dict.fromkeys(links(_s["text"]) + links(_s.get("label", ""))))

BY_SLUG = {p["slug"]: p for p in PROCESSES}
