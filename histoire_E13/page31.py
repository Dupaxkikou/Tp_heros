import random
from OUTILS.ecrire import ecrire, effacer
from ASCII.ascii_discretion import afficher_labyrinthe

# S = départ, E = sortie, # = mur
LABYRINTHE: list = [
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

RAYON: int = 2      # distance à laquelle on voit autour de soi


def _varier(labyrinthe: list) -> list:
    """Une fois sur trois, ouvre 3 murs intérieurs au hasard (des raccourcis).
    On n'ajoute jamais de mur : la sortie reste toujours atteignable."""
    nouveau: list = []
    for ligne in labyrinthe:
        nouveau.append(ligne)

    if random.randint(1, 3) == 1:
        ouverts: int = 0
        while ouverts < 3:
            y: int = random.randint(1, len(nouveau) - 2)
            x: int = random.randint(1, len(nouveau[y]) - 2)
            if nouveau[y][x] == "#":
                nouveau[y] = nouveau[y][:x] + " " + nouveau[y][x + 1:]
                ouverts = ouverts + 1
    return nouveau


def _voir(labyrinthe: list, vus: list, x: int, y: int) -> None:
    """Marque comme vues les cases éclairées autour du joueur."""
    for ligne in range(len(labyrinthe)):
        for colonne in range(len(labyrinthe[ligne])):
            if (colonne - x) ** 2 + (ligne - y) ** 2 <= RAYON ** 2:
                vus[ligne][colonne] = True


def page13(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    labyrinthe: list = _varier(LABYRINTHE)

    print("                  ")
    print("Vous vous levez sans un bruit. Elle dort toujours à côté de vous.")
    print("Mais il fait nuit noire et vous ne connaissez pas du tout cet endroit...")
    print("Trouvez la sortie à tâtons : vous ne voyez que quelques cases autour de vous.")
    print()
    print("Déplacez-vous avec  z = haut   s = bas   q = gauche   d = droite")
    print("Vous pouvez en taper plusieurs d'un coup, par exemple : zzdd")
    input("Appuyez sur Entrée pour commencer... ")
    print("\033[2J", end="")

    # le joueur commence sur la case S
    x: int = 1
    y: int = 1
    coups: int = 0
    message: str = "Où aller ? (z, q, s, d)"

    # aucune case n'est vue au début
    vus: list = []
    for ligne in range(len(labyrinthe)):
        vus.append([False] * len(labyrinthe[ligne]))
    _voir(labyrinthe, vus, x, y)

    while labyrinthe[y][x] != "E":
        afficher_labyrinthe(labyrinthe, vus, x, y, RAYON, coups, message)
        deplacements: str = input("> ")
        message = "Où aller ? (z, q, s, d)"

        for lettre in deplacements:
            nouveau_x: int = x
            nouveau_y: int = y
            if lettre == "z":
                nouveau_y = y - 1
            elif lettre == "s":
                nouveau_y = y + 1
            elif lettre == "q":
                nouveau_x = x - 1
            elif lettre == "d":
                nouveau_x = x + 1

            if labyrinthe[nouveau_y][nouveau_x] == "#":
                message = "Aïe ! Vous heurtez un mur dans le noir..."
            elif labyrinthe[y][x] != "E":
                x = nouveau_x
                y = nouveau_y
                coups = coups + 1
                _voir(labyrinthe, vus, x, y)

    afficher_labyrinthe(labyrinthe, vus, x, y, RAYON, coups, "La porte ! Vous êtes dehors !")
    print()
    print("Vous atteignez la porte et la refermez sans un bruit.")
    print("Direction l'entretien d'embauche !")
    res = 14
    return res
