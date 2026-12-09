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

FAMILIES = ["heat", "structure", "drying", "living", "packaging", "measures", "lab"]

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

# Shared with How It's Made (scripts/howitsmade_data.py imports these).
S_FAO_T9 = ("FAO Small-Scale Dairy Farming Manual, Technology Unit 9: Milk treatment (includes how large plants work)",
            "https://www.fao.org/4/t1265e/t1265e11.htm")
S_FAO_SSFP9 = ("FAO: Small-scale food processing, chapter 9: milk and dairy products",
               "https://www.fao.org/4/x5434e/x5434e0d.htm")
S_FAO_VILLAGE = ("FAO: Village milk processing (cream, butter and yoghurt)", "https://www.fao.org/4/T0045E/T0045E04.htm")
S_FAO_T10 = ("FAO Small-Scale Dairy Farming Manual, Technology Unit 10.2: Butter", "https://www.fao.org/4/t1265e/t1265e13.htm")
S_CODEX_FLOUR = ("Codex Alimentarius: Standard for Wheat Flour (CXS 152-1985)",
                 "https://www.fao.org/input/download/standards/50/CXS_152e.pdf")
S_FAO_WHEAT = ("FAO INPhO: Wheat, post-harvest operations (milling)",
               "https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_WHEAT.pdf")
S_FAO_EXTRACT = ("FAO: Food composition tables for international use, flour extraction rates (classic table, 1953)",
                 "https://www.fao.org/4/x5557e/x5557e0g.htm")
S_KSU_TEMPER = ("Kansas State University Extension: Wheat tempering, mixer alternatives (MF3076, 2013)",
                "https://bookstore.ksre.ksu.edu/pubs/mf3076.pdf")
S_CGC_MILL = ("Canadian Grain Commission: Milling for quality evaluation of new wheat lines (laboratory mill)",
              "https://www.canada.ca/en/grain-commission/services/science/research-papers-reports/milling-evaluation-new-wheat-lines.html")
S_CODEX_FERM = ("Codex Alimentarius: Standard for Fermented Milks (CXS 243-2003)",
                "https://www.fao.org/input/download/standards/400/CXS_243e.pdf")
S_CODEX_BUTTER = ("Codex Alimentarius: Standard for Butter (CXS 279-1971)",
                  "https://www.fao.org/input/download/standards/170/CXS_279e.pdf")
S_FAO_MILK_TEST = ("FAO Dairy Production and Products: Quality and testing",
                   "https://www.fao.org/dairy-production-products/products/quality-and-testing/en")
