"""Labyrinthe dans le noir : le plan voulu est donné en entrée."""

import random

from ASCII.ascii_discretion import afficher_labyrinthe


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


def _voir(labyrinthe: list, vus: list, x: int, y: int, rayon: int) -> None:
    """Marque comme vues les cases éclairées autour du joueur."""
    for ligne in range(len(labyrinthe)):
        for colonne in range(len(labyrinthe[ligne])):
            if (colonne - x) ** 2 + (ligne - y) ** 2 <= rayon ** 2:
                vus[ligne][colonne] = True


def jouer_labyrinthe(plan: list, message_sortie: str) -> int:
    """Fait jouer le labyrinthe décrit par 'plan' et retourne le nombre de coups.
    Dans le plan : S = départ, E = sortie, # = mur (le bord doit être un mur)."""
    rayon: int = 2      # distance à laquelle on voit autour de soi
    labyrinthe: list = _varier(plan)
    print("\033[2J", end="")

    # le joueur commence sur la case S
    x: int = 0
    y: int = 0
    for ligne in range(len(labyrinthe)):
        for colonne in range(len(labyrinthe[ligne])):
            if labyrinthe[ligne][colonne] == "S":
                x = colonne
                y = ligne

    coups: int = 0
    message: str = "Où aller ? (z, q, s, d)"

    # aucune case n'est vue au début
    vus: list = []
    for ligne in range(len(labyrinthe)):
        vus.append([False] * len(labyrinthe[ligne]))
    _voir(labyrinthe, vus, x, y, rayon)

    while labyrinthe[y][x] != "E":
        afficher_labyrinthe(labyrinthe, vus, x, y, rayon, coups, message)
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
                _voir(labyrinthe, vus, x, y, rayon)

    afficher_labyrinthe(labyrinthe, vus, x, y, rayon, coups, message_sortie)
    return coups
