from OUTILS.labyrinthe import jouer_labyrinthe
from OUTILS.ecrire import ecrire,effacer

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
    ecrire(f"T'as maintenant {gameState['argent']} euros sur toi.")
    ecrire("Tu arrives devant la porte arrière du casino, mais elle est fermée !")
    ecrire("Tu dois passer par les couloirs de l'hotel derrière pour entrer par la porte principale.")
    print()
    ecrire("Déplacez-vous avec  z = haut   s = bas   q = gauche   d = droite")
    ecrire("Vous pouvez en taper plusieurs d'un coup, par exemple : zzdd")
    input("Appuyez sur Entrée pour commencer... ")
    coups: int = jouer_labyrinthe(plan, "Vous avez trouvé l'entrée !")
    print()
    ecrire("Vous avez mis " + str(coups) + " coups pour trouver l'entrée du casino.")
    ecrire("Vous entrez dans le casino et vous vous dirigez vers la salle de jeux.")
    res = 14
    return res