S_EU_COFFEE = ("EU Directive 1999/4/EC on coffee extracts and chicory extracts, Annex (definitions)",
               "https://legislation.gov.uk/eudr/1999/4/annex/data.htm")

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
        short="Heating a liquid far above boiling for a few seconds so it keeps for months without a fridge.",
        what="Milk or another liquid is heated to at least 135 °C for at least 1 second, either with steam injected into it or through hot plates, then cooled. It is filled straight away into sterile cartons in a sterile area.",
        why="Together with sterile packing, it gives a product that can sit on a shelf at room temperature until it is opened.",
        changes="UHT milk has a slightly cooked, caramel-like taste. Unopened, it keeps for months. Once opened, it needs the fridge like fresh milk.",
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
        related=["emulsification", "pasteurisation", "htst", "centrifugal-separation"],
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
        related=["homogenisation", "hydrogenation", "churning"],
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
        related=["brix", "spray-drying", "water-activity", "extraction"],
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
        related=["lactic-cultures", "incubation"],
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
        related=["fermentation", "pasteurisation", "incubation"],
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
    # ---------------- Added for How It's Made (2026-12-09) ----------------
    dict(
        slug="centrifugal-separation", term="Centrifugal separation (separator)", family="structure",
        short="Spinning milk very fast so the cream, which holds the fat, comes away from the skim milk.",
        what="Milk flows into a bowl that spins very fast. The spinning pulls the heavier skim milk and the lighter cream apart, and each leaves through its own pipe. Some separators also throw out dirt. An FAO guide says a small hand separator treats 60 to 200 litres of milk an hour; factory machines are much bigger.",
        why="It is the fastest way to take the cream off milk: to make cream and butter, and to set the fat level of every kind of milk.",
        changes="Nothing is added or heated; the fat is only moved. Cream can have 35 to 70% fat, while skim milk has less than 0.1%.",
        where=["Skimmed and semi-skimmed milk", "Cream", "Butter", "Low-fat yogurt and cheese"],
        label=["skimmed", "semi-skimmed", "cream"],
        related=["standardisation", "homogenisation", "churning"],
        sources=[S_FAO_T9],
        episode="",
    ),
    dict(
        slug="standardisation", term="Standardisation (fat level)", family="measures",
        short="Mixing cream back into skim milk so every batch has exactly the fat level on the label.",
        what="After a separator splits milk into cream and skim milk, part of the cream is added back into the skim milk flow until the fat level is right. The rest of the cream is used for other products. An FAO guide gives whole milk 3 to 5% fat, low-fat milk 1.5 to 1.8% and skim milk less than 0.1%.",
        why="Milk from farms changes from cow to cow and season to season. Standardising gives the same product every time and matches the fat figure printed on the pack.",
        changes="The milk keeps the same taste every day. Only the fat level changes; whole, low-fat and skim milk come from the same raw milk.",
        where=["Whole, semi-skimmed and skimmed milk", "Milk for yogurt and cheese", "Cream with a set fat level"],
        label=["whole milk", "semi-skimmed", "skimmed", "fat %"],
        related=["centrifugal-separation", "homogenisation", "pasteurisation"],
        sources=[S_FAO_T9],
        episode="",
    ),
    dict(
        slug="churning", term="Churning", family="structure",
        short="Beating cream until its fat clumps together into butter and the liquid buttermilk runs off.",
        what="Cream is fat drops spread in water. In a churn the cream is beaten or tumbled, which breaks this emulsion: the fat drops stick together into butter grains and a thin liquid, buttermilk, separates. In a small-scale FAO guide, churning takes 15 to 60 minutes and 1 l of cream gives about 300 to 400 g of butter.",
        why="It is the step that turns cream into butter. The grains are then washed, salted or not, and worked into a smooth block.",
        changes="Cream (fat in water) becomes butter (water in fat). The buttermilk takes away most of the water and milk sugar.",
        where=["Butter", "Buttermilk"],
        label=["butter", "churned", "buttermilk"],
        related=["emulsification", "centrifugal-separation", "lactic-cultures"],
        sources=[S_FAO_T10, S_FAO_SSFP9],
        episode="",
    ),
    dict(
        slug="incubation", term="Incubation", family="living",
        short="Keeping a food warm for hours so the added bacteria can grow and ferment it.",
        what="Milk with starter culture added is held at the temperature where the bacteria grow best, until it is sour and thick enough. An FAO guide for village dairies incubates yogurt between 42 and 45 °C for 2 to 5 hours. Then the yogurt is cooled to slow the bacteria down.",
        why="The right warmth and time give the same sourness and texture in every batch.",
        changes="The bacteria turn milk sugar into lactic acid, so the milk thickens and turns tangy.",
        where=["Yogurt", "Fermented milks", "Sour cream"],
        label=["fermented", "live cultures"],
        related=["fermentation", "lactic-cultures"],
        sources=[S_FAO_VILLAGE, S_FAO_SSFP9],
        episode="",
    ),
    dict(
        slug="tempering", term="Conditioning (tempering) of wheat", family="structure",
        short="Adding water to clean wheat and letting it rest before milling, so the bran and the flour part separate well.",
        what="A mixer adds a measured amount of water to the grain; a Kansas State University guide says mixers can add 5 to 7% water in one go. The wheat then rests in bins while the water soaks in. The Canadian Grain Commission's test mill rests it for at least 18 hours, aiming for 16.4% moisture in hard bread wheat and 14.5% in soft white wheat.",
        why="The water softens the white inside of the grain and toughens the bran. The bran then comes off in large flakes, and the rollers use less power.",
        changes="Flour gets fewer bran specks, a lighter colour and a lower ash content. Harder, higher-protein or colder wheat needs longer to condition.",
        where=["White and brown flour", "Semolina"],
        label=["wheat flour"],
        related=["roller-milling", "extraction-rate"],
        sources=[S_KSU_TEMPER, S_CGC_MILL],
        episode="",
    ),
    dict(
        slug="roller-milling", term="Roller milling", family="structure",
        short="Grinding grain step by step between pairs of steel rollers and sifting it after each pass.",
        what="Grooved (corrugated) break rolls open the grain and scrape the white inside off the bran. Sifters sort the pieces by size after each pass. Smooth reduction rolls then grind the clean pieces into fine flour. The Canadian Grain Commission's test mill uses 3 break and 3 reduction passages.",
        why="An FAO guide says roller milling was developed to separate the white inside of the grain from the bran as cleanly as possible.",
        changes="White flour is mostly the white inside (endosperm). Wholemeal flour puts the bran and germ back, or keeps them.",
        where=["White flour", "Semolina", "Bran and wheat germ"],
        label=["wheat flour", "plain flour", "wholemeal"],
        related=["tempering", "extraction-rate"],
        sources=[S_CGC_MILL, S_FAO_WHEAT, S_KSU_TEMPER],
        episode="",
    ),
    dict(
        slug="extraction-rate", term="Extraction rate (flour)", family="measures",
        short="The share of the grain, in percent, that ends up as flour.",
        what="A mill weighs the flour it gets from a known weight of clean wheat. An FAO guide says industrial milling generally gives 72 to 74% flour; whole-wheat flour can reach 90%, and milling the whole grain 99% or more. A classic FAO table puts wholemeal at about 100% and white flour at less than 80%.",
        why="It tells bakers and buyers how much of the grain is in the flour, and so how white or brown it is.",
        changes="A lower extraction rate means whiter flour with less bran and germ. The rest, called mill feed (about 25 to 30% in white flour milling), goes mostly to animal feed.",
        where=["White flour", "Wholemeal and brown flour", "Bran"],
        label=["wholemeal", "whole wheat", "white flour"],
        related=["roller-milling", "tempering"],
        sources=[S_FAO_WHEAT, S_FAO_EXTRACT, S_CGC_MILL],
        episode="",
    ),
    dict(
        slug="flour-treatment-agents", term="Flour treatment agents", family="structure",
        short="Small amounts of substances added to flour to change how its dough behaves.",
        what="They are mixed into flour at the mill. The Codex wheat flour standard lists them with maximum levels, for example ascorbic acid (vitamin C) up to 300 mg/kg and L-cysteine up to 90 mg/kg. It also lists enzymes, and optional ingredients such as malt and vital wheat gluten.",
        why="Bakeries want dough that behaves the same every day: rising well, stretching or staying soft, depending on the product.",
        changes="They change the strength or softness of the dough and the volume of the bread. Which ones are allowed differs between countries.",
        where=["Bread flour", "Flour for industrial bread and biscuits"],
        label=["flour treatment agent", "ascorbic acid", "enzymes", "wheat gluten"],
        related=["roller-milling", "extraction-rate"],
        sources=[S_CODEX_FLOUR],
        episode="",
    ),
    dict(
        slug="extraction", term="Extraction (with water)", family="drying",
        short="Dissolving the flavour and colour out of a plant, such as roasted coffee, into hot water.",
        what="Ground roasted coffee is brewed with hot water in large vessels, and the strong liquid is drawn off. The used grounds are then separated. EU rules for coffee extract say water must be the only liquid used, and no acid or base may be added to break the coffee down.",
        why="It is the first step of instant coffee and other extracts: everything that can dissolve goes into the water, ready to be concentrated and dried.",
        changes="The extract carries the parts of the coffee that dissolve, plus its aroma and coffee oils. EU rules set dried coffee extract at no less than 95% coffee solids.",
        where=["Instant coffee", "Liquid coffee and coffee concentrates", "Tea and herbal extracts"],
        label=["coffee extract", "instant coffee", "soluble coffee"],
        related=["concentration", "spray-drying", "freeze-drying"],
        sources=[S_EU_COFFEE],
        episode="",
    ),
    # ---------------- Lab tests (2026-12-09) ----------------
    dict(
        slug="alkaline-phosphatase-test", term="Alkaline phosphatase test", family="lab",
        short="A quick lab test that shows whether milk was heated enough to be pasteurised.",
        what="Alkaline phosphatase is an enzyme found naturally in raw milk. Pasteurisation heat destroys it, so pasteurised milk should give a negative result when it is tested straight after heating. The Codex hygiene code takes a very low level (below 10 µg of p-nitrophenol per ml) as proof that the milk was pasteurised correctly and not mixed with raw milk.",
        why="Dairies and inspectors use it to check that every batch was heated enough. The Codex code calls it the most appropriate way to verify pasteurisation.",
        changes="It changes nothing in the milk; it is only a check. The test must be done right after heating, because the enzyme can become active again in some products such as cream and cheese.",
        where=["Pasteurised milk", "Cream", "Milk used for cheese"],
        label=["pasteurised"],
        related=["pasteurisation", "htst", "lactometer"],
        sources=[S_CODEX_MILK, S_FAO_SSFP9],
        episode="",
    ),
    dict(
        slug="lactometer", term="Lactometer (milk density test)", family="lab",
        short="A floating glass gauge that measures how dense milk is, one of the first checks when milk arrives at the dairy.",
        what="The lactometer (a type of hydrometer) is dropped into a sample of milk. How deep it sinks shows the milk's density (specific gravity). The FAO lists it among the reception tests, with smell, taste and sight checks, the clot-on-boiling test and acidity tests.",
        why="An unusual density is a warning sign. An FAO guide says the reading can help detect adulteration, such as water added to the milk.",
        changes="It changes nothing in the milk; it only decides whether the dairy accepts it.",
        where=["Milk collection centres", "Dairy reception"],
        label=["raw milk"],
        related=["titratable-acidity", "alkaline-phosphatase-test", "standardisation"],
        sources=[S_FAO_MILK_TEST, S_FAO_SSFP9, S_FAO_T9],
        episode="",
    ),
    dict(
        slug="titratable-acidity", term="Titratable acidity", family="lab",
        short="How much acid a food contains, measured by adding a base drop by drop until a colour changes.",
        what="In an FAO method, 20 ml of milk gets 8 to 10 drops of phenolphthalein, a colour indicator. A weak sodium hydroxide solution (0.1N) is added drop by drop until the milk stays pink. The amount used, multiplied by 5, gives the result in ml per 100 ml of milk.",
        why="For fresh milk, a high result means the milk is going sour: the FAO method calls normal milk 17 to 21 ml per 100 ml. For yogurt, it shows the fermentation went far enough: the Codex standard asks for at least 0.6% acidity, counted as lactic acid.",
        changes="It changes nothing in the food; it is a check on freshness or on fermentation.",
        where=["Raw milk at the dairy", "Yogurt and fermented milks", "Cheese making"],
        label=["lactic acid"],
        related=["lactometer", "fermentation", "lactic-cultures"],
        sources=[S_FAO_T9, S_CODEX_FERM, S_FAO_MILK_TEST],
        episode="",
    ),
    dict(
        slug="cfu", term="CFU (colony-forming units)", family="lab",
        short="The unit labs use to count live microbes: each one that can grow makes a visible spot (a colony) on a lab dish.",
        what="A sample is diluted and spread on a growth medium. After incubation, each living cell that can multiply grows into a colony, and the colonies are counted. Results are given as CFU per gram or per ml. The Codex standard for fermented milks uses it: yogurt must hold at least 10 million CFU of its starter bacteria per gram until its date.",
        why="It shows how many live microbes a food has: enough live cultures in yogurt, or too many unwanted germs in a hygiene check.",
        changes="It changes nothing in the food. The Codex minimum must still be met at the date on the pot, after storage as the label says.",
        where=["Yogurt and fermented milks", "Probiotic products", "Hygiene checks of milk and water"],
        label=["live cultures", "CFU"],
        related=["lactic-cultures", "incubation", "fermentation"],
        sources=[S_CODEX_FERM, S_FAO_SSFP9],
        episode="",
    ),
    dict(
        slug="moisture-content", term="Moisture content", family="lab",
        short="How much water a food contains, as a percentage of its weight.",
        what="A common way is to weigh a sample, dry it in an oven and weigh it again: the weight lost is the water. The Canadian Grain Commission dries 10 grams of grain for 1 hour at 130 °C. Results are often compared on a fixed moisture basis, such as 14% for flour yields.",
        why="Water decides how long a dry food keeps and how much of what you pay for is water. Rules set limits: the Codex standard allows at most 15.5% moisture in wheat flour and at most 16% water in butter.",
        changes="It changes nothing in the food; it is a check. How freely that water can move also matters for keeping: see water activity.",
        where=["Flour and grain", "Butter", "Milk powder and instant coffee", "Dried fruit"],
        label=["moisture", "water"],
        related=["water-activity", "tempering", "ash-content"],
        sources=[S_CGC_MILL, S_CODEX_FLOUR, S_CODEX_BUTTER],
        episode="",
    ),
    dict(
        slug="ash-content", term="Ash content (flour)", family="lab",
        short="What is left when a flour sample is burnt: the minerals. It shows how much bran is in the flour.",
        what="A weighed sample is burnt at a very high temperature until only a grey powder, the ash, is left; it is weighed and given as a percentage. Bran holds more minerals than the white inside of the grain, so more bran means more ash. The Canadian Grain Commission's test mill aims for about 0.49% ash in its bread-wheat flour.",
        why="Millers and bakers use it as a measure of how white and refined a flour is. Wheat that is conditioned too dry gives more ground-up bran, so more ash.",
        changes="It changes nothing in the flour; it is a check. Lower-ash flour is whiter; wholemeal flour has more ash.",
        where=["White and wholemeal flour", "Semolina"],
        label=["flour type", "wholemeal"],
        related=["extraction-rate", "tempering", "moisture-content"],
        sources=[S_CGC_MILL, S_KSU_TEMPER, S_CODEX_FLOUR],
        episode="",
    ),
]

BY_SLUG = {t["slug"]: t for t in TERMS}

# Heat-treatment chart (dictionary pages): (label key, °C, hold time text key). Values from S_ECFR_PAST, S_IDFA, S_UK_UHT.
# Every page that shows the heat chart also lists these sources under it (rule 4).
CHART_SOURCES = [S_ECFR_PAST, S_ECFR_131, S_UK_UHT]
HEAT_CHART = [("vat", 63, "t_vat"), ("htst", 72, "t_htst"), ("up", 138, "t_up"), ("uht", 135, "t_uht")]
