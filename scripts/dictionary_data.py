"""Content for the Factory Dictionary (dictionary/*.html): what happens inside food factories, in plain words.

Each entry is written by hand. Rules:
  - Neutral and educational: explain what a process does and why it's used. Don't call it good or bad.
  - Every number must come from a listed source. If a source doesn't give a number, don't write one.
  - No personal stories; the site speaks as a neutral explainer.
  - Don't copy the paid guide: this section explains factory processes, the guide teaches label reading.

Fields: term, short (1 sentence), what (how it works), why (why factories do it), changes (what it changes in
the food), where (products, list), label (words seen on packs, list), related (slugs), sources ((title, url)),
episode (optional reel URL for "Seen in the factory"; "" hides the block).
French and Arabic text lives in scripts/i18n/<lang>/dictionary.py and must keep the same numbers.
"""

FAMILIES = ["heat", "structure", "drying", "living", "packaging", "measures"]

S_ECFR_PAST = ("US Code of Federal Regulations, 21 CFR 1240.61: pasteurization time and temperature table",
               "https://www.ecfr.gov/current/title-21/chapter-I/subchapter-L/part-1240/subpart-D/section-1240.61")
S_IDFA = ("International Dairy Foods Association: Pasteurization",
          "https://www.idfa.org/news-views/media-kits/milk/pasteurization")
S_UK_UHT = ("UK legislation: Dairy Products (Hygiene) Regulations 1995, Schedule 4 (UHT milk)",
            "https://legislation.gov.uk/uksi/1995/1086/schedule/4/paragraph/5/made/data.html")
S_CODEX_MILK = ("Codex Alimentarius: Code of Hygienic Practice for Milk and Milk Products (CAC/RCP 57-2004)",
                "https://www.fao.org/fileadmin/user_upload/livestockgov/documents/CXP_057e.pdf")
S_ECFR_113 = ("US Code of Federal Regulations, 21 CFR Part 113: thermally processed low-acid foods in sealed containers",
              "https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-113")
S_ECFR_131 = ("US Code of Federal Regulations, 21 CFR 131.3: definitions, ultra-pasteurized (at or above 280 °F for at least 2 seconds)",
              "https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-131/subpart-A/section-131.3")
S_FAO_BLANCH = ("FAO: Fruit and vegetable processing, chapter 9: blanching to stop enzymes",
                "https://www.fao.org/4/V5030E/V5030E0q.htm")
S_FAO_DRY = ("FAO: Preservation by reduction of water content: drying, dehydration and concentration",
             "https://www.fao.org/4/V5030E/V5030E0b.htm")
S_GUELPH_HOMOG = ("University of Guelph, Dairy Science and Technology: Homogenization of milk and milk products",
                  "https://books.lib.uoguelph.ca/dairyscienceandtechnologyebook/chapter/homogenization-of-milk-and-milk-products")
S_BRIT_HOMOG = ("Encyclopaedia Britannica: Homogenization", "https://www.britannica.com/topic/homogenization")
S_EFSA_ADD = ("EFSA: Food additives", "https://www.efsa.europa.eu/en/topics/topic/food-additives")
S_PUBMED_EXTR = ("Harper JM. Food extrusion (review), PubMed 378548", "https://pubmed.ncbi.nlm.nih.gov/378548/")
S_WSU_EXTR = ("Washington State University Extension: Food extrusion processing, an overview (FS264E)",
              "https://wpcdn.web.wsu.edu/wp-ecommerce/uploads/sites/2/product-3634-sku-FS264E.pdf")
S_FDA_PHO = ("US FDA: Final determination regarding partially hydrogenated oils (removing trans fat)",
             "https://www.fda.gov/food/food-additives-petitions/final-determination-regarding-partially-hydrogenated-oils-removing-trans-fat")
S_SPRINGER_DRY = ("Springer: Extraction, concentration and drying, using instant coffee as an example (food engineering chapter)",
                  "https://rd.springer.com/chapter/10.1007/978-981-10-0442-1_4")
S_ECFR_BRIX = ("US Code of Federal Regulations, 7 CFR 93.2: definitions, Brix (percent by weight of soluble solids)",
               "https://www.ecfr.gov/current/title-7/subtitle-B/chapter-I/subchapter-E/part-93/subpart-A/section-93.2")
