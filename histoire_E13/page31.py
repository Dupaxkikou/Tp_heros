from OUTILS.labyrinthe import jouer_labyrinthe


def page31(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    # S = départ, E = sortie, # = mur
    plan: list = [
        "#################################",
        "#S    #       #       #         #",
        "##### # ##### # ##### # ####### #",
        "#     # #   # #     # #       # #",
        "# ##### # # # ##### # ####### # #",
        "#       # #       # #       #   #",
        "####### # ####### # ##### #######",
        "#       #       # #     #       #",
        "# ########### # # ##### ####### #",
        "#           # # #     #       # #",
        "########### # # ##### ####### # #",
        "#         # #       #       # # #",
        "# ####### # ####### ####### # # #",
        "#       # #     #         #   # E#",
        "#################################",
    ]

    print("                  ")
    print(f"T'as maintenant {gameState['argent']} euros sur toi.")
    print("Tu arrives devant la porte arrière du casino, mais il est fermé !")
    print("Tu dois passer par les couloirs de l'hotel derrière pour entrer par la porte principaple.")
    print()
    print("Déplacez-vous avec  z = haut   s = bas   q = gauche   d = droite")
    print("Vous pouvez en taper plusieurs d'un coup, par exemple : zzdd")
    input("Appuyez sur Entrée pour commencer... ")
    coups: int = jouer_labyrinthe(plan, "Vous avez trouvé l'entrée !")
    print()
    print("Vous avez mis " + str(coups) + " coups pour trouver l'entrée du casino.")
    print("Vous entrez dans le casino et vous vous dirigez vers la salle de jeux.")
    res = 14
    return res
