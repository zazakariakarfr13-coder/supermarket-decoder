"""Français : le produit de la semaine. Mêmes codes et chiffres que l’anglais (vérifié par i18n/guard.py)."""

TR = {
    "uht-milk": dict(
        product="Lait longue conservation (UHT)",
        summary="Une brique de lait qui se garde des mois sur une étagère. Trois mots sur l’emballage expliquent comment.",
        decode=[
            ["UHT", "Le lait a été chauffé bien au-delà de l’ébullition pendant un temps très court, puis refroidi. C’est ce qui lui permet de se garder hors du réfrigérateur jusqu’à son ouverture."],
            ["Homogénéisé", "La matière grasse a été cassée en minuscules gouttelettes, si bien qu’aucune couche de crème ne se forme à la surface."],
            ["Longue conservation", "Le lait a été versé dans une brique stérile, dans une zone sans germes. Une fois ouvert, il doit aller au réfrigérateur comme le lait frais."],
        ],
    ),
    "orange-juice": dict(
        product="Jus d’orange à base de concentré",
        summary="Un jus qui a voyagé sous forme de concentré épais et a retrouvé son eau plus tard. Voici ce que veulent dire les mots.",
        decode=[
            ["À base de concentré", "Une partie de l’eau du jus a été retirée pour qu’il prenne moins de place pendant le transport, puis rajoutée plus tard, en général dans le pays où il est vendu."],
            ["Pasteurisé", "Le jus a été chauffé juste assez pour tuer les germes qui rendent malade, puis refroidi rapidement."],
            ["Brix", "Il n’est pas imprimé sur la plupart des emballages, mais il est contrôlé à l’usine : il montre si l’eau rajoutée ramène le jus à sa concentration normale."],
        ],
    ),
    "sliced-bread": dict(
        product="Pain de mie en sachet",
        summary="Pourquoi un pain de mie en sachet reste moelleux plus longtemps que le pain de boulangerie, et ce que veut dire sa date.",
        decode=[
            ["Émulsifiant : E471", "Mono- et diglycérides d’acides gras. Ils lient le gras et l’eau et ralentissent le rassissement, donc la mie reste moelleuse plus longtemps."],
            ["À consommer de préférence avant", "Une date de qualité, pas de sécurité : après cette date, le pain peut en général encore être mangé sans risque, mais il n’est peut-être plus à son meilleur."],
        ],
    ),
    "bagged-salad": dict(
        product="Salade en sachet",
        summary="Des feuilles lavées dans un sachet gonflé. Les mots du sachet parlent de l’air à l’intérieur et de la date.",
        decode=[
            ["Conditionné sous atmosphère protectrice", "L’air du sachet a été remplacé par un mélange de gaz qui ralentit l’altération."],
            ["À conserver au réfrigérateur", "Le mélange de gaz ne fonctionne qu’avec le froid. Une fois le sachet ouvert, le gaz s’échappe et les feuilles s’abîment au rythme normal."],
            ["À consommer jusqu’au", "Une date de sécurité : ne mangez pas la salade après cette date, même si elle a l’air et l’odeur normales."],
        ],
    ),
    "canned-chickpeas": dict(
        product="Pois chiches en conserve",
        summary="Des pois chiches qui se gardent des années dans une boîte fermée. Le secret : les chauffer après avoir fermé la boîte.",
        decode=[
            ["Conserve", "Les pois chiches ont d’abord été enfermés dans la boîte, puis chauffés sous pression dans un autoclave ; la boîte fermée se garde donc des années."],
            ["Commercialement stérile", "Tous les germes n’ont pas disparu, mais aucun de ceux qui restent ne peut se développer dans la boîte fermée à température ambiante."],
            ["Après ouverture, à conserver au réfrigérateur", "C’est la fermeture qui empêche les germes d’entrer. Une fois la boîte ouverte, l’aliment doit aller au réfrigérateur comme tout aliment cuit."],
        ],
    ),
    "sliced-ham": dict(
        product="Jambon cuit en tranches",
        summary="Pourquoi le jambon est rose, pourquoi la barquette est gonflée, et quelle date compte le plus.",
        decode=[
            ["Conservateur : E250", "Nitrite de sodium. Il protège les charcuteries contre la bactérie responsable du botulisme, et c’est grâce à lui que le jambon est rose et non gris."],
            ["Conditionné sous atmosphère protectrice", "L’air de la barquette a été remplacé par un mélange de gaz qui ralentit l’altération ; la barquette doit quand même aller au réfrigérateur."],
            ["À consommer jusqu’au", "Une date de sécurité : ne mangez pas le jambon après cette date, même s’il a l’air et l’odeur normaux."],
        ],
    ),
    "chocolate-milk": dict(
        product="Boisson lactée au chocolat",
        summary="Une boisson chocolatée longue conservation où le cacao ne tombe pas au fond. Trois mots l’expliquent.",
        decode=[
            ["Épaississant : E407", "Carraghénane, tiré d’algues rouges. Il se lie aux protéines du lait, donc une petite quantité empêche le cacao de tomber au fond."],
            ["UHT", "La boisson a été chauffée bien au-delà de l’ébullition pendant un temps très court ; la brique fermée se garde donc hors du réfrigérateur."],
            ["Homogénéisé", "La matière grasse a été cassée en minuscules gouttelettes, si bien qu’aucune couche de crème ne se forme à la surface."],
        ],
    ),
    "diet-cola": dict(
        product="Cola light",
        summary="Sucré sans sucre, brun sans cacao. Les codes d’additifs que vous pouvez voir sur l’étiquette d’un cola light.",
        decode=[
            ["Édulcorant : E951", "Aspartame. Il est si sucrant qu’une toute petite quantité remplace beaucoup de sucre, presque sans calories."],
            ["Colorant : E150d", "Caramel. Il donne la même couleur brune à chaque bouteille et n’ajoute presque pas de goût."],
            ["Contient une source de phénylalanine", "L’aspartame contient de la phénylalanine, que les personnes atteintes de la maladie génétique PCU ne peuvent pas éliminer. Cet avertissement leur est destiné."],
        ],
    ),
}