S_FAO_STER = ("FAO: Fruit and vegetable processing, chapter 5: general procedures for preservation (sterilisation and canning)",
              "https://www.fao.org/4/V5030E/V5030E0e.htm")
S_EU_JUICE = ("EU Directive 2009/106/EC on fruit juices: juice from concentrate and minimum Brix values",
              "https://eur-lex.europa.eu/eli/dir/2009/106/oj")
S_CODEX_JUICE = ("Codex Alimentarius: General Standard for Fruit Juices and Nectars (CXS 247-2005)",
                 "https://www.fao.org/input/download/standards/10154/CXS_247e.pdf")
S_MB_FERM = ("Government of Manitoba: Safety of fermented foods, glossary of terms",
             "https://www.gov.mb.ca/agriculture/food-safety/education-resources/pubs/fermented-glossary.pdf")
S_FSA_MAP = ("UK Food Standards Agency: Safety and shelf life of vacuum and modified atmosphere packed chilled foods",
             "https://www.food.gov.uk/sites/default/files/media/document/the-safety-and-shelf-life-of-vacuum-and-modified-atmosphere-packed-chilled-foods-with-respect-to-non-proteolytic-clostridium-botulinum.pdf")
S_FDA_AW = ("US FDA inspection technical guide: Water activity (aw) in foods",
            "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-technical-guides/water-activity-aw-foods")
S_VT_AW = ("Virginia Cooperative Extension: Water activity of foods (FST-485)", "https://pubs.ext.vt.edu/FST/fst-485/fst-485.html")
S_FSA_DATES = ("UK Food Standards Agency: Best before and use-by dates",
               "https://www.food.gov.uk/safety-hygiene/best-before-and-use-by-dates")

