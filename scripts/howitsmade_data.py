"""Content for How It's Made (how-its-made/*.html): how a supermarket product is made, step by step.

Each entry is written by hand. Rules (same as the Factory Dictionary):
  - Neutral and educational: explain what each step does and why. Don't call it good or bad.
  - Every number must come from a source listed for that process and be in docs/content/verified-sources.md.
    A step that states a number names the source with `numbers_source` (an index into `sources`).
    If no source gives a number, write the step without one.
  - Small-scale FAO manuals describe village or farm practice; say so when a number comes from one.
  - No personal stories; don't copy the paid guide.

Fields: slug, title, product, short (1 sentence), intro (2-3 sentences), steps (list of dict(name, text,
terms=[Dictionary slugs], numbers_source=index or None)), variants ((label, Dictionary slug), optional),
sources ((title, url)), episode (optional reel URL; "" hides the block).
French and Arabic text will live in scripts/i18n/<lang>/howitsmade.py and must keep the same numbers.
"""

from dictionary_data import S_CODEX_MILK, S_FAO_DRY, S_SPRINGER_DRY

S_FAO_MILK_PRES = ("FAO Dairy Production and Products: Milk preservation (cooling after milking)",
                   "https://www.fao.org/dairy-production-products/processing/milk-preservation/en")
S_FAO_MILK_TEST = ("FAO Dairy Production and Products: Quality and testing",
                   "https://www.fao.org/dairy-production-products/products/quality-and-testing/en")
S_FAO_T9 = ("FAO Small-Scale Dairy Farming Manual, Technology Unit 9: Milk treatment (includes how large plants work)",
            "https://www.fao.org/4/t1265e/t1265e11.htm")
S_FAO_SSFP9 = ("FAO: Small-scale food processing, chapter 9: milk and dairy products",
               "https://www.fao.org/4/x5434e/x5434e0d.htm")
S_CODEX_BUTTER = ("Codex Alimentarius: Standard for Butter (CXS 279-1971)",
                  "https://www.fao.org/input/download/standards/170/CXS_279e.pdf")
S_FAO_VILLAGE = ("FAO: Village milk processing (cream, butter and yoghurt)", "https://www.fao.org/4/T0045E/T0045E04.htm")
S_FAO_T10 = ("FAO Small-Scale Dairy Farming Manual, Technology Unit 10.2: Butter", "https://www.fao.org/4/t1265e/t1265e13.htm")
S_CODEX_FERM = ("Codex Alimentarius: Standard for Fermented Milks (CXS 243-2003)",
                "https://www.fao.org/input/download/standards/400/CXS_243e.pdf")
S_CODEX_FLOUR = ("Codex Alimentarius: Standard for Wheat Flour (CXS 152-1985)",
                 "https://www.fao.org/input/download/standards/50/CXS_152e.pdf")
S_FAO_WHEAT = ("FAO INPhO: Wheat, post-harvest operations (milling)",
               "https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_WHEAT.pdf")
S_ECFR_FLOUR = ("US Code of Federal Regulations, 21 CFR 137.105: flour",
                "https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-137/section-137.105")
S_FAO_EXTRACT = ("FAO: Food composition tables for international use, flour extraction rates (classic table, 1953)",
                 "https://www.fao.org/4/x5557e/x5557e0g.htm")
S_FAO_COFFEE = ("FAO and Royal Project Foundation: Global perspectives in coffee quality improvement (R. Viani, 2001)",
                "https://www.fao.org/4/x6938e/x6938e08.htm")

