"""
ascii_feu : animation du feu en pixel art, dans le même style que le GAME OVER.

Chaque caractère "▀" dessine 2 pixels l'un au-dessus de l'autre.
Nécessite un terminal qui gère les couleurs ANSI, sinon une version texte est affichée.
"""

import random
import time

from ASCII.ascii_gameover import POLICE, RESET, bg, couleurs_disponibles, fg

LARGEUR = 60          # largeur de l'image en pixels
HAUTEUR = 36          # hauteur de l'image en pixels (2 pixels par ligne du terminal)
NB_IMAGES = 70        # durée de l'animation

# Couleurs du feu, de la plus froide (fond) à la plus chaude (cœur de la flamme)
PALETTE_FEU = [(13, 2, 34), (50, 5, 40), (90, 8, 45), (140, 12, 40),
               (190, 25, 35), (225, 50, 25), (240, 90, 15), (250, 130, 10),
               (255, 170, 20), (255, 205, 50), (255, 230, 110), (255, 248, 190)]
COULEUR_TEXTE = (209, 248, 255)                  # blanc bleuté, comme le GAME OVER

# Les deux lettres qui manquent dans la police du GAME OVER (le E y est déjà)
POLICE_FEU = {
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "E": POLICE["E"],
}

MESSAGES = [
    "Une petite flamme apparaît sur la gazinière...",
    "L'huile prend feu, les flammes montent !",
    "Le torchon et les rideaux s'enflamment !!",
    "LA CUISINE EST EN FEU !!!",
]


def grille_texte() -> list:
    """Retourne la grille des pixels pleins (True) du mot FEU, centré dans l'image."""
    res = []
    for y in range(HAUTEUR):
        ligne = []
        for x in range(LARGEUR):
            ligne.append(False)
        res.append(ligne)

    for rang in range(7):
        # on colle les lettres de FEU, séparées par une colonne vide
        motif = ""
        for lettre in "FEU":
            if lettre != "F":
                motif += "."
            motif += POLICE_FEU[lettre][rang]
        # chaque pixel de la police fait 2 pixels de large et 2 de haut
        for x in range(len(motif)):
            if motif[x] == "#":
                for dy in range(2):
                    for dx in range(2):
                        res[10 + rang * 2 + dy][(LARGEUR - len(motif) * 2) // 2 + x * 2 + dx] = True
    return res


def mettre_a_jour_feu(chaleur: list, croissance: float) -> None:
    """Fait monter la chaleur d'un cran : la flamme se refroidit en montant."""
    derniere = len(chaleur) - 1
    # tout en bas, le gaz chauffe de plus en plus fort
    for x in range(LARGEUR):
        chaleur[derniere][x] = int((len(PALETTE_FEU) - 1) * croissance)

    for y in range(derniere):
        for x in range(LARGEUR):
            # la chaleur vient d'en dessous, légèrement décalée sur le côté
            source = min(max(x + random.randint(-1, 1), 0), LARGEUR - 1)
            valeur = chaleur[y + 1][source]
            if random.randint(0, 9) < 4:
                valeur -= 1
            chaleur[y][x] = max(valeur, 0)


def couleur_pixel(chaleur: list, grille: list, seuils: list, progression: float,
                  x: int, y: int) -> tuple:
    """Retourne la couleur du pixel (x, y) : lettre du texte ou flamme."""
    if grille[y][x] and seuils[y][x] <= progression:
        res = COULEUR_TEXTE
    else:
        res = PALETTE_FEU[chaleur[y][x]]
    return res


def afficher_image(chaleur: list, grille: list, seuils: list, progression: float) -> None:
    """Dessine l'image : chaque "▀" donne la couleur de 2 pixels superposés."""
    print("\033[H", end="")
    for y in range(0, HAUTEUR, 2):
        ligne = ""
        for x in range(LARGEUR):
            haut = couleur_pixel(chaleur, grille, seuils, progression, x, y)
            bas = couleur_pixel(chaleur, grille, seuils, progression, x, y + 1)
            ligne += fg(haut) + bg(bas) + "▀"
        print(ligne + RESET)


def ascii_feu() -> None:
    """Affiche l'animation du feu (ou la version texte simple sans couleurs)."""
    if not couleurs_disponibles():
        for message in MESSAGES:
            print(message)
            time.sleep(1)
    else:
        chaleur = []
        seuils = []
        for y in range(HAUTEUR):
            chaleur.append([0] * LARGEUR)
            seuils.append([])
            for x in range(LARGEUR):
                seuils[y].append(random.random())
        grille = grille_texte()

        print("\033[2J", end="")
        for image in range(NB_IMAGES):
            croissance = min(image / 35, 1)                  # le feu grandit peu à peu
            progression = max((image - 40) / 25, 0)          # puis le mot FEU apparaît
            mettre_a_jour_feu(chaleur, croissance)
            afficher_image(chaleur, grille, seuils, progression)
            time.sleep(0.06)
        time.sleep(1.5)
    print("\033[2J\033[H", end="")


if __name__ == "__main__":
    ascii_feu()   # pour tester l'animation seule : python ASCII/ascii_feu.py
