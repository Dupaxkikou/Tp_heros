from OUTILS.labyrinthe import jouer_labyrinthe


def page11(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    # S = départ, E = sortie, # = mur
    plan: list = [
        "#############################",
        "#S      #   #         # #   #",
        "####### # # # ####### # # # #",
        "#       # # #     #   #   # #",
        "# ####### # ##### # ####### #",
        "# #     # #   #   #   #     #",
        "# ### # # ### # ##### # ### #",
        "#     #   # #   #   #   # # #",
        "########### ##### # ##### # #",
        "#           #     #       # #",
        "# ### ####### ##### ####### #",
        "#   #             #        E#",
        "#############################",
    ]

    print("                  ")
    print("Vous vous levez sans un bruit. Elle dort toujours à côté de vous.")
    print("Mais il fait nuit noire et vous ne connaissez pas du tout cet endroit...")
    print("Trouvez la sortie à tâtons : vous ne voyez que quelques cases autour de vous.")
    print()
    print("Déplacez-vous avec  z = haut   s = bas   q = gauche   d = droite")
    print("Vous pouvez en taper plusieurs d'un coup, par exemple : zzdd")
    input("Appuyez sur Entrée pour commencer... ")
    jouer_labyrinthe(plan, "La porte ! Vous êtes dehors !")
    print()
    print("Vous atteignez la porte et la refermez sans un bruit.")
    print("Direction l'entretien d'embauche !")
    res = 13
    return res
