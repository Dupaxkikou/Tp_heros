from OUTILS.labyrinthe import jouer_labyrinthe
from OUTILS.ecrire import ecrire,effacer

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
    ecrire("Vous vous levez sans un bruit. Elle dort toujours à côté de vous.")
    ecrire("Mais il fait nuit noire et vous ne connaissez pas du tout cet endroit...")
    ecrire("Trouvez la sortie à tâtons : vous ne voyez que quelques cases autour de vous.")
    print()
    ecrire("Déplacez-vous avec  z = haut   s = bas   q = gauche   d = droite")
    ecrire("Vous pouvez en taper plusieurs d'un coup, par exemple : zzdd")
    input("Appuyez sur Entrée pour commencer... ")
    jouer_labyrinthe(plan, "La porte ! Vous êtes dehors !")
    print()
    ecrire("Vous atteignez la porte et la refermez sans un bruit.")
    ecrire("Direction l'entretien d'embauche !")
    res = 13
    return res
