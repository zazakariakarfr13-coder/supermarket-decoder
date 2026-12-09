"""Product of the week (weekly/index.html): one everyday product a week, with the label words decoded.

The queue was approved by the owner on 2026-12-09. Rules:
  - Generic products only (no brands). Neutral: explain what each word means; never call the product good or bad.
  - Each `decode` row is (word on the pack, short explanation, link) and the link goes to the site page that
    explains it in full, with sources: "dictionary/<slug>", "additives/<slug>" or "how-its-made/<slug>".
  - No numbers in the text (E-codes are names, not figures): the linked page carries the sourced detail.
  - `start` is the Monday the week begins (ISO date). The browser shows the latest week whose start <= today.
French and Arabic text lives in scripts/i18n/<lang>/weekly.py.
"""

WEEKS = [
    dict(
        start="2026-12-14", slug="uht-milk", product="Long-life (UHT) milk", icon="🥛",
        summary="A carton of milk that keeps on a shelf until it is opened. Three label words explain how.",
        decode=[
            ("UHT", "The milk was heated far above boiling for a very short time, then cooled. Together with sterile packing, this lets it keep outside the fridge until it is opened.", "dictionary/uht"),
            ("Homogenised", "The fat was broken into tiny droplets, so no layer of cream forms on top.", "dictionary/homogenisation"),
            ("Long life", "The milk was filled into a sterile carton in a germ-free area, so no germ can get in during filling.", "dictionary/aseptic-filling"),
        ],
        see="how-its-made/milk", reel="",
    ),
    dict(
        start="2026-12-21", slug="orange-juice", product="Orange juice from concentrate", icon="🍊",
        summary="Juice that travelled as a thick concentrate and got its water back later. Here is what the words mean.",
        decode=[
            ("From concentrate", "Water was taken out of the juice so it was smaller to ship, then added back later, usually in the country where it is sold.", "dictionary/concentration"),
            ("Pasteurised", "The juice was heated just enough to kill the germs that cause illness, then cooled quickly.", "dictionary/pasteurisation"),
            ("Behind the label: Brix", "A measure checked in the factory: it shows whether the water added back brings the juice to its normal strength.", "dictionary/brix"),
        ],
        see="", reel="",
    ),
    dict(
        start="2026-12-28", slug="sliced-bread", product="Packaged sliced bread", icon="🍞",
        summary="Why a packaged loaf stays soft for longer than bakery bread, and what its date means.",
        decode=[
            ("Emulsifier: E471", "Mono- and diglycerides of fatty acids. They hold fat and water together and slow staling, so the crumb stays soft for longer.", "additives/e471"),
            ("Best before", "A date about quality, not safety: after it, the bread is usually still safe to eat but may not be at its best.", "dictionary/shelf-life"),
        ],
        see="", reel="",
    ),
    dict(
        start="2027-01-04", slug="bagged-salad", product="Bagged salad", icon="🥗",
        summary="Salad leaves in a sealed bag. The words on the bag are about the air inside it and the date.",
        decode=[
            ("Packaged in a protective atmosphere", "The air in the bag was replaced with a mix of gases that slows spoilage.", "dictionary/modified-atmosphere-packaging"),
            ("Keep refrigerated", "The gas mix doesn't replace the fridge: the leaves still need to be kept cold. Once the bag is opened, the gas escapes and the leaves spoil at the normal rate.", "dictionary/modified-atmosphere-packaging"),
            ("Use by", "A safety date: don't eat the salad after it, even if it looks and smells fine.", "dictionary/shelf-life"),
        ],
        see="", reel="",
    ),
    dict(
        start="2027-01-11", slug="canned-chickpeas", product="Canned chickpeas", icon="🥫",
        summary="Chickpeas that keep for years in a closed can. The secret is heating them after the can is sealed.",
        decode=[
            ("Canned", "The chickpeas were sealed in the can first, then heated under pressure in a retort, so the closed can keeps for years.", "dictionary/retort"),
            ("Behind the label: commercially sterile", "Not every germ is gone, but none that is left can grow in the sealed can at room temperature.", "dictionary/sterilisation"),
            ("Once opened, keep in the fridge", "The seal is what keeps germs out. Once the can is opened, that protection is gone, so follow the storage advice on the label.", "dictionary/retort"),
        ],
        see="", reel="",
    ),
    dict(
        start="2027-01-18", slug="sliced-ham", product="Sliced cooked ham", icon="🥓",
        summary="Why ham is pink, what the gas in the pack does, and what its date means.",
        decode=[
            ("Preservative: E250", "Sodium nitrite. It protects cured meats against the bacterium behind botulism, and it is why ham is pink instead of grey.", "additives/e250"),
            ("Packaged in a protective atmosphere", "The air in the pack was replaced with a mix of gases that slows spoilage; the pack still needs the fridge.", "dictionary/modified-atmosphere-packaging"),
            ("Use by", "A safety date: don't eat the ham after it, even if it looks and smells fine.", "dictionary/shelf-life"),
        ],
        see="", reel="",
    ),
    dict(
        start="2027-01-25", slug="chocolate-milk", product="Chocolate milk drink", icon="🍫",
        summary="A long-life chocolate drink where the cocoa doesn't sink to the bottom. Three words explain it.",
        decode=[
            ("Stabiliser: carrageenan (E407)", "Carrageenan comes from red seaweed. It binds with milk proteins; in chocolate milk it keeps the cocoa from sinking to the bottom.", "additives/e407"),
            ("UHT", "The drink was heated far above boiling for a very short time and packed in a sterile carton, so the closed carton keeps outside the fridge.", "dictionary/uht"),
            ("Homogenised", "The fat was broken into tiny droplets, so no layer of cream forms on top.", "dictionary/homogenisation"),
        ],
        see="how-its-made/milk", reel="",
    ),
    dict(
        start="2027-02-01", slug="diet-cola", product="Diet cola", icon="🥤",
        summary="Sweet with almost no calories, and the same brown in every bottle. The additive codes you may see on a diet cola label.",
        decode=[
            ("Sweetener: E951", "Aspartame. It is so sweet that a tiny amount replaces a lot of sugar, with almost no calories.", "additives/e951"),
            ("Colour: E150d", "Caramel colour. It gives the same brown colour in every bottle and, at the amounts used, adds almost no taste.", "additives/e150d"),
            ("Contains a source of phenylalanine", "Aspartame contains phenylalanine, which people with the genetic condition PKU can't process. The warning is for them.", "additives/e951"),
        ],
        see="", reel="",
    ),
]

BY_SLUG = {w["slug"]: w for w in WEEKS}
