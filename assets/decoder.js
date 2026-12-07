/* Ingredient Decoder: parsing, matching and rendering (moved from decoder/index.html, unchanged). */
(function () {
  // Words come from assets/decoder-text.<lang>.js (window.SD_DECODER_TEXT): one map keyed by the English text,
  // for both interface sentences (templates with {placeholders}) and data (names, explanations). English is built in.
  var TX = window.SD_DECODER_TEXT || null;
  function L(en, v) {
    var t = (TX && TX.text && TX.text[en]) || en;
    return v ? t.replace(/\{(\w+)\}/g, function (m, k) { return k in v ? v[k] : m; }) : t;
  }
  // data strings (names, explanations) are keyed by a short hash of the English text: decoder-data.<lang>.js
  function fnv(str) { var h = 0x811c9dc5; for (var i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return ("0000000" + h.toString(16)).slice(-8); }
  function tr(en) {
    if (!en || !TX) return en;
    return (TX.text && TX.text[en]) || (TX.data && TX.data[fnv(en)]) || en;
  }
  "use strict";

  /* ---------- Example labels (typical, not specific brands) ---------- */
  var SAMPLES = {
    bar: "Oat flakes (25%), glucose syrup, milk chocolate (12%) (sugar, cocoa butter, whole milk powder, cocoa mass, emulsifier: soy lecithin), palm fat, humectant: glycerol, dextrose, flavouring.",
    bread: "Wheat flour (with calcium, iron, niacin, thiamin), water, yeast, salt, soya flour, preservative: calcium propionate, emulsifiers: E471, E472e, rapeseed oil, flour treatment agent: ascorbic acid.",
    cola: "Carbonated water, sugar, colour: caramel E150d, acid: phosphoric acid, natural flavourings including caffeine.",
    yog: "Yoghurt (milk), sugar, strawberry (7%), modified maize starch, concentrated lemon juice, flavourings, stabiliser: pectin, colour: carmine. May contain traces of nuts.",
    nuts: "Peanuts (96%), sunflower oil, salt.",
    plain: "Pasteurised whole milk, live cultures (Streptococcus thermophilus, Lactobacillus bulgaricus)."
  };

  /* ---------- Spelling tolerance ----------
     Labels (and people) spell things many ways: French packs, US/UK spellings, typos.
     norm() maps them to the English words the lists below use. Matching only: the
     name shown in the results stays exactly as typed. Order matters (specific first). */
  var FIX = [
    // common English typos / variants
    [/\bantioxy?dants?\b|\banti-oxy?dants?\b/g, "antioxidant"], [/\bpreser?vitives?\b|\bpreservant\b/g, "preservative"],
    [/\bemulsif(y|i)?ers?\b|\bemulsifer\b/g, "emulsifier"], [/\bsweetn?ers?\b/g, "sweetener"], [/\bstabil(is|iz)ors?\b/g, "stabiliser"],
    [/\bthickn(er|ers)\b/g, "thickener"], [/\bcarr?ag(h)?eenan|\bcarr?ageen(a|e)n\b|\bcarr?agh?enan\b/g, "carrageenan"],
    [/maltodextrine?s?/g, "maltodextrin"], [/\bdextrines?\b/g, "dextrin"], [/\blecith?ines?\b/g, "lecithin"], [/\bxanthane?\b/g, "xanthan"],
    [/\bglycerine?\b/g, "glycerol"], [/\bhydrolyz/g, "hydrolys"], [/\bautolyz/g, "autolys"], [/\bflavor/g, "flavour"], [/\bcolou?rants?\b|\bmatieres? colorantes?\b/g, "colour"], [/\bcolor/g, "colour"], [/\bcarmin\b/g, "carmine"], [/\bcochenille\b/g, "cochineal"],
    [/\bsulfit/g, "sulphit"], [/\bsulfur\b/g, "sulphur"], [/\bfiber/g, "fibre"], [/\bgelatin\b/g, "gelatine"], [/\baspartam\b/g, "aspartame"],
    [/\bvitamine?s?\b/g, "vitamin"], [/\bmonosodium glutamat\b/g, "monosodium glutamate"], [/\bno\.?\s?(\d)/g, "no $1"],
    // French: additive functions
    [/agents? de traitement de la farine/g, "flour treatment agent"], [/exhausteurs? de gouts?/g, "flavour enhancer"],
    [/(correcteurs?|regulateurs?) d'?acidite/g, "acidity regulator"], [/poudres? a lever|agents? levants?|poudre levante/g, "raising agent"],
    [/anti-?agglomerants?/g, "anti-caking agent"], [/agents? d'enrobage/g, "glazing agent"], [/agents? de charge/g, "bulking agent"],
    [/sels? de fonte/g, "emulsifying salts"], [/gaz d'emballage/g, "packaging gas"], [/\bagents? conservateurs?\b|\bconservateurs?\b|\bconservateur\b/g, "preservative"],
    [/\bmatieres? colorantes?\b|\bcolorants?\b/g, "colour"], [/\bemulsifiants?\b/g, "emulsifier"], [/\bepaississants?\b/g, "thickener"],
    [/\bstabilisants?\b/g, "stabiliser"], [/\bgelifiants?\b/g, "gelling agent"], [/\bedulcorants?\b/g, "sweetener"], [/\bacidifiants?\b/g, "acidifier"],
    [/\baffermissants?\b/g, "firming agent"], [/\bhumectants?\b/g, "humectant"], [/\bsequestrants?\b/g, "sequestrant"],
    [/\baromes? naturels?\b/g, "natural flavouring"], [/\baromes?\b|\baromatisants?\b/g, "flavouring"],
    // French: common ingredients
    [/sirop de glucose[- ]fructose/g, "glucose-fructose syrup"], [/sirop de fructose[- ]glucose/g, "fructose-glucose syrup"], [/sirop de glucose/g, "glucose syrup"],
    [/sirop de (mais|ble)/g, "corn syrup"], [/(sirop de )?sucre inverti/g, "invert sugar syrup"], [/sirop d'agave/g, "agave syrup"], [/sirop d'erable/g, "maple syrup"],
    [/amidons? de (\w+) (modifies?|transformes?)/g, "modified $1 starch"], [/amidons? (modifies?|transformes?)/g, "modified starch"], [/\bamidons?\b|\bfecules?\b/g, "starch"],
    [/beurre de cacao/g, "cocoa butter"], [/(pate|masse) de cacao/g, "cocoa mass"], [/(cacao maigre en poudre|poudre de cacao|cacao en poudre)/g, "cocoa powder"],
    [/beurre de karite/g, "shea butter"], [/lait (entier |ecreme |demi-ecreme )?en poudre/g, "milk powder"], [/lactoserum/g, "whey"], [/proteines? de lait/g, "milk protein"],
    [/proteines? de soja/g, "soy protein"], [/proteines? de pois/g, "pea protein"], [/proteines?/g, "protein"], [/extrait de levure/g, "yeast extract"],
    [/extrait de malt/g, "malt extract"], [/extraits? de romarin/g, "rosemary extract"], [/extraits? de paprika/g, "paprika extract"], [/\brouge de betterave\b/g, "beetroot red"], [/\bcaramel ordinaire\b/g, "plain caramel"], [/gluten de ble/g, "wheat gluten"], [/noix de coco/g, "coconut"], [/noix de cajou/g, "cashews"], [/pommes? de terre/g, "potato"],
    [/huiles? et graisses? vegetales?|matieres? grasses? vegetales?|graisses? vegetales?/g, "vegetable fat"], [/huiles? vegetales?/g, "vegetable oil"],
    [/\b(huiles?|graisses?) de palme\b|\bpalme\b/g, "palm oil"], [/\btournesol\b/g, "sunflower"], [/\bcolza\b/g, "rapeseed"], [/\barachides?\b|\bcacahuetes?\b/g, "peanuts"],
    [/\bcoprah\b/g, "coconut"], [/\bhuiles? (de |d')?/g, "oil of "], [/\bmatieres? grasses?\b|\bgraisses?\b/g, "fat"],
    [/(partiellement |totalement )?hydrogenees?/g, "hydrogenated"], [/mono- ?et diglycerides/g, "mono- and diglycerides"], [/glutamate monosodique/g, "monosodium glutamate"],
    [/dioxyde de titane/g, "titanium dioxide"], [/dioxyde de silicium/g, "silicon dioxide"], [/(dioxyde de soufre|anhydride sulfureux)/g, "sulphur dioxide"], [/dioxyde de carbone/g, "carbon dioxide"],
    [/chlorure de sodium/g, "salt"], [/chlorure de (potassium|calcium|magnesium)/g, "$1 chloride"], [/acide tartrique/g, "tartaric acid"],
    [/acide (\w+)ique/g, "$1ic acid"], [/\b(\w+(?:ate|ite))s? de (sodium|potassium|calcium|magnesium|ammonium)\b/g, "$2 $1"],
    [/farine de ble( complet| entier)?/g, "wheat flour"], [/\bfarines?\b/g, "flour"], [/flocons d'avoine/g, "oat flakes"], [/\bble\b/g, "wheat"], [/\bseigle\b/g, "rye"],
    [/\borge\b/g, "barley"], [/\bavoine\b/g, "oats"], [/\briz\b/g, "rice"], [/\bmais\b/g, "maize"], [/\bsoja\b/g, "soya"], [/\bsucres?\b/g, "sugar"], [/\bsel\b/g, "salt"],
    [/\beau\b/g, "water"], [/\blevures?\b/g, "yeast"], [/\bcremes?\b/g, "cream"], [/\bbeurre\b/g, "butter"], [/\bfromages?\b/g, "cheese"], [/\blait\b/g, "milk"],
    [/\boeufs?\b/g, "egg"], [/\bmiel\b/g, "honey"], [/\bchocolat\b/g, "chocolate"], [/\bvanille\b/g, "vanilla"], [/\bnoisettes?\b/g, "hazelnuts"], [/\bamandes?\b/g, "almonds"],
    [/\bnoix\b/g, "walnuts"], [/\bgraines?\b/g, "seeds"], [/\bfraises?\b/g, "strawberry"], [/\bframboises?\b/g, "raspberry"], [/\bpommes?\b/g, "apple"], [/\bjus\b/g, "juice"],
    [/\bconcentre\b/g, "concentrate"], [/\boignons?\b/g, "onion"], [/\bail\b/g, "garlic"], [/\bepices?\b/g, "spices"], [/\bherbes?\b/g, "herbs"], [/\bpoivre\b/g, "pepper"],
    [/\bpois\b/g, "peas"], [/\bviandes?\b/g, "meat"], [/\bpoulet\b/g, "chicken"], [/\bporc\b/g, "pork"], [/\bboeuf\b/g, "beef"], [/\bpoissons?\b/g, "fish"],
    [/\bthon\b/g, "tuna"], [/\bsaumon\b/g, "salmon"], [/\binuline\b/g, "inulin"], [/\bfibres? de chicoree\b/g, "chicory root fibre"], [/\blevain\b/g, "sourdough"],
    [/\bmoutarde\b/g, "mustard"], [/\bceleri\b/g, "celery"], [/\bsesame\b/g, "sesame"], [/\bcrustaces\b/g, "crustaceans"], [/\bmollusques\b/g, "molluscs"], [/\blupin\b/g, "lupin"], [/\bfer\b/g, "iron"]
  ];
  function norm(s) {
    s = String(s).toLowerCase().replace(/œ/g, "oe").replace(/[’`´]/g, "'");
    try { s = s.normalize("NFD").replace(/[̀-ͯ]/g, ""); } catch (e) {}
    for (var i = 0; i < FIX.length; i++) s = s.replace(FIX[i][0], FIX[i][1]);
    s = s.replace(/\boil of (\w+)/g, "$1 oil");
    // "non-hydrogenated palm oil" is a plain oil, not a hydrogenated fat
    s = s.replace(/\b(non|not)[- ]?(hydrogenated|interesterified) ?/g, "");
    return s;
  }

  /* ---------- Additive functions ("class names") ----------
     clue: true = NOVA "cosmetic" additive class (marker of ultra-processing) */
  var CLASSES = [
    { re: /colou?ring foods?/, fn: "Colouring food", clue: false, why: "A concentrated fruit, vegetable or plant (like carrot, beetroot or spirulina) used for its colour. In the EU it counts as a food, not an additive, so it has no E-number, but it does the same job as a colour." },
    { re: /colou?r(s|ing|ings)?\b/, fn: "Colour", clue: true, why: "Adds or restores colour. Colours are one of NOVA's \"cosmetic\" additive classes." },
    { re: /emulsifying salts?/, fn: "Emulsifying salt", clue: true, why: "Helps proteins and fats stay smooth when heated, as in processed cheese." },
    { re: /emulsifiers?/, fn: "Emulsifier", clue: true, why: "Keeps oil and water mixed and textures smooth." },
    { re: /stabili[sz]ers?/, fn: "Stabiliser", clue: true, why: "Keeps a texture stable over shelf life so it doesn't separate." },
    { re: /thicken(er|ers|ing agents?)/, fn: "Thickener", clue: true, why: "Gives body and thickness without using more of the real ingredient." },
    { re: /gelling agents?/, fn: "Gelling agent", clue: true, why: "Sets a liquid into a gel." },
    { re: /(artificial |intense )?sweeteners?/, fn: "Sweetener", clue: true, why: "Adds sweetness with little or no sugar." },
    { re: /flavou?r enhancers?/, fn: "Flavour enhancer", clue: true, why: "Boosts savoury taste. A NOVA \"cosmetic\" additive class." },
    { re: /glazing agents?/, fn: "Glazing agent", clue: true, why: "Gives a shiny coating or stops pieces sticking together." },
    { re: /humectants?/, fn: "Humectant", clue: true, why: "Holds water so a product stays soft. You would rarely use it at home." },
    { re: /bulking agents?/, fn: "Bulking agent", clue: true, why: "Adds volume without adding much energy." },
    { re: /(anti-?foaming|foaming) agents?/, fn: "Foam control", clue: true, why: "Creates or prevents foam during manufacture." },
    { re: /preservatives?/, fn: "Preservative", clue: false, why: "Slows spoilage by moulds, yeasts or bacteria, so the food keeps longer." },
    { re: /antioxidants?/, fn: "Antioxidant", clue: false, why: "Slows oxidation, so fats don't go rancid and colours don't fade." },
    { re: /acidity regulators?|acidifiers?|\bacids?\b/, fn: "Acidity regulator", clue: false, why: "Controls sourness and acidity, which also helps preserve the food." },
    { re: /raising agents?|leavening( agents?)?/, fn: "Raising agent", clue: false, why: "Releases gas to make doughs and batters rise." },
    { re: /anti-?caking agents?/, fn: "Anti-caking agent", clue: false, why: "Stops powders clumping." },
    { re: /flour treatment agents?|flour improvers?/, fn: "Flour treatment agent", clue: false, why: "Helps dough strength and volume in bread making." },
    { re: /firming agents?/, fn: "Firming agent", clue: false, why: "Keeps fruit and vegetable pieces firm." },
    { re: /sequestrants?/, fn: "Sequestrant", clue: false, why: "Binds metal traces that would otherwise spoil colour or flavour." },
    { re: /carriers?/, fn: "Carrier", clue: false, why: "Dissolves or carries another additive." },
    { re: /packaging gas(es)?/, fn: "Packaging gas", clue: false, why: "Replaces air in the pack to keep food fresh." },
    { re: /propellants?/, fn: "Propellant", clue: false, why: "A gas that pushes the food out of a can, as in spray cream or cooking spray." },
    { re: /enzymes?/, fn: "Enzyme", clue: false, why: "A protein that helps make the food, such as rennet in cheese or enzymes that soften bread. Many are processing aids and do little in the final food." },
    { re: /vitamins?|minerals?/, fn: "Added nutrients", clue: false, why: "Vitamins or minerals added to the food, sometimes by law (as in UK flour)." }
  ];
  function findClass(s) { s = norm(s); for (var i = 0; i < CLASSES.length; i++) if (CLASSES[i].re.test(s)) return CLASSES[i]; return null; }

  /* ---------- E-numbers: code -> [name, default function index key, clue?] ---------- */
  var F = { col: "Colour", pre: "Preservative", aox: "Antioxidant", acd: "Acidity regulator", emu: "Emulsifier", thk: "Thickener / stabiliser", gel: "Gelling agent", swt: "Sweetener", hum: "Humectant", rai: "Raising agent", ant: "Anti-caking agent", fen: "Flavour enhancer", glz: "Glazing agent", flr: "Flour treatment agent", gas: "Gas", mst: "Modified starch", fir: "Firming agent", seq: "Sequestrant", blk: "Bulking agent", foam: "Foaming / anti-foaming agent", car: "Carrier", prop: "Propellant" };
  var CLUEF = { col: 1, emu: 1, thk: 1, gel: 1, swt: 1, hum: 1, fen: 1, glz: 1, mst: 1, blk: 1, foam: 1 };
  var SOUTHAMPTON = "One of the six \"Southampton colours\": in the EU and UK, foods containing it must carry the warning \"may have an adverse effect on activity and attention in children\".";
  var E = {
    "100": ["curcumin", "col"], "101": ["riboflavin (vitamin B2)", "col"], "102": ["tartrazine", "col"], "104": ["quinoline yellow", "col"], "110": ["sunset yellow FCF", "col"],
    "120": ["carmine (cochineal)", "col"], "122": ["carmoisine (azorubine)", "col"], "124": ["ponceau 4R", "col"], "129": ["allura red AC", "col"], "131": ["patent blue V", "col"],
    "132": ["indigo carmine", "col"], "133": ["brilliant blue FCF", "col"], "140": ["chlorophylls", "col"], "141": ["copper chlorophylls", "col"], "150a": ["plain caramel", "col"],
    "150b": ["caustic sulphite caramel", "col"], "150c": ["ammonia caramel", "col"], "150d": ["sulphite ammonia caramel", "col"], "150": ["caramel colour", "col"], "153": ["vegetable carbon", "col"],
    "160a": ["carotenes", "col"], "160b": ["annatto", "col"], "160c": ["paprika extract", "col"], "160e": ["beta-apo-8'-carotenal", "col"], "160": ["carotenoid colour", "col"], "161b": ["lutein", "col"],
    "162": ["beetroot red", "col"], "163": ["anthocyanins", "col"], "170": ["calcium carbonate", "col"], "171": ["titanium dioxide", "col", "No longer authorised as a food additive in the EU since 2022; still permitted in some other countries."],
    "172": ["iron oxides", "col"],
    "200": ["sorbic acid", "pre"], "202": ["potassium sorbate", "pre"], "210": ["benzoic acid", "pre"], "211": ["sodium benzoate", "pre"], "220": ["sulphur dioxide", "pre", "A sulphite: one of the 14 allergens that must be declared in the EU above 10 mg/kg."],
    "221": ["sodium sulphite", "pre"], "222": ["sodium bisulphite", "pre"], "223": ["sodium metabisulphite", "pre", "A sulphite: one of the 14 EU allergens."], "224": ["potassium metabisulphite", "pre", "A sulphite: one of the 14 EU allergens."],
    "234": ["nisin", "pre"], "235": ["natamycin", "pre"], "249": ["potassium nitrite", "pre"], "250": ["sodium nitrite", "pre", "Used in cured meats such as ham and bacon to prevent bacterial growth and keep the pink colour."],
    "251": ["sodium nitrate", "pre"], "252": ["potassium nitrate", "pre"], "260": ["acetic acid", "acd"], "261": ["potassium acetates", "acd"], "262": ["sodium acetates", "pre"], "270": ["lactic acid", "acd"],
    "280": ["propionic acid", "pre"], "281": ["sodium propionate", "pre"], "282": ["calcium propionate", "pre", "Common in packaged bread to slow mould."], "290": ["carbon dioxide", "gas"], "296": ["malic acid", "acd"], "297": ["fumaric acid", "acd"],
    "300": ["ascorbic acid (vitamin C)", "aox"], "301": ["sodium ascorbate", "aox"], "302": ["calcium ascorbate", "aox"], "304": ["ascorbyl palmitate", "aox"], "306": ["tocopherol-rich extract (vitamin E)", "aox"], "307": ["alpha-tocopherol (vitamin E)", "aox"],
    "310": ["propyl gallate", "aox"], "319": ["TBHQ", "aox"], "320": ["BHA", "aox"], "321": ["BHT", "aox"], "322": ["lecithins", "emu", "Usually from soy or sunflower. Lecithins help oil and water stay mixed; its presence alone does not make a product good or bad."],
    "325": ["sodium lactate", "acd"], "326": ["potassium lactate", "acd"], "327": ["calcium lactate", "acd"], "330": ["citric acid", "acd"], "331": ["sodium citrates", "acd"], "332": ["potassium citrates", "acd"], "333": ["calcium citrates", "acd"],
    "334": ["tartaric acid", "acd"], "336": ["potassium tartrates", "acd"], "338": ["phosphoric acid", "acd"], "339": ["sodium phosphates", "acd"], "340": ["potassium phosphates", "acd"], "341": ["calcium phosphates", "acd"], "392": ["rosemary extract", "aox"],
    "400": ["alginic acid", "thk"], "401": ["sodium alginate", "thk"], "406": ["agar", "gel"], "407": ["carrageenan", "thk"], "407a": ["processed eucheuma seaweed", "thk"], "410": ["locust bean gum", "thk"], "412": ["guar gum", "thk"],
    "414": ["gum arabic (acacia gum)", "thk"], "415": ["xanthan gum", "thk"], "417": ["tara gum", "thk"], "418": ["gellan gum", "gel"], "420": ["sorbitol", "swt"], "421": ["mannitol", "swt"], "422": ["glycerol", "hum"],
    "440": ["pectins", "gel"], "450": ["diphosphates", "rai"], "451": ["triphosphates", "acd"], "452": ["polyphosphates", "acd"], "460": ["cellulose", "thk"], "461": ["methyl cellulose", "thk"], "463": ["hydroxypropyl cellulose", "thk"],
    "464": ["hydroxypropyl methyl cellulose", "thk"], "466": ["carboxymethyl cellulose", "thk"], "471": ["mono- and diglycerides of fatty acids", "emu"], "472a": ["acetic acid esters of mono- and diglycerides", "emu"],
    "472b": ["lactic acid esters of mono- and diglycerides", "emu"], "472c": ["citric acid esters of mono- and diglycerides", "emu"], "472e": ["DATEM (diacetyl tartaric acid esters of mono- and diglycerides)", "emu"],
    "473": ["sucrose esters of fatty acids", "emu"], "475": ["polyglycerol esters of fatty acids", "emu"], "476": ["PGPR (polyglycerol polyricinoleate)", "emu"], "477": ["propylene glycol esters of fatty acids", "emu"],
    "481": ["sodium stearoyl-2-lactylate", "emu"], "482": ["calcium stearoyl-2-lactylate", "emu"], "491": ["sorbitan monostearate", "emu"], "492": ["sorbitan tristearate", "emu"],
    "500": ["sodium carbonates (incl. baking soda)", "rai"], "501": ["potassium carbonates", "acd"], "503": ["ammonium carbonates", "rai"], "504": ["magnesium carbonates", "ant"], "507": ["hydrochloric acid", "acd"],
    "508": ["potassium chloride", "fen"], "509": ["calcium chloride", "fir"], "516": ["calcium sulphate", "fir"], "524": ["sodium hydroxide", "acd"], "551": ["silicon dioxide", "ant"], "552": ["calcium silicate", "ant"], "570": ["fatty acids", "ant"],
    "575": ["glucono-delta-lactone", "acd"], "620": ["glutamic acid", "fen"], "621": ["monosodium glutamate (MSG)", "fen"], "627": ["disodium guanylate", "fen"], "631": ["disodium inosinate", "fen"], "635": ["disodium 5'-ribonucleotides", "fen"],
    "640": ["glycine", "fen"], "901": ["beeswax", "glz"], "903": ["carnauba wax", "glz"], "904": ["shellac", "glz"], "920": ["L-cysteine", "flr"], "938": ["argon", "gas"], "941": ["nitrogen", "gas"], "942": ["nitrous oxide", "gas"],
    "948": ["oxygen", "gas"], "950": ["acesulfame K", "swt"], "951": ["aspartame", "swt", "Contains a source of phenylalanine, which matters for people with phenylketonuria (PKU)."], "952": ["cyclamates", "swt"], "954": ["saccharin", "swt"],
    "955": ["sucralose", "swt"], "960": ["steviol glycosides (stevia)", "swt"], "960a": ["steviol glycosides (stevia)", "swt"], "961": ["neotame", "swt"], "962": ["aspartame-acesulfame salt", "swt"], "965": ["maltitol", "swt"], "966": ["lactitol", "swt"],
    "967": ["xylitol", "swt"], "968": ["erythritol", "swt"], "1103": ["invertase", "flr"], "1200": ["polydextrose", "blk"], "1404": ["oxidised starch", "mst"], "1410": ["monostarch phosphate", "mst"], "1412": ["distarch phosphate", "mst"],
    "1414": ["acetylated distarch phosphate", "mst"], "1420": ["acetylated starch", "mst"], "1422": ["acetylated distarch adipate", "mst"], "1440": ["hydroxypropyl starch", "mst"], "1442": ["hydroxypropyl distarch phosphate", "mst"],
    "1450": ["starch sodium octenyl succinate", "mst"], "1520": ["propylene glycol", "hum"]
  };
  // more codes, including the ones people most often look up
  var E_MORE = {
    "102": ["tartrazine", "col", SOUTHAMPTON + " Called Yellow 5 in the US."], "104": ["quinoline yellow", "col", SOUTHAMPTON], "110": ["sunset yellow FCF", "col", SOUTHAMPTON + " Called Yellow 6 in the US."],
    "122": ["carmoisine (azorubine)", "col", SOUTHAMPTON], "124": ["ponceau 4R", "col", SOUTHAMPTON], "129": ["allura red AC", "col", SOUTHAMPTON + " Called Red 40 in the US."],
    "120": ["carmine (cochineal)", "col", "Made from crushed cochineal insects, so not vegetarian or vegan."], "123": ["amaranth (red dye)", "col", "Not the grain. In the EU this dye is only allowed in a few products, such as some aperitif wines and fish roe."],
    "127": ["erythrosine", "col", "Called Red 3 in the US, where the FDA revoked its use in food in 2025 (manufacturers have until 2027). In the EU it's only allowed in cocktail and candied cherries."],
    "133": ["brilliant blue FCF", "col", "Called Blue 1 in the US."], "132": ["indigo carmine", "col", "Called Blue 2 in the US."], "142": ["green S", "col"], "143": ["fast green FCF", "col", "Called Green 3 in the US. Not authorised in the EU."],
    "151": ["brilliant black BN", "col"], "155": ["brown HT", "col"], "160d": ["lycopene", "col"], "161g": ["canthaxanthin", "col"], "164": ["saffron", "col"],
    "173": ["aluminium", "col"], "174": ["silver", "col"], "175": ["gold", "col"], "180": ["litholrubine BK", "col"],
    "212": ["potassium benzoate", "pre"], "213": ["calcium benzoate", "pre"], "214": ["ethyl p-hydroxybenzoate (paraben)", "pre"], "215": ["sodium ethyl p-hydroxybenzoate (paraben)", "pre"],
    "218": ["methyl p-hydroxybenzoate (paraben)", "pre"], "219": ["sodium methyl p-hydroxybenzoate (paraben)", "pre"],
    "226": ["calcium sulphite", "pre", "A sulphite: one of the 14 EU allergens."], "227": ["calcium bisulphite", "pre", "A sulphite: one of the 14 EU allergens."], "228": ["potassium bisulphite", "pre", "A sulphite: one of the 14 EU allergens."],
    "221": ["sodium sulphite", "pre", "A sulphite: one of the 14 EU allergens."], "222": ["sodium bisulphite", "pre", "A sulphite: one of the 14 EU allergens."],
    "239": ["hexamethylene tetramine", "pre"], "242": ["dimethyl dicarbonate", "pre", "Used in some soft drinks and wines; it breaks down soon after it's added."],
    "250": ["sodium nitrite", "pre", "Used in cured meats such as ham and bacon to prevent bacterial growth and keep the pink colour. Nitrites are one reason the WHO's cancer agency (IARC) classes processed meat as carcinogenic (group 1)."],
    "263": ["calcium acetate", "acd"], "283": ["potassium propionate", "pre"], "284": ["boric acid", "pre"], "285": ["sodium tetraborate (borax)", "pre", "In the EU only allowed in sturgeon caviar."],
    "315": ["erythorbic acid", "aox"], "316": ["sodium erythorbate", "aox", "Often used in cured meats to speed up curing."],
    "319": ["TBHQ", "aox"], "320": ["BHA", "aox", "The WHO's cancer agency (IARC) classes BHA as possibly carcinogenic (group 2B). It's still permitted at low levels in the EU and US."],
    "335": ["sodium tartrates", "acd"], "337": ["sodium potassium tartrate", "acd"], "343": ["magnesium phosphates", "acd"],
    "350": ["sodium malates", "acd"], "351": ["potassium malate", "acd"], "352": ["calcium malates", "acd"], "353": ["metatartaric acid", "acd"], "354": ["calcium tartrate", "acd"],
    "355": ["adipic acid", "acd"], "363": ["succinic acid", "acd"], "380": ["triammonium citrate", "acd"], "385": ["calcium disodium EDTA", "seq"],
    "402": ["potassium alginate", "thk"], "403": ["ammonium alginate", "thk"], "404": ["calcium alginate", "thk"], "405": ["propylene glycol alginate", "thk"],
    "407": ["carrageenan", "thk", "Approved in the EU. When EFSA re-evaluated it in 2018 it asked for more data, especially for use in infant formula."],
    "413": ["tragacanth", "thk"], "416": ["karaya gum", "thk"], "425": ["konjac (glucomannan)", "thk", "Konjac jelly sweets are banned in the EU because of the choking risk."],
    "426": ["soybean hemicellulose", "thk"], "427": ["cassia gum", "thk"], "431": ["polyoxyethylene (40) stearate", "emu"],
    "432": ["polysorbate 20", "emu"], "433": ["polysorbate 80", "emu", "Mouse studies suggest it can affect gut bacteria. Human evidence is still limited."], "434": ["polysorbate 40", "emu"], "435": ["polysorbate 60", "emu"], "436": ["polysorbate 65", "emu"],
    "442": ["ammonium phosphatides", "emu"], "443": ["brominated vegetable oil (BVO)", "emu", "Not authorised in the EU or UK; the US FDA revoked its use in 2024."], "444": ["sucrose acetate isobutyrate", "emu"], "445": ["glycerol esters of wood rosins", "emu"],
    "459": ["beta-cyclodextrin", "thk"], "465": ["ethyl methyl cellulose", "thk"],
    "466": ["carboxymethyl cellulose (cellulose gum)", "thk", "A small 2022 human feeding study found it changed gut bacteria. Research is ongoing."],
    "468": ["crosslinked sodium carboxymethyl cellulose", "thk"], "469": ["enzymatically hydrolysed carboxymethyl cellulose", "thk"],
    "470a": ["sodium, potassium and calcium salts of fatty acids", "ant"], "470b": ["magnesium salts of fatty acids (e.g. magnesium stearate)", "ant"],
    "472d": ["tartaric acid esters of mono- and diglycerides", "emu"], "472f": ["mixed acetic and tartaric acid esters of mono- and diglycerides", "emu"], "474": ["sucroglycerides", "emu"],
    "479b": ["thermally oxidised soya bean oil with mono- and diglycerides", "emu"], "483": ["stearyl tartrate", "emu"],
    "493": ["sorbitan monolaurate", "emu"], "494": ["sorbitan monooleate", "emu"], "495": ["sorbitan monopalmitate", "emu"],
    "511": ["magnesium chloride (nigari)", "fir", "The traditional coagulant used to set tofu."], "512": ["stannous chloride", "aox"], "513": ["sulphuric acid", "acd"],
    "514": ["sodium sulphates", "acd"], "515": ["potassium sulphates", "acd"], "517": ["ammonium sulphate", "flr"],
    "520": ["aluminium sulphate", "fir"], "521": ["aluminium sodium sulphate", "fir"], "522": ["aluminium potassium sulphate", "acd"], "523": ["aluminium ammonium sulphate", "fir"],
    "525": ["potassium hydroxide", "acd"], "526": ["calcium hydroxide", "acd"], "527": ["ammonium hydroxide", "acd"], "528": ["magnesium hydroxide", "acd"], "529": ["calcium oxide", "acd"], "530": ["magnesium oxide", "ant"],
    "535": ["sodium ferrocyanide", "ant", "Used to keep salt free-flowing. Despite the name, it's very stable and doesn't release cyanide at the levels used."],
    "536": ["potassium ferrocyanide", "ant", "Used to keep salt free-flowing. Despite the name, it's very stable and doesn't release cyanide at the levels used."], "538": ["calcium ferrocyanide", "ant"],
    "541": ["sodium aluminium phosphate", "rai", "An aluminium-containing raising agent; in the EU it's only allowed in a few products, like scones and sponge cakes."],
    "553b": ["talc", "ant"], "554": ["sodium aluminium silicate", "ant"], "555": ["potassium aluminium silicate", "ant"], "556": ["calcium aluminium silicate", "ant"],
    "558": ["bentonite", "ant"], "559": ["aluminium silicate (kaolin)", "ant"],
    "574": ["gluconic acid", "acd"], "576": ["sodium gluconate", "seq"], "577": ["potassium gluconate", "seq"], "578": ["calcium gluconate", "fir"], "579": ["ferrous gluconate", "col", "Used to keep black olives black."],
    "585": ["ferrous lactate", "col"], "586": ["4-hexylresorcinol", "aox", "Stops prawns and shrimp from developing black spots."],
    "621": ["monosodium glutamate (MSG)", "fen", "EFSA set an acceptable daily intake for glutamates in 2017. The \"MSG symptom complex\" hasn't held up in controlled studies."],
    "622": ["monopotassium glutamate", "fen"], "623": ["calcium diglutamate", "fen"], "624": ["monoammonium glutamate", "fen"], "625": ["magnesium diglutamate", "fen"],
    "626": ["guanylic acid", "fen"], "628": ["dipotassium guanylate", "fen"], "629": ["calcium guanylate", "fen"], "630": ["inosinic acid", "fen"], "632": ["dipotassium inosinate", "fen"],
    "633": ["calcium inosinate", "fen"], "634": ["calcium 5'-ribonucleotides", "fen"], "650": ["zinc acetate", "fen"],
    "900": ["dimethylpolysiloxane", "foam", "A silicone that stops foaming, for example in frying oil."], "902": ["candelilla wax", "glz"], "905": ["microcrystalline wax", "glz"],
    "907": ["hydrogenated poly-1-decene", "glz"], "914": ["oxidised polyethylene wax", "glz"],
    "924": ["potassium bromate", "flr", "Not authorised in the EU or UK; still permitted in bread flour in the US. The WHO's cancer agency (IARC) classes it as possibly carcinogenic (group 2B)."],
    "927a": ["azodicarbonamide", "flr", "Not authorised in the EU since 2005; still permitted as a dough conditioner in the US."],
    "939": ["helium", "gas"], "943a": ["butane", "prop"], "943b": ["isobutane", "prop"], "944": ["propane", "prop"], "949": ["hydrogen", "gas"],
    "951": ["aspartame", "swt", "Contains a source of phenylalanine, which matters for people with phenylketonuria (PKU). In 2023 the WHO's cancer agency (IARC) classed it as possibly carcinogenic (group 2B), while the WHO/FAO expert committee kept its acceptable daily intake of 40 mg per kg of body weight."],
    "953": ["isomalt", "swt"], "957": ["thaumatin", "swt"], "959": ["neohesperidine DC", "swt"], "964": ["polyglycitol syrup", "swt"], "969": ["advantame", "swt"],
    "968": ["erythritol", "swt", "A 2023 observational study linked high blood erythritol with heart attack and stroke risk. That shows a link, not proof that it causes them."],
    "999": ["quillaia extract", "foam"], "1105": ["lysozyme", "pre", "Made from egg white, so it's relevant for egg allergy."],
    "1201": ["polyvinylpyrrolidone", "thk"], "1202": ["polyvinylpolypyrrolidone", "thk"], "1203": ["polyvinyl alcohol", "glz"], "1204": ["pullulan", "glz"],
    "1413": ["phosphated distarch phosphate", "mst"], "1451": ["acetylated oxidised starch", "mst"], "1452": ["starch aluminium octenyl succinate", "mst"],
    "1505": ["triethyl citrate", "car"], "1517": ["glyceryl diacetate", "car"], "1518": ["glyceryl triacetate (triacetin)", "car"], "1519": ["benzyl alcohol", "car"], "1521": ["polyethylene glycol", "glz"]
  };
  Object.keys(E_MORE).forEach(function (k) { E[k] = E_MORE[k]; });
  function rangeFn(n) {
    if (n >= 100 && n < 200) return "col"; if (n < 300) return "pre"; if (n < 400) return "aox";
    if (n < 500) return "thk"; if (n < 600) return "acd"; if (n < 700) return "fen"; if (n >= 900 && n < 1000) return n >= 950 ? "swt" : "glz";
    if (n >= 1400 && n < 1500) return "mst"; return null;
  }

  /* ---------- Named ingredients ----------
     k: ok (basic food) | kitchen (NOVA group 2) | sugar | warn (additive, read the job) | sig (processing clue)
     clue: counts as a NOVA marker. Order matters: more specific entries first. */
  var A = "../articles/", L_SUG = A + "hidden-sugars-five-names.html", L_E = A + "e-numbers-explained.html", L_N = A + "nova-food-processing-levels.html";
  // codes that have their own page in ../additives/
  var PAGES = ["471", "322", "330", "415", "407", "621", "951", "250", "171", "150d", "211", "129"];
  var DICT = [
    // the confusing ones: names that look harmless, or hide what they do (checked first)
    { re: /(fd&c |fd and c )?red( no)? ?40\b/, e: "129" }, { re: /(fd&c |fd and c )?red( no)? ?3\b/, e: "127" }, { re: /(fd&c |fd and c )?yellow( no)? ?5\b/, e: "102" },
    { re: /(fd&c |fd and c )?yellow( no)? ?6\b/, e: "110" }, { re: /(fd&c |fd and c )?blue( no)? ?1\b/, e: "133" }, { re: /(fd&c |fd and c )?blue( no)? ?2\b/, e: "132" }, { re: /(fd&c |fd and c )?green( no)? ?3\b/, e: "143" },
    { re: /potassium bromate|bromated flour/, e: "924" }, { re: /azodicarbonamide/, e: "927a" }, { re: /brominated (vegetable )?oil|\bbvo\b/, e: "443" },
    { re: /(cultured )?celery (powder|juice powder|juice concentrate|concentrate|extract)|cultured celery|swiss chard powder|beet(root)? (juice )?powder.*nitr/, k: "sig", clue: false, t: "Natural nitrite source", d: "Celery powder is naturally rich in nitrate, which turns into nitrite during curing. It does the same job as E250 sodium nitrite, so \"no added nitrites\" or \"uncured\" meat made with it can contain similar nitrite levels." },
    { re: /cultured (dextrose|sugar|wheat|milk|skim milk|corn sugar)|fermented (dextrose|sugar|wheat flour|corn sugar)|ferment(ed)? (flour|sugar)/, k: "warn", t: "Cultured ingredient (preservative)", d: "Sugar, milk or flour fermented by bacteria. The point isn't the ingredient itself: the fermentation makes natural acids that slow mould and spoilage. A \"clean label\" way to preserve without an E-number." },
    { re: /buffered vinegar|vinegar powder|dried vinegar|vinegar solids/, k: "warn", t: "Buffered vinegar (preservative)", d: "Vinegar dried or neutralised into a powder. Used in meat and ready meals to slow bacteria, as a label-friendly alternative to acetates (E261 to E263)." },
    { re: /transglutaminase|meat glue/, k: "sig", clue: true, t: "Transglutaminase", d: "An enzyme that binds proteins together, used to stick pieces of meat or fish into one portion, or to firm up textures. An industrial ingredient." },
    { re: /curing salt|nitrite(d)? (curing )?salt|pink salt #?\d|prague powder/, k: "warn", t: "Curing salt", d: "Salt mixed with sodium nitrite (E250) or nitrate (E252), used to cure meats like ham and bacon." },
    { re: /sugar alcohols?|\bpolyols?\b/, k: "sig", clue: true, t: "Sugar alcohols", d: "Sweeteners such as sorbitol, maltitol, xylitol and erythritol. They have fewer calories than sugar, but eaten in quantity they can have a laxative effect, which is why EU labels must warn about it." },
    { re: /monk ?fruit|luo han guo|mogrosides?/, k: "sig", clue: true, t: "Monk fruit", d: "A very sweet extract of a Chinese gourd. Used as a zero-calorie sweetener. In the EU the extract isn't authorised as a sweetener yet; some products use monk-fruit juice instead." },
    { re: /allulose|psicose/, k: "sig", clue: true, t: "Allulose", d: "A rare sugar with very few calories, used in \"keto\" products. Allowed in the US and Canada; not authorised in the EU or UK so far.", l: L_SUG },
    { re: /tagatose|isomaltulose|palatinose|trehalose/, k: "sugar", clue: true, t: "Specialty sugar", d: "A sugar made industrially (tagatose, isomaltulose or trehalose). Still a sugar, though some raise blood sugar more slowly than table sugar. An industrial ingredient in NOVA.", l: L_SUG },
    { re: /inulin|chicory (root )?(fibre|extract)|oligofructose|fructo-?oligosaccharides?|\bfos\b|\bgos\b|galacto-?oligosaccharides?/, k: "sig", clue: true, t: "Added fibre (inulin / FOS)", d: "Fibre extracted from chicory or made from sugar. Boosts the fibre figure and adds sweetness or body; it feeds gut bacteria, but large amounts can cause bloating. Isolated fibre is an industrial ingredient in NOVA." },
    { re: /resistant (dextrin|maltodextrin|starch)|soluble (corn|maize|tapioca) fibre|soluble fibre|wheat dextrin|corn fibre|oat fibre|bamboo fibre|citrus fibre|pea fibre|apple fibre|potato fibre|sugar ?cane fibre|psyllium/, k: "sig", clue: true, t: "Added fibre", d: "Fibre extracted from a plant, or made from starch, and added to raise the fibre figure or improve texture. Useful, but not the same as fibre in whole foods. An industrial ingredient in NOVA." },
    { re: /vanillin|ethyl vanillin/, k: "sig", clue: true, t: "Vanillin", d: "The main flavour compound of vanilla, usually made synthetically. Much cheaper than real vanilla. A flavouring." },
    { re: /liquid smoke|smoke (extract|concentrate)/, k: "sig", clue: true, t: "Smoke flavouring", d: "Smoke condensed into a liquid and added for a smoky taste, instead of smoking the food. A flavouring." },
    { re: /autolys(ed|ate)? yeast|yeast autolysate/, k: "sig", clue: true, t: "Autolysed yeast", d: "Yeast broken down by its own enzymes. Rich in glutamate, like yeast extract: a flavour enhancer without an E-number." },
    { re: /nutritional yeast|inactive(d)? yeast|yeast flakes/, k: "kitchen", t: "Nutritional yeast", d: "Dried, inactive yeast flakes with a cheesy, nutty taste. Often fortified with B vitamins." },
    { re: /\b(hydroly[sz]ed |collagen )?(collagen|gelatine) (peptides?|hydroly[sz]ate)|hydroly[sz]ed collagen/, k: "sig", clue: true, t: "Collagen peptides", d: "Collagen broken into small pieces to add protein. Made from animal skin, bones or fish scales, so not vegetarian. An industrial ingredient in NOVA." },
    { re: /(natural|collagen|cellulose|alginate|edible|beef|pork|sheep|hog) casings?|\bcasings?\b/, k: "warn", t: "Sausage casing", d: "The skin around a sausage. Natural casings are animal intestine; collagen casings are made from animal hide; cellulose and alginate casings are plant-based." },
    { re: /\bgelatine\b|\bisinglass\b/, k: "warn", t: "Gelatine", d: "A gelling protein from animal skin and bones (usually pork or beef) or fish. Not vegetarian. Isinglass is fish gelatine used to clear beer and wine." },
    { re: /\bshea\b|\billipe\b|\bsal (fat|oil)\b|mango kernel|kokum|cocoa butter (equivalent|substitute|alternative)|\bcbe\b/, k: "warn", t: "Cocoa butter alternative", d: "A plant fat used in chocolate instead of part of the cocoa butter. EU rules allow up to 5% if the label says so; above that, it can't be called chocolate." },
    { re: /mct oil|medium[- ]chain triglycerides?|\bmcts?\b/, k: "warn", t: "MCT oil", d: "A fraction of coconut or palm kernel oil, separated in a factory. Absorbed faster than other fats; used in sports and \"keto\" products." },
    { re: /fractionated|fractionated (palm|palm kernel|coconut)/, k: "sig", clue: true, t: "Fractionated fat", d: "A fat split into harder and softer parts to get a certain melting point. Common in coatings and biscuit fillings. An industrial process." },
    { re: /algal oil|fish oil|krill oil|omega-?3|\bdha\b|\bepa\b/, k: "ok", t: "Omega-3 source", d: "Oil rich in omega-3 fats (DHA and EPA), from fish or algae. Added for nutrition. Fish oil is a fish allergen." },
    { re: /milk permeate|whey permeate|dairy permeate|permeate powder|\bpermeate\b|modified milk ingredients?|milk mineral concentrate|delactosed whey/, k: "sig", clue: true, t: "Milk permeate", d: "What's left when protein and fat are filtered out of milk or whey: mostly lactose and minerals. A cheap filler; in some countries it can be used to standardise milk. An industrial ingredient." },
    { re: /anhydrous milk fat|butter ?oil|milk ?fat|butterfat|cream powder/, k: "kitchen", t: "Milk fat", d: "Fat from milk, usually butter with the water removed. Contains milk." },
    { re: /\b(microbial |vegetable |vegetarian |animal |calf )?rennet\b|\bchymosin\b|\blactase\b|\blipase\b|\bamylase\b|\bprotease\b|\bpapain\b|\bbromelain\b/, k: "warn", t: "Enzyme", d: "A protein that helps make the food. Rennet sets milk into cheese: traditional rennet comes from calves, while \"microbial\" or \"vegetarian\" rennet doesn't. Lactase breaks down lactose." },
    { re: /\btaurine\b|glucuronolactone|\binositol\b|l-?carnitine|\bcarnitine\b|\bcreatine\b|\bbcaas?\b|\bl-?theanine\b/, k: "warn", t: "Energy or sports ingredient", d: "A compound the body also makes, added to energy drinks or sports products. EFSA has found the usual amounts in energy drinks aren't a safety concern; the caffeine in them is the part to watch." },
    { re: /guarana|kola nut|cola nut|green coffee (bean )?extract|yerba mat[eé]|\bmate\b|matcha|green tea extract/, k: "warn", t: "Hidden caffeine source", d: "A plant that naturally contains caffeine. Products using it may not say \"caffeine\" on the front, so add it to what you know about the caffeine content." },
    { re: /acerola|camu camu/, k: "warn", t: "Vitamin C source (antioxidant)", d: "A cherry-like fruit very rich in vitamin C. Often added as a \"natural\" antioxidant, doing the job ascorbic acid (E300) would." },
    { re: /spirulina|phycocyanin|black carrot|purple carrot|carrot concentrate|sweet potato concentrate|radish concentrate|safflower|hibiscus concentrate|(fruit|vegetable|plant) (and (fruit|vegetable|plant) )?concentrates?|fruit and vegetable juice concentrates?/, k: "warn", t: "Colouring food", d: "A concentrated fruit, vegetable or algae used for its colour. In the EU it counts as a food, not an additive, so it has no E-number, but it does the same job as a colour." },
    { re: /textured (vegetable|soy(a)?|wheat|pea) protein|\btvp\b|texturi[sz]ed/, k: "sig", clue: true, t: "Textured protein", d: "Soy, wheat or pea protein extruded under heat and pressure into a meat-like texture. Used in meat alternatives and to bulk out meat. An industrial ingredient." },
    { re: /mycoprotein/, k: "sig", clue: true, t: "Mycoprotein", d: "A protein made by fermenting a fungus, the base of some meat alternatives. Processed in a factory; often bound with egg or potato protein." },
    { re: /pre-?gelatini[sz]ed (\w+ )?(starch|flour)/, k: "warn", t: "Pre-gelatinised starch", d: "Starch cooked and dried so it thickens without heating. A physically treated starch, not a chemically modified one, so it has no E-number." },
    { re: /\bdextrin\b|\bdextrins\b|cyclodextrin/, k: "sig", clue: true, t: "Dextrin", d: "Starch broken down by heat or acid. Used as a coating, binder or carrier. An industrial ingredient in NOVA." },
    { re: /baking powder/, k: "warn", t: "Baking powder (raising agent)", d: "A mix of baking soda (E500) and an acid such as E450 or E336 that releases gas to make cakes rise. A normal baking ingredient." },
    { re: /cream of tartar/, e: "336" },
    // industrial sugars (NOVA markers)
    { re: /high[- ]fructose corn syrup|\bhfcs\b/, k: "sugar", clue: true, t: "High-fructose corn syrup", d: "A corn-starch syrup with part of its glucose converted to fructose. Cheap, very sweet and easy to blend. NOVA lists it as an industrial ingredient.", l: L_SUG },
    { re: /glucose[- ]fructose syrup|fructose[- ]glucose syrup|isoglucose/, k: "sugar", clue: true, t: "Glucose-fructose syrup", d: "The EU name for syrups like high-fructose corn syrup. Sweet, liquid, cheap. An industrial sugar.", l: L_SUG },
    { re: /glucose syrup|dried glucose|glucose solids/, k: "sugar", clue: true, t: "Glucose syrup", d: "Starch broken down into a sweet syrup. Adds sweetness, moisture and chewiness, and costs less than sugar. NOVA treats it as an industrial ingredient.", l: L_SUG },
    { re: /corn syrup|maize syrup/, k: "sugar", clue: true, t: "Corn syrup", d: "A syrup made from corn starch. It adds sweetness and shapes texture.", l: L_SUG },
    { re: /invert(ed)? sugar|invert syrup|golden syrup/, k: "sugar", clue: true, t: "Invert sugar syrup", d: "Sucrose split into glucose and fructose. Sweet, and keeps baked goods moist. Golden syrup is a partly inverted sugar syrup.", l: L_SUG },
    { re: /\bdextrose\b|\bglucose\b|grape sugar|d-glucose|corn sugar/, k: "sugar", clue: true, t: "Dextrose", d: "Another name for glucose. Using several sugars keeps each one lower in the list.", l: L_SUG },
    { re: /\bfructose\b|fruit sugar|levulose/, k: "sugar", clue: true, t: "Fructose", d: "Fruit sugar, added here as a purified ingredient. NOVA lists added fructose as an industrial ingredient.", l: L_SUG },
    { re: /\bgalactose\b/, k: "sugar", clue: true, t: "Galactose", d: "A sugar that is half of lactose, added as a purified ingredient.", l: L_SUG },
    { re: /\blactose\b|milk sugar/, k: "sugar", clue: true, t: "Lactose", d: "Milk sugar, added as an ingredient. Often a filler or carrier. Relevant if you are lactose intolerant.", l: L_SUG },
    { re: /\bmaltose\b|malt(ose)? syrup/, k: "sugar", clue: false, t: "Malt sugar", d: "A sugar made by breaking down starch, often from barley.", l: L_SUG },
    { re: /(fruit|apple|grape|pear|orange|pineapple)[- ]juice concentrate|concentrated (apple|grape|pear|fruit) juice/, k: "sugar", clue: true, t: "Fruit-juice concentrate", d: "Juice with most of the water removed. It can sweeten a product while the front says \"no added sugar\" in some markets. NOVA lists it as an industrial ingredient.", l: L_SUG },
    // kitchen sugars (NOVA group 2)
    { re: /brown rice syrup|rice syrup/, k: "sugar", t: "Rice syrup", d: "A sweet syrup made from rice starch.", l: L_SUG },
    { re: /maple syrup/, k: "sugar", t: "Maple syrup", d: "Boiled-down maple sap. Still a sugar, however natural it sounds.", l: L_SUG },
    { re: /agave/, k: "sugar", t: "Agave syrup", d: "A syrup from the agave plant, high in fructose.", l: L_SUG },
    { re: /date syrup|date paste/, k: "sugar", t: "Date syrup", d: "Concentrated dates. Sweet, and counts as an added sugar in many label systems.", l: L_SUG },
    { re: /molasses|treacle/, k: "sugar", t: "Molasses / treacle", d: "The dark syrup left over from sugar refining.", l: L_SUG },
    { re: /\bhoney\b/, k: "sugar", t: "Honey", d: "Naturally occurring sugars. Added to a packaged food, it counts as added sugar on U.S. labels.", l: L_SUG },
    { re: /malt extract|barley malt/, k: "sugar", t: "Malt extract", d: "A sweet extract of sprouted barley, used for flavour, colour and sweetness.", l: L_SUG },
    { re: /caramel(i[sz]ed)? sugar|burnt sugar/, k: "sugar", t: "Caramelised sugar", d: "Sugar heated until it browns. Adds colour and flavour." },
    { re: /tapioca syrup|cassava syrup|oat syrup|wheat syrup|sorghum syrup|carob syrup|yacon syrup|beet syrup|sugar beet syrup|cane syrup|sugar syrup|simple syrup|fruit syrup/, k: "sugar", t: "Syrup", d: "A sugar syrup made from a grain, root or plant. Whatever the source, it counts as added sugar.", l: L_SUG },
    { re: /panela|jaggery|rapadura|\bgur\b|piloncillo|sucanat|palm sugar|whole cane sugar|unrefined (cane )?sugar/, k: "sugar", t: "Unrefined cane sugar", d: "Cane juice boiled down without refining. It keeps a little more molasses flavour and minerals, but nutritionally it's still sugar.", l: L_SUG },
    { re: /coconut (blossom )?(sugar|nectar|syrup)/, k: "sugar", t: "Coconut sugar", d: "Sugar from coconut-palm sap. Nutritionally, still mostly sucrose.", l: L_SUG },
    { re: /\bsucrose\b|cane sugar|beet sugar|brown sugar|raw sugar|caster sugar|icing sugar|demerara|muscovado|evaporated cane juice|cane juice|\bsugars?\b/, k: "sugar", t: "Sugar", d: "Table sugar (sucrose). A kitchen staple, so on its own it doesn't signal industrial processing, but its position in the list tells you how much is there.", l: L_SUG },
    // industrial ingredients (NOVA markers)
    { re: /maltodextrin/, k: "sig", clue: true, t: "Maltodextrin", d: "A starch-derived carbohydrate used as a bulking agent or flavour carrier. Not simply another name for sugar, but an industrial ingredient in NOVA.", l: L_SUG },
    { re: /modified (maize |corn |potato |tapioca |wheat |rice )?starch/, k: "sig", clue: true, t: "Modified starch", d: "Starch treated so it thickens and stays stable through freezing, heating or long storage. An industrial ingredient." },
    { re: /hydroly[sz]ed .*protein|hydroly[sz]ed protein|protein hydroly[sz]ate/, k: "sig", clue: true, t: "Hydrolysed protein", d: "Protein broken into pieces to give a savoury, meaty taste. An industrial ingredient." },
    { re: /protein isolate|isolated .*protein|protein concentrate|whey protein|soy(a)? protein|pea protein|milk protein/, k: "sig", clue: true, t: "Protein isolate", d: "Protein extracted from milk, soy or peas. Adds protein or texture. An industrial ingredient in NOVA." },
    { re: /caseinate|\bcasein\b/, k: "sig", clue: true, t: "Caseinate", d: "Milk protein extracted and used as an emulsifier or protein booster. Contains milk." },
    { re: /\bwheat gluten\b|\bvital gluten\b|^gluten$/, k: "sig", clue: true, t: "Added gluten", d: "Wheat protein added on its own to strengthen dough or add protein. Contains gluten." },
    { re: /(partially |fully )?hydrogenated|interesterified/, k: "sig", clue: true, t: "Hydrogenated or interesterified fat", d: "Oil chemically modified to be solid and stable. Partially hydrogenated oils can contain trans fats." },
    { re: /mechanically (separated|recovered)/, k: "sig", clue: true, t: "Mechanically separated meat", d: "Meat recovered from bones by machine. An industrial ingredient." },
    { re: /yeast extract/, k: "sig", clue: true, t: "Yeast extract", d: "A savoury paste made from yeast, rich in glutamate. Works as a flavour enhancer without an E-number." },
    { re: /polydextrose/, k: "sig", clue: true, t: "Polydextrose", d: "A synthetic fibre used as a bulking agent in lower-sugar products." },
    { re: /flavou?r(ing|ings)?\b|\baromas?\b|smoke flavou?r/, k: "sig", clue: true, t: "Flavouring", d: "Puts back or adds taste lost in processing. \"Natural flavouring\" comes from natural sources but is still made in a factory. A NOVA \"cosmetic\" additive." },
    { re: /\bcaffeine\b/, k: "warn", t: "Added caffeine", d: "A stimulant. Worth knowing for children, pregnancy and evening drinks." },
    { re: /carbonated water|sparkling water/, k: "ok", t: "Carbonated water", d: "Water with carbon dioxide dissolved in it." },
    // named additives without a code on the label
    { re: /soy(a)? lecithin|sunflower lecithin|\blecithins?\b/, e: "322" },
    { re: /xanthan/, e: "415" }, { re: /guar gum/, e: "412" }, { re: /locust bean|carob gum/, e: "410" }, { re: /gum arabic|acacia gum/, e: "414" }, { re: /gellan/, e: "418" },
    { re: /carrageenan/, e: "407" }, { re: /\bpectins?\b/, e: "440" }, { re: /\bagar\b/, e: "406" }, { re: /glycerol|glycerine?\b/, e: "422" }, { re: /sorbitol/, e: "420" }, { re: /maltitol/, e: "965" },
    { re: /xylitol/, e: "967" }, { re: /erythritol/, e: "968" }, { re: /aspartame/, e: "951" }, { re: /acesulfame/, e: "950" }, { re: /sucralose/, e: "955" }, { re: /saccharin/, e: "954" }, { re: /stevia|steviol/, e: "960" },
    { re: /mono-? ?and di-?glycerides/, e: "471" }, { re: /citric acid/, e: "330" }, { re: /ascorbic acid/, e: "300" }, { re: /phosphoric acid/, e: "338" }, { re: /lactic acid/, e: "270" }, { re: /malic acid/, e: "296" },
    { re: /acetic acid/, e: "260" }, { re: /sodium citrate/, e: "331" }, { re: /potassium sorbate/, e: "202" }, { re: /sorbic acid/, e: "200" }, { re: /sodium benzoate/, e: "211" }, { re: /calcium propionate/, e: "282" },
    { re: /sodium nitrite/, e: "250" }, { re: /sodium metabisulphite|sodium metabisulfite/, e: "223" }, { re: /sulphur dioxide|sulfur dioxide/, e: "220" }, { re: /tocopherols?/, e: "306" }, { re: /rosemary extract/, e: "392" },
    { re: /sodium bicarbonate|bicarbonate of soda|baking soda/, e: "500" }, { re: /ammonium (bi)?carbonate/, e: "503" }, { re: /diphosphates?/, e: "450" }, { re: /monosodium glutamate|\bmsg\b/, e: "621" },
    { re: /disodium (guanylate|inosinate)/, e: "627" }, { re: /silicon dioxide|silica\b/, e: "551" }, { re: /carmine|cochineal/, e: "120" }, { re: /beetroot red/, e: "162" }, { re: /annatto/, e: "160b" }, { re: /paprika extract/, e: "160c" },
    { re: /curcumin/, e: "100" }, { re: /titanium dioxide/, e: "171" }, { re: /\bcaramel\b/, e: "150" }, { re: /carnauba/, e: "903" }, { re: /shellac/, e: "904" }, { re: /beeswax/, e: "901" }, { re: /calcium carbonate/, e: "170" },
    // more named additives (specific names before the general ones)
    { re: /indigo carmine|indigotine/, e: "132" }, { re: /erythrosine?/, e: "127" }, { re: /tartrazine/, e: "102" }, { re: /sunset yellow/, e: "110" }, { re: /allura red/, e: "129" },
    { re: /ponceau/, e: "124" }, { re: /carmoisine|azorubine/, e: "122" }, { re: /quinoline yellow/, e: "104" }, { re: /brilliant blue/, e: "133" }, { re: /patent blue/, e: "131" },
    { re: /brilliant black/, e: "151" }, { re: /brown ht/, e: "155" }, { re: /green s\b/, e: "142" }, { re: /beta-?carotene|\bcarotenes?\b/, e: "160a" }, { re: /lycopene/, e: "160d" },
    { re: /\blutein\b/, e: "161b" }, { re: /canthaxanthin/, e: "161g" }, { re: /copper chlorophyll|chlorophyllin/, e: "141" }, { re: /chlorophyll/, e: "140" }, { re: /anthocyanins?/, e: "163" },
    { re: /vegetable carbon|carbon black/, e: "153" }, { re: /iron oxides?/, e: "172" },
    { re: /potassium benzoate/, e: "212" }, { re: /calcium benzoate/, e: "213" }, { re: /benzoic acid/, e: "210" }, { re: /methyl ?paraben/, e: "218" }, { re: /ethyl ?paraben/, e: "214" }, { re: /\bparabens?\b/, e: "214" },
    { re: /sodium (bi)?sulphite/, e: "221" }, { re: /potassium metabisulphite/, e: "224" }, { re: /dimethyl dicarbonate|velcorin/, e: "242" }, { re: /natamycin/, e: "235" }, { re: /\bnisin\b/, e: "234" },
    { re: /lysozyme/, e: "1105" }, { re: /potassium nitrite/, e: "249" }, { re: /sodium nitrate/, e: "251" }, { re: /potassium nitrate|saltpet(re|er)/, e: "252" },
    { re: /sodium (di)?acetate/, e: "262" }, { re: /calcium acetate/, e: "263" }, { re: /potassium acetate/, e: "261" }, { re: /sodium propionate/, e: "281" }, { re: /potassium propionate/, e: "283" }, { re: /propionic acid/, e: "280" },
    { re: /sodium lactate/, e: "325" }, { re: /potassium lactate/, e: "326" }, { re: /calcium lactate/, e: "327" }, { re: /potassium citrate/, e: "332" }, { re: /calcium citrate/, e: "333" },
    { re: /tartaric acid/, e: "334" }, { re: /fumaric acid/, e: "297" }, { re: /adipic acid/, e: "355" }, { re: /succinic acid/, e: "363" }, { re: /gluconic acid/, e: "574" },
    { re: /glucono[- ]?delta[- ]?lactone|\bgdl\b/, e: "575" }, { re: /hydrochloric acid/, e: "507" }, { re: /sulphuric acid/, e: "513" },
    { re: /sodium erythorbate|sodium isoascorbate/, e: "316" }, { re: /erythorbic acid/, e: "315" }, { re: /ascorbyl palmitate/, e: "304" }, { re: /sodium ascorbate/, e: "301" }, { re: /calcium ascorbate/, e: "302" },
    { re: /\btbhq\b|tert-?butylhydroquinone/, e: "319" }, { re: /\bbha\b|butylated hydroxyanisole/, e: "320" }, { re: /\bbht\b|butylated hydroxytoluene/, e: "321" }, { re: /propyl gallate/, e: "310" },
    { re: /\bedta\b|calcium disodium/, e: "385" },
    { re: /sodium (acid )?pyrophosphate|disodium (di|pyro)phosphate|tetrasodium (di|pyro)phosphate|\bsapp\b|pyrophosphates?/, e: "450" }, { re: /tripolyphosphate|triphosphates?/, e: "451" },
    { re: /hexametaphosphate|polyphosphates?/, e: "452" }, { re: /sodium aluminium phosphate|sodium aluminum phosphate/, e: "541" },
    { re: /(mono|di|tri)?sodium phosphates?|sodium orthophosphate/, e: "339" }, { re: /(mono|di|tri)?potassium phosphates?/, e: "340" }, { re: /(mono|di|tri)?calcium phosphates?/, e: "341" }, { re: /magnesium phosphates?/, e: "343" },
    { re: /potassium (bi)?carbonate/, e: "501" }, { re: /sodium carbonate|soda ash/, e: "500" }, { re: /magnesium carbonate/, e: "504" }, { re: /sodium hydroxide|\blye\b/, e: "524" }, { re: /potassium hydroxide/, e: "525" },
    { re: /calcium hydroxide|slaked lime|pickling lime|nixtamal/, e: "526" }, { re: /magnesium hydroxide/, e: "528" }, { re: /magnesium oxide/, e: "530" }, { re: /magnesium chloride|\bnigari\b/, e: "511" }, { re: /calcium sulphate|gypsum/, e: "516" },
    { re: /calcium silicate/, e: "552" }, { re: /\btalc\b/, e: "553b" }, { re: /sodium alumin(i)?um silicate/, e: "554" }, { re: /bentonite/, e: "558" }, { re: /kaolin/, e: "559" },
    { re: /(sodium|potassium|calcium) ferrocyanide|ferrocyanides?/, e: "535" }, { re: /ferrous gluconate/, e: "579" }, { re: /stearic acid/, e: "570" }, { re: /magnesium stearate/, e: "470b" }, { re: /calcium stearate/, e: "470a" },
    { re: /polysorbate ?80/, e: "433" }, { re: /polysorbate ?60/, e: "435" }, { re: /polysorbate ?20/, e: "432" }, { re: /polysorbate ?65/, e: "436" }, { re: /polysorbates?/, e: "433" },
    { re: /sodium stearoyl[- ]?(2-)?lactylate|\bssl\b/, e: "481" }, { re: /calcium stearoyl[- ]?(2-)?lactylate/, e: "482" }, { re: /\bdatem\b|diacetyl tartaric/, e: "472e" },
    { re: /\bpgpr\b|polyglycerol polyricinoleate/, e: "476" }, { re: /polyglycerol esters/, e: "475" }, { re: /sucrose esters/, e: "473" }, { re: /ammonium phosphatides?/, e: "442" },
    { re: /sorbitan (mono)?stearate/, e: "491" }, { re: /sorbitan tristearate/, e: "492" }, { re: /propylene glycol alginate/, e: "405" }, { re: /propylene glycol/, e: "1520" },
    { re: /potassium alginate/, e: "402" }, { re: /calcium alginate/, e: "404" }, { re: /sodium alginate|\balginates?\b|alginic acid/, e: "401" },
    { re: /konjac|glucomannan/, e: "425" }, { re: /tragacanth/, e: "413" }, { re: /karaya/, e: "416" }, { re: /tara gum/, e: "417" }, { re: /cassia gum/, e: "427" },
    { re: /cellulose gum|carboxymethyl ?cellulose|\bcmc\b/, e: "466" }, { re: /hydroxypropyl methyl ?cellulose|\bhpmc\b|hypromellose/, e: "464" }, { re: /methyl ?cellulose/, e: "461" }, { re: /hydroxypropyl cellulose/, e: "463" },
    { re: /microcrystalline cellulose|cellulose powder|powdered cellulose/, e: "460" },
    { re: /acetylated distarch adipate/, e: "1422" }, { re: /hydroxypropyl distarch phosphate/, e: "1442" }, { re: /acetylated distarch phosphate/, e: "1414" }, { re: /phosphated distarch phosphate/, e: "1413" },
    { re: /distarch phosphate/, e: "1412" }, { re: /monostarch phosphate/, e: "1410" }, { re: /hydroxypropyl(ated)? starch/, e: "1440" }, { re: /acetylated starch|starch acetate/, e: "1420" },
    { re: /octenyl succinate|\bosa starch\b/, e: "1450" }, { re: /oxidi[sz]ed starch/, e: "1404" },
    { re: /isomalt\b/, e: "953" }, { re: /thaumatin/, e: "957" }, { re: /neohesperidin/, e: "959" }, { re: /advantame/, e: "969" }, { re: /cyclamates?|cyclamic acid/, e: "952" }, { re: /neotame/, e: "961" },
    { re: /lactitol/, e: "966" }, { re: /mannitol/, e: "421" }, { re: /polyglycitol|hydrogenated starch hydrolysates?/, e: "964" },
    { re: /dimethylpolysiloxane|polydimethylsiloxane|dimethicone/, e: "900" }, { re: /candelilla/, e: "902" }, { re: /paraffin|microcrystalline wax/, e: "905" },
    { re: /\bl-?cysteine\b/, e: "920" }, { re: /\bargon\b/, e: "938" }, { re: /nitrous oxide/, e: "942" }, { re: /\bhelium\b/, e: "939" }, { re: /isobutane/, e: "943b" }, { re: /\bbutane\b/, e: "943a" }, { re: /\bpropane\b/, e: "944" },
    { re: /\boxygen\b/, e: "948" }, { re: /quillaia|quillaja/, e: "999" }, { re: /triacetin|glyceryl triacetate/, e: "1518" }, { re: /triethyl citrate/, e: "1505" }, { re: /benzyl alcohol/, e: "1519" }, { re: /pullulan/, e: "1204" },
    { re: /\bglycine\b/, e: "640" }, { re: /monopotassium glutamate/, e: "622" }, { re: /glutamic acid/, e: "620" }, { re: /(disodium )?ribonucleotides?/, e: "635" }, { re: /4-?hexylresorcinol/, e: "586" },
    { re: /\bsulphites?\b|\bsulphiting agents?\b/, k: "warn", t: "Sulphites", d: "Sulphite preservatives (E220 to E228). One of the 14 allergens that must be declared in the EU when above 10 mg/kg. Common in wine, dried fruit and some sausages.", l: L_E },
    { re: /\b(ethanol|ethyl alcohol|alcohol)\b/, k: "warn", t: "Alcohol", d: "Ethanol. In a food label it's often a carrier for flavourings or a preservative in small amounts; in larger amounts it's there as alcohol." },
    { re: /\b(oleoresins?|spice extracts?|herb extracts?|plant extracts?|botanical extracts?)\b/, k: "warn", t: "Plant extract", d: "Flavour or colour concentrated from spices or plants with solvents. Gives strong, consistent flavour in tiny amounts." },
    { re: /cellulose/, e: "460" }, { re: /carbon dioxide/, e: "290" }, { re: /\bnitrogen\b/, e: "941" }, { re: /potassium chloride/, e: "508" }, { re: /calcium chloride/, e: "509" },
    // kitchen staples (NOVA group 2)
    { re: /palm (fat|oil|kernel)/, k: "kitchen", t: "Palm fat", d: "Semi-solid, cheap and stable, so it keeps products firm for months. Rich in saturated fat." },
    { re: /coconut (oil|fat)/, k: "kitchen", t: "Coconut fat", d: "A solid plant fat, high in saturated fat." },
    { re: /\b(sunflower|rapeseed|canola|olive|vegetable|soy(a|bean)?|corn|maize|peanut|groundnut|sesame|cottonseed|linseed)\b.*\b(oils?|fats?)\b|^(vegetable )?(oils?|fats?)$|shortening/, k: "kitchen", t: "Vegetable oil", d: "A cooking fat. On its own, a kitchen staple; check the type and how high it sits in the list." },
    { re: /\bbutter\b(?!milk)|\bghee\b|\blard\b|\bdripping\b|\btallow\b|\bsuet\b|(pork|beef|chicken|duck|goose) fat|schmaltz/, k: "kitchen", t: "Butter or animal fat", d: "A traditional cooking fat.", bf: true },
    { re: /\brusk\b/, k: "kitchen", t: "Rusk", d: "Dry, baked wheat crumbs used to bulk up and bind sausages and burgers in the UK. Contains gluten." },
    { re: /\btapioca\b|\bcassava\b|arrowroot|\bsago\b/, k: "kitchen", t: "Tapioca or root starch", d: "Starch or flour from cassava or other roots. Used to thicken and in gluten-free baking." },
    { re: /\bsalt\b|sea salt|rock salt|sodium chloride|himalayan/, k: "kitchen", t: "Salt", d: "Seasoning and preservative. Check the salt line on the nutrition panel to see how much." },
    { re: /vinegar/, k: "kitchen", t: "Vinegar", d: "A kitchen ingredient used for sourness and preservation." },
    { re: /\bflour\b|semolina/, k: "kitchen", t: "Flour", d: "Ground grain. In the UK, white wheat flour is fortified by law with calcium, iron, niacin and thiamin, which is why those often appear in brackets.", l: L_N },
    { re: /\bstarch\b|cornflour/, k: "kitchen", t: "Starch", d: "Plain starch extracted from maize, potato or wheat. Used to thicken." },
    // basic foods (NOVA group 1)
    { re: /\bwater\b/, k: "ok", t: "Water", d: "Water. In drinks, sauces and bread, it is usually one of the first ingredients." },
    { re: /\byeast\b/, k: "ok", t: "Yeast", d: "Makes bread rise. A traditional ingredient." },
    { re: /sourdough|\blevain\b/, k: "ok", t: "Sourdough", d: "A fermented starter of flour and water. Real sourdough bread rises with it; some \"sourdough\" loaves add a little for flavour and still use baker's yeast." },
    { re: /culture|lactobacillus|lacticaseibacillus|streptococcus|bifidobacter|thermophilus|bulgaricus|acidophilus|probiotics?|bacillus coagulans|lactococcus|penicillium|saccharomyces/, k: "ok", t: "Live cultures", d: "The bacteria (or moulds) that turn milk into yoghurt or cheese, or that are added as probiotics." },
    { re: /chocolate|\bcoating\b|\bfilling\b|\bsauce\b|\bglaze\b|\bicing\b|\bfrosting\b|\bcrumbs?\b|breadcrumbs?|\bbatter\b|biscuit|cookie|\bwafer\b|\bpastry\b|\bcrisped\b|\bpraline\b|\bmarzipan\b|\bfudge\b|\btoffee\b|\bnougat\b|\bjam\b|\bpreparation\b|\bseasoning\b|\bmarinade\b|\bdressing\b|\bstock\b|\bbouillon\b|\bpesto\b|\bmayonnaise\b|\bketchup\b/, k: "warn", t: "Compound ingredient", d: "A recipe inside the recipe. Always read what's inside the brackets: that's where extra sugars, fats and additives often sit." },
    { re: /cocoa (mass|butter|powder|solids|liquor)|\bcocoa\b|cacao/, k: "ok", t: "Cocoa", d: "Part of the cocoa bean. Cocoa butter is the bean's fat; it contains no milk." },
    { re: /(skimmed |whole |semi-skimmed )?milk powder|milk solids|whey powder|\bwhey\b|\bcream\b|\bmilk\b|yog(h)?urt|cheese|buttermilk/, k: "ok", t: "Dairy", d: "A milk ingredient. Powders and whey are dried, concentrated forms of milk." },
    { re: /\beggs?\b|egg (white|yolk|powder)/, k: "ok", t: "Egg", d: "Whole egg or part of it." },
    { re: /\boats?\b|oat flakes|rolled oats|wholegrain|whole grain|wholemeal|\brice\b|\bwheat\b|barley|\brye\b|spelt|quinoa|maize|\bcorn\b|millet|buckwheat|amaranth|sorghum|teff|freekeh|bulgur|couscous|polenta|cornmeal|\bbran\b|\bgerm\b|kamut|khorasan|einkorn|emmer/, k: "ok", t: "Grain", d: "A cereal grain. Look for the word \"whole\" if fibre matters to you." },
    { re: /peanuts?|almonds?|hazelnuts?|walnuts?|cashews?|pecans?|pistachios?|macadamia|brazil nuts?|\bnuts?\b|seeds?\b|sesame/, k: "ok", t: "Nuts or seeds", d: "A whole food. Also a common allergen: check the bold words on EU and UK labels." },
    { re: /\b(beef|pork|chicken|turkey|lamb|ham|bacon|meat|fish|salmon|tuna|cod|prawns?|shrimp)\b/, k: "ok", t: "Meat or fish", d: "Look at the percentage: it tells you how much of the product is really the named meat or fish." },
    { re: /tomato|onion|garlic|carrot|potato|pepper|spinach|pea\b|peas\b|beans?|lentils?|chickpeas?|vegetables?|mushroom|celery|herbs?|spices?|basil|oregano|parsley|cinnamon|vanilla pod|ginger|paprika|turmeric/, k: "ok", t: "Vegetable, herb or spice", d: "A whole food or seasoning." },
    { re: /strawberr|raspberr|blueberr|apple|banana|orange|lemon|lime|mango|pineapple|cherr|grape|raisin|sultana|date|apricot|peach|pear|fruit|coconut/, k: "ok", t: "Fruit", d: "The real fruit. Its percentage tells you how much is really in there, often less than the picture on the front suggests." },
    { re: /vitamin|calcium|\biron\b|niacin|nicotinamide|thiamin|riboflavin|folic acid|folate|zinc|minerals?|cholecalciferol|ergocalciferol|cyanocobalamin|methylcobalamin|pyridoxine|retinol|retinyl|pantothen|biotin|phylloquinone|menaquinone|tocopheryl acetate|ferrous|ferric|iodide|iodate|selenium|selenite|magnesium|potassium iodide|copper|manganese|chromium|molybd|choline|\bdha\b/, k: "ok", t: "Added nutrient", d: "A vitamin or mineral added to the food. In UK white flour some are required by law." },
    { re: /\bjuice\b/, k: "ok", t: "Juice", d: "Fruit or vegetable juice. Concentrated juice can work as a sweetener." }
  ];

  /* ---------- Allergen word-spotting (EU 14) ---------- */
  var ALLERGENS = [
    ["milk", /(?<!coconut |almond |oat |soy |soya |rice |cashew )\bmilk\b|\bcream\b|(?<!cocoa |shea |peanut |nut )\bbutter\b|cheese|\bwhey\b|casein|lactose|yog(h)?urt|\bghee\b/],
    ["eggs", /\beggs?\b/], ["cereals with gluten", /wheat|\brye\b|barley|spelt|kamut|\boats?\b|gluten|semolina/], ["soya", /\bsoy(a|bean)?\b/],
    ["peanuts", /peanut|groundnut/], ["tree nuts", /almond|hazelnut|walnut|cashew|pecan|pistachio|macadamia|brazil nut|\bnuts\b/], ["sesame", /sesame/],
    ["fish", /\bfish\b|salmon|tuna|\bcod\b|anchov|sardine|mackerel/], ["crustaceans", /crustacean|prawn|shrimp|\bcrab\b|lobster|langoustine/], ["molluscs", /mollusc|mussel|oyster|squid|clam|scallop|octopus/],
    ["celery", /celery|celeriac/], ["mustard", /mustard/], ["lupin", /lupin/], ["sulphites", /sulphite|sulfite|sulphur dioxide|sulfur dioxide|\be ?22[0-8]\b/]
  ];

  /* ---------- Parsing ---------- */
  var ECODE = /\b(?:e|ins)\s?-?\s?(\d{3,4})\s?([a-z])?(?:\s?\(?[ivx]+\)?)?(?![\d])/i;

  function splitTop(s, seps) {
    var out = [], depth = 0, cur = "";
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (c === "(" || c === "[" || c === "{") depth++;
      else if ((c === ")" || c === "]" || c === "}") && depth > 0) depth--;
      if (depth === 0 && seps.indexOf(c) !== -1) {
        // keep decimal numbers like 2.5% or 2,5% together
        if ((c === "," || c === ".") && /\d/.test(s[i - 1] || "") && /\d/.test(s[i + 1] || "")) { cur += c; continue; }
        if (c === "." && !/\s/.test(s[i + 1] || " ")) { cur += c; continue; }
        out.push(cur); cur = ""; continue;
      }
      cur += c;
    }
    out.push(cur);
    return out.map(function (x) { return x.trim().replace(/^[\s.:;*•-]+|[\s.:;*•]+$/g, ""); }).filter(Boolean);
  }

  // pull out bracket groups at depth 0: returns { head, groups[] }
  function brackets(s) {
    var head = "", groups = [], depth = 0, cur = "";
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (c === "(" || c === "[") { if (depth === 0) { cur = ""; } else cur += c; depth++; continue; }
      if ((c === ")" || c === "]") && depth > 0) { depth--; if (depth === 0) { groups.push(cur.trim()); } else cur += c; continue; }
      if (depth > 0) cur += c; else head += c;
    }
    if (depth > 0 && cur) groups.push(cur.trim()); // unclosed bracket
    return { head: head.replace(/\s+/g, " ").trim(), groups: groups };
  }

  var PCT = /(\d+(?:[.,]\d+)?)\s?%/;

  function parseItem(raw, inheritedClass) {
    var b = brackets(raw), head = b.head, pct = null, kids = [], quals = [], cls = null;
    var m = head.match(PCT); if (m) { pct = m[1].replace(",", ".") + "%"; head = head.replace(PCT, "").trim(); }
    // "Emulsifier: soy lecithin"
    var colon = head.match(/^([^:]{2,40}):\s*(.*)$/);
    if (colon) {
      var c = findClass(colon[1].toLowerCase());
      if (c) { cls = c; head = colon[2].trim(); }
    }
    var headClass = !cls && findClass(head.toLowerCase()) && head.split(/\s+/).length <= 3 ? findClass(head.toLowerCase()) : null;
    b.groups.forEach(function (g) {
      var gp = g.match(PCT), rest = g.replace(PCT, "").replace(/^[\s,]+|[\s,]+$/g, "");
      if (gp && !rest) { pct = gp[1].replace(",", ".") + "%"; return; }
      var parts = splitTop(g, ",;");
      if (parts.length > 1 || headClass || ECODE.test(g) || (cls && !head)) {
        parts.forEach(function (p) { kids.push(parseItem(p, headClass || cls)); });
      } else { quals.push(g); }
    });
    var item = { name: head || (cls ? cls.fn : raw), raw: raw, pct: pct, kids: kids, quals: quals, cls: cls || inheritedClass || null, isClassOnly: !!headClass && !!kids.length };
    if (!head && cls && kids.length === 0) item.name = cls.fn;
    return item;
  }

  /* ---------- Extra names from Open Food Facts ----------
     assets/decoder-off.js (generated by scripts/make_decoder_off.py) adds thousands of food, ingredient and additive
     names from the Open Food Facts taxonomies. Only used for names the hand-written rules above don't know. */
  var OFF = (typeof window !== "undefined" && window.SD_DECODER_OFF) || null, OFFMAP = null;
  var LANG = (TX && TX.lang) || "en";
  if (OFF) Object.keys(OFF.e).forEach(function (k) {
    if (E[k]) return;
    var x = OFF.e[k];
    E[k] = [LANG !== "en" && x[2] ? x[2] : x[0], x[1] || rangeFn(parseInt(k, 10))];
  });
  function offKey(s) { return norm(s).replace(/\d+(?:[.,]\d+)?\s?%/g, " ").replace(/[^a-z0-9' -]+/g, " ").replace(/\s+/g, " ").trim(); }
  function buildOff() {
    OFFMAP = {};
    var add = function (name, v) {
      if (!name) return;
      var k = offKey(name), s = sing(k);
      if (k.length > 2 && !(k in OFFMAP)) OFFMAP[k] = v;
      if (s.length > 2 && !(s in OFFMAP)) OFFMAP[s] = v;
    };
    OFF.names.forEach(function (r, i) { add(r[1], i); });
    OFF.names.forEach(function (r, i) { add(r[2], i); });
    Object.keys(OFF.enames).forEach(function (n) { add(n, { e: OFF.enames[n] }); });
  }
  var OFF_DROP = /^(organic|bio|fresh|dried|dehydrated|frozen|raw|whole|ground|chopped|sliced|diced|powdered|roasted|toasted|pasteuri[sz]ed|natural|pure|cooked|crushed|grated|peeled|minced|flaked|smoked|salted|unsalted|free[- ]range|wild|farmed|reconstituted|rehydrated|extra|virgin|cold[- ]pressed|refined|unrefined|sweetened|unsweetened|sustainably|sourced|caught|selected|premium|finest|british|french|italian|spanish|greek|european|irish|scottish|welsh)\s+/;
  var OFF_FORM = /\s+(pieces?|chunks?|bits|slices?|cubes?|halves|pulp|flesh|segments?|zest|peel)$/;
  var OFF_VAGUE = /^(powder|extract|concentrate|preparation|mix|mixture|natural|product|base|filling|coating|dough|paste|fat|oil|flavou?r(ing)?|sugar|salt|water|juice|puree|sauce|spices|seeds?|leaf|leaves|meat|flour|starch|syrup|cream|milk|fibre|fiber|protein)s?$/;
  // every word without its plural "s" ("fibres d'agrumes" finds "fibre d'agrume")
  function sing(k) { return k.split(" ").map(function (w) { return w.length > 3 ? w.replace(/s$/, "") : w; }).join(" "); }
  function offGet(k) {
    if (k.length < 3) return null;
    var v = [k, k.replace(/ies$/, "y"), k.replace(/(ch|sh|s|x|o)es$/, "$1"), k.replace(/s$/, ""), sing(k)];
    for (var i = 0; i < v.length; i++) if (v[i] in OFFMAP) return OFFMAP[v[i]];
    return null;
  }
  function offFind(name) {
    if (!OFF) return null;
    if (!OFFMAP) buildOff();
    var s = offKey(name), hit = offGet(s);
    if (hit != null) return hit;
    while (OFF_DROP.test(s)) { s = s.replace(OFF_DROP, ""); hit = offGet(s); if (hit != null) return hit; }
    if (OFF_FORM.test(s)) { s = s.replace(OFF_FORM, ""); hit = offGet(s); if (hit != null) return hit; }
    var w = s.split(" ");
    // English puts the main word last ("red bell peppers" -> bell peppers); French puts it first ("poivrons rouges"; Arabic pages read French labels too)
    for (var i = 1; i < w.length; i++) { var tail = w.slice(i).join(" "); if (!OFF_VAGUE.test(tail) && (hit = offGet(tail)) != null) return hit; }
    if (LANG !== "en") for (var j = w.length - 1; j > 0; j--) { var head = w.slice(0, j).join(" "); if (!OFF_VAGUE.test(head) && (hit = offGet(head)) != null) return hit; }
    return null;
  }
  function offResult(i, item) {
    var r = OFF.names[i], c = OFF.cats[r[0]];
    var nice = (LANG === "fr" && r[2]) || (LANG === "ar" && (r[3] || r[2])) || r[1];
    nice = nice.charAt(0).toUpperCase() + nice.slice(1);
    var t = c.t[LANG] || c.t.en, d = c.d[LANG] || c.d.en;
    // sugars are counted by name in the summary, so each keeps its own
    var res = { k: c.k, clue: !!c.clue, t: c.k === "sugar" ? nice : t, d: d, l: c.k === "sugar" ? L_SUG : (c.clue ? L_N : null), off: true, nice: nice };
    if (item.cls && c.k === "ok") { res.k = item.cls.clue ? "sig" : "warn"; res.clue = item.cls.clue; res.t = tr(item.cls.fn); res.d = L("{why} Here it comes from {name}.", { why: tr(item.cls.why), name: item.name.toLowerCase() }); }
    return res;
  }

  function classify(item) {
    var text = norm(item.name + " " + item.quals.join(" "));
    var res = { k: "unk", clue: false, t: L("Not in our list"), d: L("This name isn't in the decoder's list yet. Most unlisted names are ordinary foods, but if it sounds like a chemical, look it up."), l: null, fn: null, e: null };
    // class-only parent ("Emulsifiers (E471, E322)") or bare class ("flavour enhancer")
    if (item.isClassOnly) {
      var hc = findClass(text);
      return { k: hc.clue ? "sig" : "warn", clue: false, t: tr(hc.fn), d: L("{why} The ingredients inside the brackets are listed below.", { why: tr(hc.why) }), l: L_E };
    }
    var em = text.match(ECODE), entry = null;
    for (var i = 0; i < DICT.length && !em; i++) { if (DICT[i].re.test(text)) { entry = DICT[i]; break; } }
    var offHit = !em && !entry ? offFind(item.name) : null;
    var code = em ? (em[1] + (em[2] || "").toLowerCase()) : (entry && entry.e) || (offHit && offHit.e) || null;
    if (code) {
      var e = E[code] || E[em ? em[1] : code], fnKey = e ? e[1] : rangeFn(parseInt(code, 10));
      var cls = item.cls || findClass(text.replace(ECODE, "")) || null;
      if (!e && !fnKey && !cls) return { k: "unk", clue: false, t: L("Not in our list"), d: L("E{code} isn't a code the decoder knows. Check the spelling on the pack, or look it up with your national food-safety authority.", { code: code.toUpperCase() }), l: L_E };
      var fn = cls ? tr(cls.fn) : (fnKey ? tr(F[fnKey]) : L("Additive"));
      var clue = cls ? cls.clue : !!CLUEF[fnKey];
      var d = (e ? L("E{code} is {name}. ", { code: code.toUpperCase(), name: tr(e[0]) }) : L("E{code} is an additive identifier. ", { code: code.toUpperCase() })) +
        L("Its job here: {job}. ", { job: fn.toLowerCase() }) + (cls ? tr(cls.why) : "") + (e && e[2] ? " " + tr(e[2]) : "") +
        (clue ? L(" This is one of NOVA's \"cosmetic\" additive types, so it counts as a processing clue.") : L(" This type of additive doesn't count as an ultra-processing clue on its own."));
      var nice = e ? tr(e[0]).charAt(0).toUpperCase() + tr(e[0]).slice(1) : item.name;
      var page = PAGES.indexOf(code) !== -1 ? "../additives/e" + code + ".html" : L_E;
      return { k: clue ? "sig" : "warn", clue: clue, t: fn, d: d, l: page, e: "E" + code.toUpperCase(), nice: nice };
    }
    if (entry) {
      if (entry.bf && /cocoa butter|shea butter|peanut butter|nut butter/.test(text)) entry = DICT.filter(function (x) { return x.t === "Cocoa"; })[0];
      res = { k: entry.k, clue: !!entry.clue, t: tr(entry.t), d: tr(entry.d), l: entry.l || null };
      // functional class written on the label but ingredient is a named one we only know as food (e.g. "colour: beetroot red" without code)
      if (item.cls && entry.k === "ok") { res.k = item.cls.clue ? "sig" : "warn"; res.clue = item.cls.clue; res.t = tr(item.cls.fn); res.d = L("{why} Here it comes from {name}.", { why: tr(item.cls.why), name: item.name.toLowerCase() }); }
      return res;
    }
    if (offHit != null && typeof offHit === "number") return offResult(offHit, item);
    if (item.cls) return { k: item.cls.clue ? "sig" : "warn", clue: item.cls.clue, t: tr(item.cls.fn), d: tr(item.cls.why), l: L_E };
    var bare = findClass(text);
    if (bare && text.split(/\s+/).length <= 3) return { k: bare.clue ? "sig" : "warn", clue: bare.clue, t: tr(bare.fn), d: L("{why} The label names the job but not the exact additive.", { why: tr(bare.why) }), l: L_E };
    return res;
  }

  function parseList(text) {
    var notes = [];
    var t = text.replace(/\r/g, "").replace(/ /g, " ");
    t = t.replace(/^\s*(ingredients?|ingr[ée]dients?|zutaten)\s*[:.-]?\s*/i, "");
    // "Red No. 40", "FD&C Yellow No. 5": keep the dot from splitting the name
    t = t.replace(/\b(no)\.\s?(\d)/gi, "$1 $2");
    // advisory and allergen statements
    var adv = t.match(/(may (also )?contain|may contain traces|made (in|on) (a )?(factory|facility|site|line)|produced in a|not suitable for|peut contenir|traces [eé]ventuelles|fabriqu[eé] dans (un|une) (atelier|usine)|ne convient pas)[^.\n]*/gi) || [];
    adv.forEach(function (a) { notes.push(a.trim()); t = t.replace(a, ""); });
    var cont = t.match(/\b(contains|contient)\s*:[^.\n]*/gi) || [];
    cont.forEach(function (a) { notes.push(a.trim()); t = t.replace(a, ""); });
    t = t.replace(/\n+/g, ", ");
    var parts = splitTop(t, ",;.");
    // "emulsifiers: E471, E472e" -> class carries over to following additive-looking items
    var items = [], carry = null;
    parts.forEach(function (p) {
      var it = parseItem(p, null);
      if (it.cls && /:\s*$|:/.test(p.split("(")[0])) carry = it.cls;
      else if (carry && (ECODE.test(p) || DICT.some(function (d) { return d.e && d.re.test(norm(p)); }))) it.cls = carry;
      else carry = null;
      items.push(it);
    });
    return { items: items, notes: notes, body: t };
  }

  // for the translation checks (scripts/decoder_strings.js); not used by the page
  if (typeof window !== "undefined") window.SD_DECODER_DATA = { F: F, E: E, DICT: DICT, CLASSES: CLASSES, ALLERGENS: ALLERGENS, SAMPLES: SAMPLES };

  /* ---------- Analysis & rendering ---------- */
  var $ = function (id) { return document.getElementById(id); };
  var LABEL = { ok: L("Basic ingredient"), kitchen: L("Kitchen staple"), sugar: L("Sugar name"), warn: L("Additive"), sig: L("Processing clue"), unk: L("Not in our list") };
  function el(tag, cls, txt) { var x = document.createElement(tag); if (cls) x.className = cls; if (txt != null) x.textContent = txt; return x; }

  function decode() {
    var text = $("list").value.trim();
    $("err").textContent = "";
    if (text.length < 3) { $("err").textContent = L("Paste an ingredient list first, or tap one of the examples."); $("results").hidden = true; return; }
    var parsed = parseList(text), stats = { n: 0, sugars: {}, add: 0, clues: [], kitchen: 0, basic: 0, unk: 0, cosmetic: 0 }, top = [];

    function walk(items, depth, ul) {
      items.forEach(function (it, idx) {
        var c = classify(it);
        if (!it.isClassOnly) {
          stats.n++;
          if (c.k === "sugar") stats.sugars[c.t] = 1;
          if (c.e || ((c.k === "warn" || c.k === "sig") && it.cls)) stats.add++;
          if (c.clue) stats.clues.push(it.name);
          if (c.k === "kitchen" || c.k === "sugar") stats.kitchen++;
          if (c.k === "ok") stats.basic++;
          if (c.k === "unk") stats.unk++;
        }
        if (depth === 0 && top.length < 3) top.push(it.name + (it.pct ? " (" + it.pct + ")" : ""));
        var li = el("li", "ing " + c.k), head = el("div", "top");
        if (depth === 0) head.appendChild(el("span", "pos", "#" + (idx + 1)));
        var nm = it.name + (it.quals.length ? " (" + it.quals.join(", ") + ")" : "") + (it.pct ? " · " + it.pct : "");
        if ((c.e || c.off) && c.nice && c.nice.toLowerCase() !== it.name.toLowerCase()) nm += "  →  " + c.nice;
        head.appendChild(el("span", "nm", nm));
        head.appendChild(el("span", "tag " + c.k, c.k === "warn" || (c.k === "sig" && (c.e || it.cls || it.isClassOnly)) ? c.t + (c.e ? " · " + c.e : "") : LABEL[c.k]));
        if (c.k === "sugar" && c.clue) head.appendChild(el("span", "tag sig", L("Processing clue")));
        li.appendChild(head);
        var d = el("div", "d", c.k === "warn" || c.k === "sig" || c.k === "unk" || c.k === "sugar" ? c.d : (c.t !== LABEL[c.k] ? c.t + ". " : "") + c.d);
        if (c.k === "warn" || c.k === "sig" || c.k === "unk" || c.k === "sugar") { /* title already shown in tag */ }
        if (c.l) { d.appendChild(document.createTextNode(" ")); var a = el("a", null, L("Learn more →")); a.href = c.l; d.appendChild(a); }
        li.appendChild(d);
        if (it.kids.length) {
          if (!it.isClassOnly && c.k !== "warn" && c.k !== "sig") d.appendChild(document.createTextNode(L(" Contains its own ingredients (a recipe inside the recipe):")));
          var sub = el("ul", "kids"); walk(it.kids, depth + 1, sub); li.appendChild(sub);
        }
        ul.appendChild(li);
      });
    }
    var ul = $("ings"); ul.innerHTML = ""; walk(parsed.items, 0, ul);

    var nSug = Object.keys(stats.sugars).length, nClue = stats.clues.length;
    $("sIng").textContent = stats.n; $("sSug").textContent = nSug; $("sAdd").textContent = stats.add; $("sSig").textContent = nClue;

    // NOVA estimate
    var g, h, p;
    if (nClue > 0) {
      g = 4; h = L("Possible ultra-processed formulation (NOVA group 4)");
      var uniq = stats.clues.filter(function (x, i, arr) { return arr.indexOf(x) === i; });
      p = (nClue > 1 ? L("The list contains {n} processing clues: {list}", { n: nClue, list: uniq.slice(0, 5).join(", ") })
                     : L("The list contains {n} processing clue: {list}", { n: nClue, list: uniq.slice(0, 5).join(", ") })) +
        (uniq.length > 5 ? L(" and more") : "") + L(". These can be clues associated with ultra-processed formulations, but a clue alone does not confirm NOVA group 4. The full formulation and purpose of additives matter; treat this as a screening estimate, not a formal classification.");
    } else if (stats.n === 1 && stats.kitchen === 1) {
      g = 2; h = L("A kitchen ingredient (NOVA group 2)"); p = L("A single culinary ingredient, like oil, sugar, salt or flour, used to cook with.");
    } else if (stats.kitchen > 0 || stats.add > 0) {
      g = 3; h = L("Likely processed (NOVA group 3)"); p = L("Foods combined with kitchen ingredients such as salt, sugar or oil") + (stats.add ? L(", plus additives that preserve rather than cosmetically change the food") : "") + L(". Think bread from a bakery, cheese or salted nuts.");
    } else {
      g = 1; h = L("Looks minimally processed (NOVA group 1)"); p = L("Only basic foods recognised, with no added salt, sugar, oil or cosmetic additives.");
    }
    if (stats.unk) p += stats.unk > 1 ? L(" {n} names weren't recognised, which can change the estimate.", { n: stats.unk }) : L(" {n} name wasn't recognised, which can change the estimate.", { n: stats.unk });
    var nova = $("nova"); nova.className = "nova g" + g; nova.innerHTML = "";
    nova.appendChild(el("div", "g", L("Processing estimate")));
    nova.appendChild(el("h3", null, h)); nova.appendChild(el("p", null, p));
    var sc = el("div", "scale"); for (var i = 1; i <= 4; i++) sc.appendChild(el("i", i <= g ? "on" : "")); nova.appendChild(sc);

    // observations
    var obs = $("obs"); obs.innerHTML = "";
    function ob(txt, cls) { obs.appendChild(el("li", cls || "", txt)); }
    if (top.length) ob(L("First three ingredients: {list}. Ingredients are generally listed in descending order by weight. These are the largest individual ingredients, but they do not necessarily make up most of the product together.", { list: top.join(", ") }));
    if (nSug >= 2) ob(L("This list uses {n} different sugar names ({list}). Added together, sugars could rank higher in the list than any single one does. Check the sugars line on the nutrition panel.", { n: nSug, list: Object.keys(stats.sugars).join(", ") }));
    var anyKids = parsed.items.some(function (x) { return x.kids.length && !x.isClassOnly; });
    if (anyKids) ob(L("There's at least one compound ingredient: an ingredient with its own recipe in brackets. Those inner ingredients count too, and they're decoded below."));
    var all = norm(parsed.body), found = [];
    ALLERGENS.forEach(function (a) { if (a[1].test(all)) found.push(tr(a[0])); });
    if (found.length) ob(L("Allergen words spotted: {list}. This is simple word-spotting, not an allergen check. Always read the pack, where EU and UK labels show allergens in bold.", { list: found.join(", ") }), "allergen");
    parsed.notes.forEach(function (n) {
      var isContains = /^(contains|contient)\s*:/i.test(n);
      ob(L("Label statement: \"{text}\". ", { text: n }) + (isContains
        ? L("A \"Contains\" line lists allergens that are part of the recipe.")
        : L("Wording like this is a voluntary cross-contact warning, not a recipe ingredient.")), "allergen");
    });

    // offer line that matches what this label just showed
    var ol = L("Supermarket Decoder teaches you the few names that matter, so you can read a label like this one in your head while you shop.");
    if (nClue >= 3) ol = L("This label has {n} processing clues. Supermarket Decoder shows you how to spot them in seconds, in the aisle, before the pack goes in your trolley.", { n: nClue });
    else if (nSug >= 2) ol = L("This label hides {n} different sugar names. Supermarket Decoder teaches you the sugar names to look for, so you catch them at the shelf in seconds.", { n: nSug });
    else if (g <= 2) ol = L("This one looks simple. Supermarket Decoder shows you how to find labels like it fast, in the 30-second scan you can do at the shelf.");
    $("offerLine").textContent = ol;

    $("results").hidden = false;
    try { history.replaceState(null, "", "#list=" + encodeURIComponent(text)); } catch (e) {}
  }

  $("go").addEventListener("click", function () { decode(); $("results").scrollIntoView({ behavior: "smooth", block: "start" }); });
  $("list").addEventListener("keydown", function (e) { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) decode(); });
  $("clear").addEventListener("click", function () { $("list").value = ""; $("results").hidden = true; $("err").textContent = ""; try { history.replaceState(null, "", location.pathname); } catch (e) {} $("list").focus(); });
  Array.prototype.forEach.call(document.querySelectorAll("[data-sample]"), function (b) {
    b.addEventListener("click", function () { $("list").value = (TX && TX.samples && TX.samples[b.getAttribute("data-sample")]) || SAMPLES[b.getAttribute("data-sample")]; decode(); });
  });
  $("share").addEventListener("click", function () {
    var url = location.href, done = function () { $("toast").textContent = L("Link copied. Anyone who opens it sees this result."); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () { prompt(L("Copy this link:"), url); });
    else prompt(L("Copy this link:"), url);
  });

  // Compact demo links avoid putting a long example ingredient list in a public URL.
  var sampleLink = location.hash.match(/^#sample=(bar|bread|cola|yog)$/);
  if (sampleLink && SAMPLES[sampleLink[1]]) {
    $("list").value = (TX && TX.samples && TX.samples[sampleLink[1]]) || SAMPLES[sampleLink[1]];
    decode();
    try { history.replaceState(null, "", "#sample=" + sampleLink[1]); } catch (e) {}
  } else {
    // Custom lists remain in the URL fragment so the server does not receive the text.
    var m = location.hash.match(/^#list=(.*)$/);
    if (m) { try { $("list").value = decodeURIComponent(m[1]); decode(); } catch (e) {} }
  }
})();
