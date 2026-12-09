"""Français : le jeu « Lequel est le plus transformé ? ». Mêmes groupes et codes que l’anglais (vérifié par i18n/guard.py)."""

TR = {
    "yogurt": dict(
        a=dict(name="Yaourt à la fraise", ingredients="lait, sucre, fraises, amidon modifié, épaississant : E407, arôme, colorant"),
        b=dict(name="Yaourt nature", ingredients="lait, ferments lactiques"),
        why="Le yaourt nature est du groupe 1 de NOVA : du lait fermenté avec des ferments. Le yaourt à la fraise est du groupe 4 : NOVA y range les yaourts aux fruits, et sa liste contient un épaississant, un arôme et un colorant."),
    "oats": dict(
        a=dict(name="Flocons d’avoine", ingredients="avoine"),
        b=dict(name="Céréales soufflées sucrées", ingredients="farine de maïs, sucre, sel, arôme, émulsifiant : E471"),
        why="Les flocons d’avoine nature sont du groupe 1. Les céréales soufflées sont du groupe 4 : selon NOVA, des céréales nature deviennent ultra-transformées quand on y ajoute arômes ou colorants, et celles-ci contiennent aussi un émulsifiant."),
    "bread": dict(
        a=dict(name="Pain de mie en sachet", ingredients="farine de blé, eau, sucre, huile de colza, levure, sel, émulsifiant : E471, conservateur : propionate de calcium"),
        b=dict(name="Pain de boulangerie", ingredients="farine de blé, eau, sel, levure"),
        why="NOVA classe le pain fait seulement de farine, d’eau, de sel et de levure dans le groupe 3. Un émulsifiant comme le E471 fait passer un pain dans le groupe 4."),
    "chickpeas": dict(
        a=dict(name="Pois chiches secs", ingredients="pois chiches"),
        b=dict(name="Pois chiches en conserve", ingredients="pois chiches, eau, sel"),
        why="Les pois chiches secs sont du groupe 1. En conserve avec du sel, ils deviennent un aliment transformé du groupe 3 : un aliment du groupe 1 plus du sel, conservé par appertisation (en conserve)."),
    "chocolate-milk": dict(
        a=dict(name="Boisson lactée chocolatée", ingredients="lait, sucre, cacao, stabilisant : E407, arôme"),
        b=dict(name="Lait", ingredients="lait"),
        why="Le lait pasteurisé est du groupe 1. NOVA range les boissons lactées et les boissons au cacao dans le groupe 4, et celle-ci contient un stabilisant et un arôme."),
    "orange": dict(
        a=dict(name="Orange", ingredients="orange"),
        b=dict(name="Soda à l’orange", ingredients="eau gazéifiée, sucre, jus d’orange à base de concentré, acidifiant : E330, arômes, colorant, conservateur : E211"),
        why="Une orange entière est du groupe 1. Les sodas sont du groupe 4 ; celui-ci contient des arômes et un colorant, et NOVA compte aussi le concentré de jus de fruit parmi les substances qui signalent un aliment ultra-transformé."),
    "cheese": dict(
        a=dict(name="Fromage", ingredients="lait, sel, ferments, présure"),
        b=dict(name="Tranches de fromage fondu", ingredients="fromage, eau, lait en poudre, beurre, sels de fonte, sel, colorant"),
        why="Un fromage simple fait de lait et de sel est du groupe 3. Les tranches sont du groupe 4 à cause des sels de fonte et du colorant, deux des additifs que NOVA utilise pour repérer les aliments ultra-transformés."),
    "spread": dict(
        a=dict(name="Margarine", ingredients="huiles végétales, eau, sel, émulsifiant : E322, arôme, colorant"),
        b=dict(name="Beurre", ingredients="crème"),
        why="Le beurre est du groupe 2, un ingrédient culinaire tiré du lait. NOVA range les margarines et autres matières grasses à tartiner dans le groupe 4 ; celle-ci contient un émulsifiant, un arôme et un colorant."),
    "ham": dict(
        a=dict(name="Filet de dinde frais", ingredients="dinde"),
        b=dict(name="Jambon de dinde cuit en tranches", ingredients="dinde, eau, sel, antioxydant : ascorbate de sodium, conservateur : E250"),
        why="La viande fraîche est du groupe 1. NOVA range le jambon et les autres viandes salées ou salaisonnées dans le groupe 3. Des conservateurs comme le E250 peuvent aussi être utilisés dans les aliments du groupe 3."),
    "hot-dogs": dict(
        a=dict(name="Saucisses à hot-dog au poulet", ingredients="poulet, eau, fécule de pomme de terre, sel, dextrose, arômes, stabilisant : diphosphates, conservateur : E250"),
        b=dict(name="Jambon de dinde cuit en tranches", ingredients="dinde, eau, sel, antioxydant : ascorbate de sodium, conservateur : E250"),
        why="Les deux contiennent du E250, qui, selon NOVA, peut aussi être utilisé dans les aliments transformés. Les saucisses sont du groupe 4 : NOVA y range les hot-dogs, et le dextrose et les arômes figurent sur sa liste des marqueurs d’ultra-transformation."),
    "noodles": dict(
        a=dict(name="Pâtes sèches", ingredients="semoule de blé dur, eau"),
        b=dict(name="Nouilles instantanées", ingredients="farine de blé, huile de palme, sel, exhausteur de goût : E621, arômes, colorant"),
        why="NOVA classe les pâtes faites seulement de farine et d’eau dans le groupe 1. Les nouilles instantanées sont citées dans le groupe 4, avec un exhausteur de goût, des arômes et un colorant."),
    "diet-cola": dict(
        a=dict(name="Cola light", ingredients="eau gazéifiée, colorant : E150d, acidifiant : acide phosphorique, édulcorants : E951 et acésulfame K, arômes, caféine"),
        b=dict(name="Eau minérale plate", ingredients="eau minérale naturelle"),
        why="L’eau de boisson est du groupe 1. Les sodas sont du groupe 4, et celui-ci contient un colorant, des édulcorants et des arômes."),
    "cola": dict(
        a=dict(name="Pur jus de pomme", ingredients="pommes"),
        b=dict(name="Cola", ingredients="eau gazéifiée, sucre, colorant : E150d, acidifiant : acide phosphorique, arômes, caféine"),
        why="Un jus pressé et pasteurisé, sans rien d’ajouté, est du groupe 1. Le cola est un soda, du groupe 4, avec un colorant et des arômes."),
    "cereal-bar": dict(
        a=dict(name="Miel", ingredients="miel"),
        b=dict(name="Barre de céréales au miel", ingredients="avoine, sirop de glucose, miel, huile végétale, sucre, arôme, émulsifiant : E322"),
        why="Le miel est du groupe 2, un ingrédient culinaire. NOVA range les barres de céréales dans le groupe 4 ; celle-ci contient un arôme et un émulsifiant."),
    "peas": dict(
        a=dict(name="Petits pois en conserve", ingredients="petits pois, eau, sucre, sel"),
        b=dict(name="Petits pois surgelés", ingredients="petits pois"),
        why="La surgélation est une transformation minimale, donc les petits pois surgelés sont du groupe 1. En conserve avec du sucre et du sel, ils sont du groupe 3."),
    "creamer": dict(
        a=dict(name="Lait pasteurisé", ingredients="lait"),
        b=dict(name="Blanchisseur de café", ingredients="sirop de glucose, graisse végétale, protéines de lait, stabilisant, émulsifiant : E471, arôme"),
        why="Le lait pasteurisé, sans rien d’ajouté, est du groupe 1. Le blanchisseur de café est du groupe 4 : son émulsifiant et son arôme sont des marqueurs d’ultra-transformation."),
    "crisps": dict(
        a=dict(name="Chips empilables", ingredients="pomme de terre déshydratée, huile végétale, farine de riz, amidon de blé, maltodextrine, émulsifiant : E471, sel, exhausteur de goût : E621"),
        b=dict(name="Pommes de terre", ingredients="pommes de terre"),
        why="Les pommes de terre sont du groupe 1. Les chips sont du groupe 4 : un snack emballé, avec de la maltodextrine, un émulsifiant et un exhausteur de goût."),
    "coffee": dict(
        a=dict(name="Grains de café torréfiés", ingredients="café"),
        b=dict(name="Mélange de café soluble, sucre et blanchisseur", ingredients="sucre, sirop de glucose, café soluble, graisse végétale, protéines de lait, stabilisant, émulsifiant : E471, arôme"),
        why="Le café torréfié est du groupe 1. Le mélange est du groupe 4 à cause de son émulsifiant et de son arôme."),
    "stock": dict(
        a=dict(name="Bouillon cube", ingredients="sel, graisse de palme, exhausteur de goût : E621, extrait de levure, sucre, épices, arôme"),
        b=dict(name="Sel", ingredients="sel"),
        why="Le sel est du groupe 2, un ingrédient culinaire. Le bouillon cube est du groupe 4 : il contient un exhausteur de goût et un arôme, et NOVA compte les extraits de levure parmi les produits ultra-transformés."),
    "rice": dict(
        a=dict(name="Riz nature", ingredients="riz"),
        b=dict(name="Riz instantané aromatisé en pot", ingredients="riz, maltodextrine, arômes, exhausteur de goût : E621, huile de palme, colorant"),
        why="Le riz nature est du groupe 1. Le riz en pot est du groupe 4 : maltodextrine, arômes, exhausteur de goût et colorant sont tous des marqueurs d’ultra-transformation."),
    "orange-drink": dict(
        a=dict(name="Boisson plate goût orange", ingredients="eau, sucre, jus d’orange à base de concentré, acidifiant : E330, arôme, édulcorant : sucralose, colorant"),
        b=dict(name="Pur jus d’orange", ingredients="oranges"),
        why="Un jus pasteurisé sans sucre, édulcorant ni arôme ajouté est du groupe 1. NOVA range les boissons aux fruits dans le groupe 4 ; celle-ci contient un arôme, un édulcorant et un colorant."),
    "cake-mix": dict(
        a=dict(name="Farine de blé", ingredients="farine de blé"),
        b=dict(name="Préparation pour gâteau", ingredients="farine de blé, sucre, amidon modifié, émulsifiant : E471, poudres à lever, arôme, colorant"),
        why="La farine est du groupe 1 dans le tableau de NOVA. Les préparations pour gâteau sont citées dans le groupe 4, avec un émulsifiant, un arôme et un colorant."),
    "salmon": dict(
        a=dict(name="Saumon fumé", ingredients="saumon, sel"),
        b=dict(name="Saumon frais", ingredients="saumon"),
        why="Le poisson frais est du groupe 1. Le poisson salé et fumé est cité dans le groupe 3 : le salage et le fumage le conservent."),
    "sweets": dict(
        a=dict(name="Sucre", ingredients="sucre"),
        b=dict(name="Bonbons gélifiés", ingredients="sirop de glucose, sucre, gélatine, acidifiant : E330, arômes, colorants, agent d’enrobage"),
        why="Le sucre est du groupe 2, un ingrédient culinaire. Les bonbons sont cités dans le groupe 4, avec des arômes, des colorants et un agent d’enrobage."),
    "lentils": dict(
        a=dict(name="Lentilles en conserve", ingredients="lentilles, eau, sel"),
        b=dict(name="Lentilles sèches", ingredients="lentilles"),
        why="Les lentilles sèches sont du groupe 1. NOVA range les légumineuses en conserve dans la saumure dans le groupe 3 : un aliment du groupe 1 avec du sel, conservé par appertisation (en conserve)."),
    "mayonnaise": dict(
        a=dict(name="Œufs", ingredients="œufs"),
        b=dict(name="Mayonnaise en bocal", ingredients="huile de colza, eau, jaune d’œuf, vinaigre, amidon modifié, sucre, sel, arôme, conservateur"),
        why="Les œufs sont du groupe 1. Cette mayonnaise est du groupe 4 à cause de son arôme, l’un des additifs que NOVA utilise pour repérer les aliments ultra-transformés."),
    "nut-spread": dict(
        a=dict(name="Pâte à tartiner chocolat-noisettes", ingredients="sucre, huile de palme, noisettes, cacao, lait écrémé en poudre, émulsifiant : E322, vanilline"),
        b=dict(name="Beurre de cacahuète", ingredients="cacahuètes, sel"),
        why="Des cacahuètes avec du sel forment un aliment du groupe 3. La pâte chocolatée est du groupe 4 : un émulsifiant et de la vanilline, un arôme."),
    "tomatoes": dict(
        a=dict(name="Tomates fraîches", ingredients="tomates"),
        b=dict(name="Tomates concassées en conserve", ingredients="tomates, jus de tomate, sel, acidifiant : E330"),
        why="Les tomates fraîches sont du groupe 1. En conserve avec du sel, elles sont du groupe 3 ; un acidifiant qui aide à les conserver n’y change rien."),
    "flavoured-water": dict(
        a=dict(name="Eau aromatisée", ingredients="eau, arômes, acidifiant : E330, édulcorant : sucralose, conservateur : E211"),
        b=dict(name="Eau du robinet", ingredients="eau"),
        why="L’eau du robinet est du groupe 1. Les arômes et l’édulcorant font passer l’eau aromatisée dans le groupe 4."),
    "iced-tea": dict(
        a=dict(name="Feuilles de menthe fraîche", ingredients="menthe"),
        b=dict(name="Thé glacé en poudre", ingredients="sucre, acidifiant : E330, thé soluble, arômes, édulcorant : E951"),
        why="Les herbes aromatiques fraîches sont du groupe 1. Le thé glacé en poudre est du groupe 4 à cause de ses arômes et de son édulcorant."),
    "cheese-puffs": dict(
        a=dict(name="Soufflés au maïs goût fromage", ingredients="maïs, huile végétale, fromage en poudre, lactosérum en poudre, sel, exhausteur de goût : E621, colorant"),
        b=dict(name="Fromage", ingredients="lait, sel, ferments, présure"),
        why="Un fromage simple est du groupe 3. Les snacks emballés sont du groupe 4 ; ces soufflés sont façonnés par extrusion et contiennent un exhausteur de goût et un colorant."),
}