PROCESSES = [
    dict(
        slug="milk", title="Milk: from farm to carton", product="Milk", icon="🥛",
        short="How raw milk becomes the pasteurised or long-life milk on the shelf, step by step, from the farm tank to the carton.",
        intro="Milk is cooled on the farm, checked at the dairy, then separated, mixed back to a set fat level, homogenised and heat-treated. Fresh milk gets a short, gentle heat; long-life milk gets a much stronger one.",
        steps=[
            dict(name="Cooling on the farm",
                 text="Milk leaves the cow warm. Cooling it to 4 °C within the first 3 to 4 hours after milking keeps its original quality.",
                 terms=[], numbers_source=0),
            dict(name="Collection and testing",
                 text="A tanker collects the milk. At the dairy it is checked by smell and sight, and tested for sourness and density, before it is accepted.",
                 terms=[], numbers_source=None),
            dict(name="Separating and standardising",
                 text="A spinning separator (a centrifuge) splits the cream from the skim milk, and can also remove dirt. Part of the cream is then added back, so every batch has the same fat level.",
                 terms=[], numbers_source=None),
            dict(name="Homogenisation",
                 text="The milk is homogenised. This breaks the fat into much smaller droplets, so the cream no longer rises to the top.",
                 terms=["homogenisation"], numbers_source=None),
            dict(name="Pasteurisation",
                 text="The most common method is HTST: the milk flows through a heat exchanger, is held at 72 °C for 15 seconds, then cooled. The hot milk warms the cold milk coming in, which saves energy.",
                 terms=["pasteurisation", "htst"], numbers_source=1),
            dict(name="Or: UHT for long-life milk",
                 text="For long-life milk, the heat is much stronger: usually between 135 and 150 °C, by mixing in steam or by hot plates. The milk is then filled into sterile cartons in a germ-free area.",
                 terms=["uht", "aseptic-filling"], numbers_source=1),
            dict(name="Filling",
                 text="Fresh milk is filled into bottles, cartons or pouches. It still needs the fridge; UHT milk keeps at room temperature until it is opened.",
                 terms=["shelf-life"], numbers_source=None),
        ],
        variants=[("UHT (long-life) milk", "uht")],
        sources=[S_FAO_MILK_PRES, S_CODEX_MILK, S_FAO_MILK_TEST, S_FAO_T9, S_FAO_SSFP9],
        episode="",
    ),
    dict(
        slug="butter", title="Butter: from cream to block", product="Butter", icon="🧈",
        short="How cream is churned into butter, step by step, and what the rules say butter must contain.",
        intro="Butter is mostly milk fat with a little water held inside it. The Codex standard says butter has at least 80% milk fat and at most 16% water. Making it means turning cream inside out: from fat drops in water to water drops in fat.",
        steps=[
            dict(name="Separating the cream",
                 text="A separator takes the cream off the milk. A small-scale FAO guide churns cream of about 40% fat.",
                 terms=[], numbers_source=4),
            dict(name="Heating and cooling the cream",
                 text="The cream is pasteurised, then cooled. For cultured butter, lactic cultures are added at this stage.",
                 terms=["pasteurisation", "lactic-cultures"], numbers_source=None),
            dict(name="Churning",
                 text="The cream is beaten in a churn. This breaks up the mix of fat and water: the fat clumps into small butter grains, and a thin liquid called buttermilk is drained off.",
                 terms=["emulsification"], numbers_source=None),
            dict(name="Washing",
                 text="The butter grains can be rinsed with clean water to wash away the last of the buttermilk.",
                 terms=[], numbers_source=None),
            dict(name="Salting (or not)",
                 text="Salt is worked in for salted butter; unsalted butter skips this step. A small-scale FAO guide uses about 10 g of salt for every 1 kg of butter.",
                 terms=[], numbers_source=4),
            dict(name="Working and packing",
                 text="The butter is kneaded until it is smooth and easy to spread. The finished butter is a water-in-oil emulsion. It is then shaped and wrapped.",
                 terms=["emulsification"], numbers_source=None),
        ],
        variants=[],
        sources=[S_CODEX_BUTTER, S_FAO_SSFP9, S_FAO_VILLAGE, S_CODEX_MILK, S_FAO_T10],
        episode="",
    ),
    dict(
        slug="yogurt", title="Yogurt: from milk to pot", product="Yogurt", icon="🥣",
        short="How milk becomes yogurt, step by step: heating the milk, adding the cultures, a few warm hours and then a cold finish.",
        intro="Yogurt is milk fermented by two kinds of bacteria. The Codex standard names them: Streptococcus thermophilus and Lactobacillus delbrueckii subsp. bulgaricus. They turn milk sugar into lactic acid, which thickens the milk and gives yogurt its tangy taste.",
        steps=[
            dict(name="Preparing the milk",
                 text="The milk's fat level is adjusted, then the milk is heated. A small-scale FAO guide heats it to 70 °C for 15 to 20 minutes.",
                 terms=["pasteurisation"], numbers_source=2),
            dict(name="Cooling to a warm temperature",
                 text="The milk is cooled to a warm temperature where the yogurt bacteria work well. An FAO guide for village dairies uses between 42 and 45 °C.",
                 terms=[], numbers_source=1),
            dict(name="Adding the cultures",
                 text="The starter culture, made of the two yogurt bacteria, is added. The same village guide adds about 1%.",
                 terms=["lactic-cultures"], numbers_source=1),
            dict(name="Incubation",
                 text="In the same village guide, the milk is kept between 42 and 45 °C for 2 to 5 hours. The bacteria make lactic acid, and the milk thickens into yogurt.",
                 terms=["fermentation", "lactic-cultures"], numbers_source=1),
            dict(name="Cooling and storing",
                 text="The yogurt is cooled and kept cold; a small-scale FAO guide stores it at 4 °C.",
                 terms=["shelf-life"], numbers_source=2),
            dict(name="Set or stirred",
                 text="Set yogurt is poured into its pots before incubation, so it thickens in the pot. Stirred yogurt thickens in a big tank, is stirred smooth, then packed.",
                 terms=[], numbers_source=None),
        ],
        variants=[],
        sources=[S_CODEX_FERM, S_FAO_VILLAGE, S_FAO_SSFP9],
        episode="",
    ),
    dict(
        slug="wheat-flour", title="Wheat flour: from grain to bag", product="Wheat flour", icon="🌾",
        short="How a mill turns wheat grains into white or wholemeal flour, step by step, and what the 'extraction rate' of a flour means.",
        intro="A wheat grain has a hard outer skin (the bran), a small germ, and a soft white inside called the endosperm. White flour is mostly the endosperm; wholemeal flour keeps the whole grain.",
        steps=[
            dict(name="Cleaning",
                 text="The wheat is cleaned before it is milled. US rules describe flour as made by grinding and sifting cleaned wheat.",
                 terms=[], numbers_source=None),
            dict(name="Conditioning",
                 text="A little water is added to the clean grain. This makes it easier to separate the bran and the germ from the white inside.",
                 terms=[], numbers_source=None),
            dict(name="Roller milling",
                 text="The grain passes between rollers. Roller milling was developed to separate the white inside of the grain from the bran as cleanly as possible.",
                 terms=[], numbers_source=None),
            dict(name="Sifting",
                 text="Sieves sort the ground pieces by size. The Codex standard lists 98% or more of wheat flour passing through a 212-micron sieve, and US rules ask for the same.",
                 terms=[], numbers_source=0),
            dict(name="Extraction rate",
                 text="The share of the grain that ends up as flour is called the extraction rate, and it depends on the mill. A classic FAO table puts wholemeal at about 100% and white flour at less than 80%.",
                 terms=[], numbers_source=3),
            dict(name="What is left",
                 text="The leftovers, called mill feed (bran, germ and other parts), are about 25 to 30% of the grain.",
                 terms=[], numbers_source=1),
        ],
        variants=[],
        sources=[S_CODEX_FLOUR, S_FAO_WHEAT, S_ECFR_FLOUR, S_FAO_EXTRACT],
        episode="",
    ),
    dict(
        slug="instant-coffee", title="Instant coffee: from bean to powder", product="Instant coffee", icon="☕",
        short="How roasted coffee becomes a powder that dissolves in hot water, step by step: brewing, concentrating and then drying.",
        intro="Instant (soluble) coffee is coffee that has been brewed at a factory and then dried. An FAO paper from 2001 says a little less than 20% of the world's coffee goes into soluble coffee. It is sold as a powder, or in some places as a liquid.",
        steps=[
            dict(name="Roasting and grinding",
                 text="Green coffee beans are roasted, then ground.",
                 terms=[], numbers_source=None),
            dict(name="Brewing (extraction)",
                 text="The ground coffee is brewed with hot water in large vessels, making a strong liquid coffee.",
                 terms=[], numbers_source=None),
            dict(name="Concentrating",
                 text="Part of the water is removed so the liquid coffee is thicker and quicker to dry.",
                 terms=["concentration"], numbers_source=None),
            dict(name="Drying: spray or freeze",
                 text="The coffee is dried in one of two ways. Spray-drying sprays it into hot air, making a fine powder. Freeze-drying freezes it and removes the ice under a vacuum; it keeps more of the aroma than spray-drying.",
                 terms=["spray-drying", "freeze-drying"], numbers_source=None),
            dict(name="Packing",
                 text="The powder is packed in airtight jars or sachets, because it takes up moisture from the air.",
                 terms=["water-activity"], numbers_source=None),
        ],
        variants=[("Spray-drying", "spray-drying"), ("Freeze-drying", "freeze-drying")],
        sources=[S_FAO_COFFEE, S_SPRINGER_DRY, S_FAO_DRY],
        episode="",
    ),
]

BY_SLUG = {p["slug"]: p for p in PROCESSES}