TERMS = [
    # ---------------- Heat treatments ----------------
    dict(
        slug="pasteurisation", term="Pasteurisation", family="heat",
        short="Heating a food just enough to kill the germs that cause illness, then cooling it quickly.",
        what="The food, usually a liquid like milk or juice, is heated to a set temperature and held there for a set time. US dairy rules list pairs such as 63 °C for 30 minutes or 72 °C for 15 seconds: the hotter the heat, the shorter the hold. Then it is cooled straight away.",
        why="It makes the food safe to drink without cooking it fully, and it slows spoilage so it lasts longer in the fridge.",
        changes="Pasteurised milk still tastes like fresh milk and still needs the fridge. Some heat-sensitive vitamins drop a little. It is not sterile, so it keeps for days to weeks, not months.",
        where=["Fresh milk and cream", "Fruit juices in the chilled aisle", "Liquid egg and some cheeses", "Beer and some soft drinks"],
        label=["pasteurised", "pasteurized", "heat-treated"],
        related=["htst", "uht", "sterilisation", "homogenisation"],
        sources=[S_ECFR_PAST, S_IDFA],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="htst", term="HTST (high temperature, short time)", family="heat",
        short="The most common way to pasteurise milk: a quick, hot heat instead of a long, warm one.",
        what="Milk flows in a thin stream between heated metal plates, reaches at least 72 °C and is held there for at least 15 seconds in a holding tube. It then passes over cold plates. If the milk isn't hot enough, a valve sends it back to be heated again.",
        why="It treats a continuous flow of milk, so a dairy can process a lot quickly, and the short time limits the cooked taste.",
        changes="The milk tastes close to raw milk and keeps for days to weeks in the fridge.",
        where=["Fresh chilled milk", "Cream", "Milk used to make yogurt and cheese"],
        label=["pasteurised", "HTST"],
        related=["pasteurisation", "uht", "homogenisation"],
        sources=[S_ECFR_PAST, S_CODEX_MILK, S_IDFA],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="uht", term="UHT (ultra-high temperature)", family="heat",
        short="Heating a liquid far above boiling for a few seconds so that, packed sterile, it keeps without a fridge until opened.",
        what="Milk or another liquid is heated to at least 135 °C for at least 1 second, either with steam injected into it or through hot plates, then cooled. It is filled straight away into sterile cartons in a sterile area.",
        why="Together with sterile packing, it gives a product that can sit on a shelf at room temperature until it is opened.",
        changes="UHT milk has a slightly cooked, caramel-like taste. Unopened, it keeps at room temperature. Once opened, it needs the fridge like fresh milk.",
        where=["Long-life milk and cream", "Plant drinks (oat, soy, almond)", "Cartons of juice and liquid desserts", "Cooking cream"],
        label=["UHT", "long life", "ultra-heat treated"],
        related=["aseptic-filling", "sterilisation", "pasteurisation"],
        sources=[S_UK_UHT, S_CODEX_MILK],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="sterilisation", term="Sterilisation (commercial sterility)", family="heat",
        short="A heat treatment strong enough that no germ can grow in the sealed food at room temperature.",
        what="The food is heated hard enough to destroy the germs and spores that could grow in it during storage. In food factories this is called \"commercial sterility\": not every last microbe is gone, but none that remain can grow in the sealed pack.",
        why="It lets food be stored for a long time without a fridge, which is how cans, jars and long-life cartons work.",
        changes="Strong heat softens texture and can change colour and taste; canned vegetables are softer than fresh ones. Some vitamins drop, others hold up well.",
        where=["Canned vegetables, beans and fish", "Jarred sauces and soups", "Sterilised milk", "Ready meals in pouches"],
        label=["sterilised", "commercially sterile"],
        related=["retort", "uht", "aseptic-filling"],
        sources=[S_ECFR_113, S_FAO_STER],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="blanching", term="Blanching", family="heat",
        short="A short dip in hot water or steam before vegetables are frozen, canned or dried.",
        what="Vegetables are plunged into hot water or steam for a short time, then cooled fast in cold water or air.",
        why="It stops the vegetable's own enzymes, which would otherwise keep working in the freezer and slowly spoil colour, taste and texture. It also removes air and some surface germs.",
        changes="Frozen peas stay green and sweet for months because they were blanched. A little of the water-soluble vitamins can leak into the water.",
        where=["Frozen vegetables", "Canned vegetables", "Dried vegetables and soup mixes", "Some nuts (blanched almonds)"],
        label=["blanched"],
        related=["sterilisation", "freeze-drying"],
        sources=[S_FAO_BLANCH, S_FAO_DRY],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    # ---------------- Structure ----------------
    dict(
        slug="homogenisation", term="Homogenisation", family="structure",
        short="Pushing milk through a tiny gap at high pressure so the fat no longer rises to the top.",
        what="Milk is pumped at high pressure through a very narrow valve. This breaks its fat globules from up to 18 micrometres down to less than 2 micrometres, and they spread evenly through the milk.",
        why="In untreated milk the fat rises and forms a layer of cream. Smaller globules stay mixed, so every glass tastes the same.",
        changes="Homogenised milk looks whiter and feels creamier, with no cream line on top. It's a mechanical step: nothing is added.",
        where=["Most supermarket milk", "Cream and yogurt", "Ice cream mix", "Plant drinks"],
        label=["homogenised", "homogenized"],
        related=["emulsification", "pasteurisation", "htst"],
        sources=[S_GUELPH_HOMOG, S_BRIT_HOMOG],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="emulsification", term="Emulsification", family="structure",
        short="Mixing fat and water so they stay together instead of separating.",
        what="Fat and water don't mix on their own. Strong mixing breaks one into tiny droplets inside the other. An emulsifier, which has one end that likes fat and one that likes water, sits around each droplet and stops them joining up again.",
        why="It keeps products smooth and stops them splitting on the shelf: mayonnaise, spreads, sauces and many drinks would separate without it.",
        changes="It creates the smooth, creamy texture of many products. Emulsifiers can be natural ingredients like egg yolk, or additives like lecithin (E322) or mono- and diglycerides (E471).",
        where=["Mayonnaise and dressings", "Margarine and spreads", "Chocolate", "Ice cream and packaged bread"],
        label=["emulsifier", "lecithin", "E322", "E471"],
        related=["homogenisation", "hydrogenation"],
        sources=[S_EFSA_ADD, S_GUELPH_HOMOG],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="extrusion", term="Extrusion", family="structure",
        short="Cooking a dough inside a screw machine and pushing it out through a shaped hole.",
        what="Flour and water go into a barrel where a rotating screw mixes, squeezes and heats them. The cooked dough is forced out through a shaped opening called a die. In many products the sudden drop in pressure makes the water flash into steam and the dough puffs up.",
        why="One continuous machine can mix, cook and shape food in a single step, in almost any shape.",
        changes="It gives the light, crunchy puffed texture of many cereals and snacks. Extrusion is a high-temperature, short-time process, which limits losses of some nutrients.",
        where=["Breakfast cereal shapes and puffs", "Puffed corn snacks", "Dry pasta", "Textured plant protein for meat alternatives"],
        label=["puffed", "extruded", "textured vegetable protein"],
        related=["spray-drying", "emulsification"],
        sources=[S_PUBMED_EXTR, S_WSU_EXTR],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="hydrogenation", term="Hydrogenation", family="structure",
        short="Adding hydrogen to a liquid oil to make it more solid.",
        what="Oil is heated with hydrogen gas and a metal catalyst. Some of its fat molecules take up hydrogen and become more saturated, so the oil turns semi-solid or solid. If it stops part way, it is \"partially hydrogenated\"; if it goes all the way, it is \"fully hydrogenated\".",
        why="Solid fats spread, bake and stay firm at room temperature, and they keep longer without going rancid.",
        changes="Partial hydrogenation creates trans fats. In 2015 the US FDA found that partially hydrogenated oils are no longer recognised as safe, and US rules have since phased them out of foods. Fully hydrogenated oils contain very little trans fat.",
        where=["Some margarines and shortenings (older or imported products)", "Some biscuits, pastries and fried snacks", "Fully hydrogenated fats in baking blends"],
        label=["hydrogenated", "partially hydrogenated", "hardened fat"],
        related=["emulsification"],
        sources=[S_FDA_PHO],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    # ---------------- Drying and concentrating ----------------
    dict(
        slug="spray-drying", term="Spray-drying", family="drying",
        short="Spraying a liquid as a fine mist into hot air so it dries into powder in seconds.",
        what="A concentrated liquid is sprayed through a nozzle or spinning disc into a tall chamber of hot air. The tiny droplets lose their water almost at once and fall as powder. The powder is often clumped into granules afterwards so it dissolves more easily.",
        why="It turns a liquid into a light powder that is cheap to store and ship and keeps for a long time.",
        changes="Some aroma escapes with the heat, which is why spray-dried instant coffee tastes different from freeze-dried. The powder must be kept dry once opened.",
        where=["Powdered milk and infant formula", "Instant coffee", "Powdered drinks and soups", "Flavourings"],
        label=["powder", "dried", "instant"],
        related=["freeze-drying", "concentration", "water-activity"],
        sources=[S_SPRINGER_DRY, S_FAO_DRY],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="freeze-drying", term="Freeze-drying", family="drying",
        short="Freezing a food, then removing its ice as vapour under a vacuum.",
        what="The food is frozen solid, then placed in a vacuum chamber. With very low pressure and gentle warming, the ice turns straight into vapour without melting first. This is called sublimation.",
        why="It removes water without high heat, so it keeps more of the aroma, colour and shape than hot-air drying.",
        changes="Freeze-dried food is very light and crisp and soaks water back up quickly. The process is slower and more expensive, so the products often cost more.",
        where=["Freeze-dried instant coffee granules", "Fruit pieces in cereals", "Camping meals", "Some soup and herb mixes"],
        label=["freeze-dried"],
        related=["spray-drying", "water-activity", "blanching"],
        sources=[S_SPRINGER_DRY, S_FAO_DRY],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="concentration", term="Concentration (evaporation)", family="drying",
        short="Removing part of the water from a liquid to make it thicker and smaller.",
        what="The liquid is heated, usually under a partial vacuum so it boils at a lower temperature, and part of its water evaporates. Juice concentrate, condensed milk and tomato paste are made this way.",
        why="Less water means less weight to transport and store. For juice, water is added back later in the country where it is sold.",
        changes="Some fresh aroma is lost during evaporation; juice makers often collect it and add it back. Juice made this way is labelled \"from concentrate\".",
        where=["Juice \"from concentrate\"", "Tomato paste and purée", "Condensed and evaporated milk", "Fruit syrups"],
        label=["from concentrate", "concentrated", "evaporated"],
        related=["brix", "spray-drying", "water-activity"],
        sources=[S_FAO_DRY, S_CODEX_JUICE, S_EU_JUICE],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    # ---------------- Living processes ----------------
    dict(
        slug="fermentation", term="Fermentation", family="living",
        short="Letting helpful microbes change a food by feeding on its sugars.",
        what="Yeasts, bacteria or moulds are allowed to grow in a food under controlled conditions. They use its sugars and produce acids, gas, alcohol or flavour compounds that change the food.",
        why="It preserves food, because the acids or alcohol stop many spoilage germs, and it creates flavours and textures that can't be made any other way.",
        changes="Milk becomes yogurt or cheese, dough rises into bread, cabbage becomes sauerkraut. Fermented foods taste sour, tangy or deep compared with the original.",
        where=["Yogurt, kefir and cheese", "Bread and sourdough", "Soy sauce, vinegar and pickles", "Salami and fermented drinks"],
        label=["fermented", "cultured", "live cultures"],
        related=["lactic-cultures"],
        sources=[S_MB_FERM],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="lactic-cultures", term="Lactic cultures (starter cultures)", family="living",
        short="Selected bacteria added on purpose to start a fermentation.",
        what="Instead of waiting for wild microbes, the factory adds a measured dose of chosen lactic acid bacteria to warm milk or another food. They turn sugar into lactic acid, which thickens milk into yogurt and gives the sour taste.",
        why="Known cultures give the same taste and texture every time and ferment faster and more safely than wild ones.",
        changes="The acid makes the food thicker and tangier and helps it keep. In some yogurts the bacteria are still alive when you eat them; others are heated after fermenting.",
        where=["Yogurt and fermented milks", "Cheese and sour cream", "Some pickles and sourdough"],
        label=["live cultures", "lactic ferments", "cultures"],
        related=["fermentation", "pasteurisation"],
        sources=[S_MB_FERM],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    # ---------------- Preservation and packaging ----------------
    dict(
        slug="modified-atmosphere-packaging", term="Modified atmosphere packaging (MAP)", family="packaging",
        short="Replacing the air inside a pack with a chosen mix of gases to slow spoilage.",
        what="Before the pack is sealed, the air inside is flushed out and replaced with a mix of gases, usually carbon dioxide, nitrogen and sometimes oxygen. The pack is then sealed with a film that keeps the mix in.",
        why="Carbon dioxide slows the growth of many spoilage germs and nitrogen fills the space without reacting, so chilled food stays fresh for longer.",
        changes="MAP doesn't replace the fridge: these foods still need to be kept cold and eaten by their date. Once opened, the gas escapes and the food spoils at a normal pace.",
        where=["Bagged salad", "Fresh meat and fish trays", "Sliced cheese and cooked meats", "Fresh pasta and sandwiches"],
        label=["packaged in a protective atmosphere"],
        related=["aseptic-filling", "shelf-life", "water-activity"],
        sources=[S_FSA_MAP],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="aseptic-filling", term="Aseptic filling", family="packaging",
        short="Filling an already sterile product into sterile packs in a germ-free area.",
        what="The food and the packaging are sterilised separately. The product is usually given a UHT treatment. The two are then brought together and sealed in a sterile chamber, so no germ can get in during filling.",
        why="Combined with UHT treatment, it gives a commercially sterile product that keeps at room temperature without being heated again in the pack.",
        changes="The food gets less heat than a can heated after sealing, so the taste changes less. It is how long-life cartons of milk, juice and soup are made.",
        where=["Long-life milk and plant drink cartons", "Juice cartons", "Soups and sauces in cartons", "Fruit purée pouches"],
        label=["UHT", "long life"],
        related=["uht", "sterilisation", "retort"],
        sources=[S_CODEX_MILK, S_ECFR_113, S_UK_UHT],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="water-activity", term="Water activity (aw)", family="packaging",
        short="A measure of how much of a food's water is free for germs to use.",
        what="Water activity runs from 0 to 1. Pure water is 1. Sugar, salt and drying \"lock up\" water so microbes can't use it, which lowers the number even if the food still contains some water.",
        why="It is one of the main tools for making food keep without a fridge. US canning rules use 0.85 as a line: a low-acid food with a water activity above 0.85 needs a full heat treatment when it is sealed in a can or jar.",
        changes="It explains why honey, jam, dried fruit, crackers and salami keep at room temperature while fresh meat and milk don't. Moulds and yeasts can still grow at lower values than bacteria.",
        where=["Jam and honey", "Dried fruit and crackers", "Cured meats", "Cereal bars and biscuits"],
        label=["store in a dry place"],
        related=["spray-drying", "freeze-drying", "concentration"],
        sources=[S_ECFR_113, S_FDA_AW, S_VT_AW, S_FAO_DRY],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="retort", term="Retort processing (canning)", family="packaging",
        short="Heating food after it is sealed in its can, jar or pouch, inside a giant pressure cooker.",
        what="The food is filled into cans, jars or pouches and sealed. The closed packs then go into a retort, a large pressure vessel where steam or hot water under pressure heats them for a calculated time. For low-acid foods like vegetables, the heat is often between 116 and 121 °C.",
        why="It makes low-acid foods like vegetables, beans, fish and meat commercially sterile, so the sealed pack keeps for years.",
        changes="The long heating softens texture and gives canned food its typical cooked taste. Because the pack is sealed first, nothing can get back in until it is opened.",
        where=["Canned beans, vegetables and soups", "Canned tuna and sardines", "Ready meals in pouches", "Pet food cans"],
        label=["canned", "sterilised"],
        related=["sterilisation", "aseptic-filling", "blanching"],
        sources=[S_ECFR_113, S_FAO_STER],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    # ---------------- Measures ----------------
    dict(
        slug="brix", term="Brix (°Bx)", family="measures",
        short="A measure of how much dissolved sugar and other solids are in a liquid.",
        what="One degree Brix means about 1 gram of dissolved solids, mostly sugars, in 100 grams of liquid. It is measured with a refractometer, which reads how much the liquid bends light.",
        why="Factories use it to check ripeness, sweetness and the strength of juices, jams and syrups. For juice made from concentrate, EU rules set a minimum Brix: for apple juice it is 11.2.",
        changes="It's a quality check, not a processing step. It helps make sure water added back to concentrate brings the juice back to normal strength, not weaker.",
        where=["Fruit juices and nectars", "Jams and fruit spreads", "Soft drinks and syrups", "Tomato products"],
        label=["°Brix", "from concentrate"],
        related=["concentration"],
        sources=[S_ECFR_BRIX, S_EU_JUICE, S_CODEX_JUICE],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
    dict(
        slug="shelf-life", term="Shelf life (use-by and best before)", family="measures",
        short="How long a food stays safe and at its best, shown on the pack as a date.",
        what="Manufacturers test how long a product keeps under the storage conditions on the label. They then print one of two dates. A use-by date is about safety. A best before date is about quality.",
        why="It tells shops and shoppers when to sell, eat or throw away the food, and it sets the storage rules, like keeping it in the fridge.",
        changes="After a use-by date, don't eat the food even if it looks and smells fine. After a best before date it is usually still safe, but taste and texture may not be at their best. Either date only holds if storage instructions are followed.",
        where=["Use-by: fresh meat, fish, milk and ready meals", "Best before: tins, dried, frozen and snack foods"],
        label=["use by", "best before", "best before end (BBE)"],
        related=["modified-atmosphere-packaging", "water-activity", "pasteurisation"],
        sources=[S_FSA_DATES],
        episode="",  # reel URL ("Seen in the factory"); empty until the owner sends one
    ),
]

BY_SLUG = {t["slug"]: t for t in TERMS}

# Heat-treatment chart (dictionary pages): (label key, °C, hold time text key). Values from S_ECFR_PAST, S_IDFA, S_UK_UHT.
# Every page that shows the heat chart also lists these sources under it (rule 4).
CHART_SOURCES = [S_ECFR_PAST, S_ECFR_131, S_UK_UHT]
HEAT_CHART = [("vat", 63, "t_vat"), ("htst", 72, "t_htst"), ("up", 138, "t_up"), ("uht", 135, "t_uht")]
