"""Français : le produit de la semaine. Mêmes codes et chiffres que l’anglais (vérifié par i18n/guard.py)."""

TR = {
    "uht-milk": dict(
        product="Lait longue conservation (UHT)",
        summary="Une brique de lait qui se garde sur une étagère jusqu’à son ouverture. Trois mots de l’étiquette expliquent comment.",
        decode=[
            ["UHT", "Le lait a été chauffé bien au-delà de l’ébullition pendant un temps très court, puis refroidi. Avec un conditionnement stérile, cela lui permet de se garder hors du réfrigérateur jusqu’à son ouverture."],
            ["Homogénéisé", "La matière grasse a été cassée en minuscules gouttelettes, si bien qu’aucune couche de crème ne se forme à la surface."],
            ["Longue conservation", "Le lait a été conditionné dans une brique stérile, dans une zone sans germes, pour qu’aucun germe ne puisse entrer pendant le remplissage."],
        ],
    ),
    "orange-juice": dict(
        product="Jus d’orange à base de concentré",
        summary="Un jus qui a voyagé sous forme de concentré épais et a retrouvé son eau plus tard. Voici ce que veulent dire les mots.",
        decode=[
            ["À base de concentré", "Une partie de l’eau du jus a été retirée pour qu’il prenne moins de place pendant le transport, puis rajoutée plus tard, en général dans le pays où il est vendu."],
            ["Pasteurisé", "Le jus a été chauffé juste assez pour tuer les germes qui rendent malade, puis refroidi rapidement."],
            ["Derrière l’étiquette : le Brix", "Une mesure contrôlée à l’usine : elle montre si l’eau rajoutée ramène le jus à sa concentration normale."],
        ],
    ),
    "sliced-bread": dict(
        product="Pain de mie en sachet",
        summary="Pourquoi un pain de mie en sachet reste moelleux plus longtemps que le pain de boulangerie, et ce que veut dire sa date.",
        decode=[
            ["Émulsifiant : E471", "Mono- et diglycérides d’acides gras. Ils lient le gras et l’eau et ralentissent le rassissement, donc la mie reste moelleuse plus longtemps."],
            ["À consommer de préférence avant", "Une date de qualité, pas de sécurité : après cette date, le pain peut en général encore être mangé sans risque, mais il n’est peut-être plus aussi bon."],
        ],
    ),
    "bagged-salad": dict(
        product="Salade en sachet",
        summary="Des feuilles de salade dans un sachet fermé. Les mots du sachet parlent de l’air à l’intérieur et de la date.",
        decode=[
            ["Conditionné sous atmosphère protectrice", "L’air du sachet a été remplacé par un mélange de gaz qui ralentit l’altération."],
            ["À conserver au réfrigérateur", "Le mélange de gaz ne remplace pas le réfrigérateur : les feuilles doivent rester au froid. Une fois le sachet ouvert, le gaz s’échappe et les feuilles s’abîment au rythme normal."],
            ["À consommer jusqu’au", "Une date de sécurité : ne mangez pas la salade après cette date, même si son aspect et son odeur semblent normaux."],
        ],
    ),
    "canned-chickpeas": dict(
        product="Pois chiches en conserve",
        summary="Des pois chiches qui se gardent des années dans une boîte fermée. Le secret : les chauffer après avoir fermé la boîte.",
        decode=[
            ["Conserve", "Les pois chiches ont d’abord été enfermés dans la boîte, puis chauffés sous pression dans un autoclave ; la boîte fermée se garde donc des années."],
            ["Derrière l’étiquette : commercialement stérile", "Tous les germes n’ont pas disparu, mais aucun de ceux qui restent ne peut se développer dans la boîte fermée à température ambiante."],
            ["Après ouverture, à conserver au réfrigérateur", "C’est la fermeture hermétique qui empêche les germes d’entrer. Une fois la boîte ouverte, cette protection disparaît : suivez les conseils de conservation de l’étiquette."],
        ],
    ),
    "sliced-ham": dict(
        product="Jambon cuit en tranches",
        summary="Pourquoi le jambon est rose, à quoi sert le gaz dans la barquette, et ce que veut dire sa date.",
        decode=[
            ["Conservateur : E250", "Nitrite de sodium. Il protège les charcuteries contre la bactérie responsable du botulisme, et c’est lui qui donne au jambon sa couleur rose plutôt que grise."],
            ["Conditionné sous atmosphère protectrice", "L’air de la barquette a été remplacé par un mélange de gaz qui ralentit l’altération ; la barquette doit quand même aller au réfrigérateur."],
            ["À consommer jusqu’au", "Une date de sécurité : ne mangez pas le jambon après cette date, même si son aspect et son odeur semblent normaux."],
        ],
    ),
    "chocolate-milk": dict(
        product="Boisson lactée au chocolat",
        summary="Une boisson chocolatée longue conservation où le cacao ne se dépose pas au fond. Trois mots l’expliquent.",
        decode=[
            ["Stabilisant : carraghénanes (E407)", "Les carraghénanes sont tirés d’algues rouges. Ils se lient aux protéines du lait ; dans le lait chocolaté, ils empêchent le cacao de se déposer au fond."],
            ["UHT", "La boisson a été chauffée bien au-delà de l’ébullition pendant un temps très court, puis conditionnée dans une brique stérile ; la brique fermée se garde donc hors du réfrigérateur."],
            ["Homogénéisé", "La matière grasse a été cassée en minuscules gouttelettes, si bien qu’aucune couche de crème ne se forme à la surface."],
        ],
    ),
    "diet-cola": dict(
        product="Cola light",
        summary="Sucré presque sans calories, et du même brun dans chaque bouteille. Les codes d’additifs que vous pouvez voir sur l’étiquette d’un cola light.",
        decode=[
            ["Édulcorant : E951", "Aspartame. Il est si sucrant qu’une toute petite quantité remplace beaucoup de sucre, presque sans calories."],
            ["Colorant : E150d", "Caramel colorant. Il donne la même couleur brune à chaque bouteille et, aux doses utilisées, n’ajoute presque pas de goût."],
            ["Contient une source de phénylalanine", "L’aspartame contient de la phénylalanine, que les personnes atteintes de phénylcétonurie (PCU), une maladie génétique, ne peuvent pas dégrader correctement. Cet avertissement leur est destiné."],
        ],
    ),
}
