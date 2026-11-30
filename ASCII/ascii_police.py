"""
ascii_police : image fixe en pixel art d'une voiture de police, dans le même style que le GAME OVER.

Chaque caractère "▀" dessine 2 pixels l'un au-dessus de l'autre.
Nécessite un terminal qui gère les couleurs ANSI, sinon une phrase simple est affichée.
"""

from ASCII.ascii_gameover import RESET, bg, couleurs_disponibles, fg

LARGEUR = 64          # largeur de l'image en pixels
HAUTEUR = 36          # hauteur de l'image en pixels (2 pixels par ligne du terminal)
VOITURE_X = 3         # position de la voiture (reculée, à gauche)
VOITURE_Y = 20        # ligne de pixels du haut de sa carrosserie
HOMME_X = 49          # colonne du joueur, devant les phares

BLANC = (235, 235, 245)
NOIR = (30, 32, 45)
BLEU_POLICE = (30, 60, 160)
ROUGE = (255, 40, 60)
BLEU_LUMIERE = (60, 110, 255)
JAUNE = (255, 220, 110)
FENETRE = (70, 100, 150)
GRIS = (110, 115, 130)

# Les lettres du mot POLICE, dessinées sur la voiture (3 pixels de large, 5 de haut)
LETTRES = {
    "P": ["###", "#.#", "###", "#..", "#.."],
    "O": ["###", "#.#", "#.#", "#.#", "###"],
    "L": ["#..", "#..", "#..", "#..", "###"],
    "I": ["###", ".#.", ".#.", ".#.", "###"],
    "C": ["###", "#..", "#..", "#..", "###"],
    "E": ["###", "#..", "###", "#..", "###"],
}


def rectangle(image: list, x1: int, y1: int, x2: int, y2: int, couleur: tuple) -> None:
    """Colorie tous les pixels du rectangle (x1, y1) - (x2, y2), bords compris."""
    for y in range(y1, y2 + 1):
        for x in range(x1, x2 + 1):
            if 0 <= x < LARGEUR and 0 <= y < HAUTEUR:
                image[y][x] = couleur


def disque(image: list, cx: int, cy: int, rayon: int, couleur: tuple) -> None:
    """Colorie tous les pixels à moins de 'rayon' du centre (cx, cy)."""
    for y in range(cy - rayon, cy + rayon + 1):
        for x in range(cx - rayon, cx + rayon + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= rayon ** 2:
                if 0 <= x < LARGEUR and 0 <= y < HAUTEUR:
                    image[y][x] = couleur


def dessiner_decor(image: list) -> None:
    """Le ciel de nuit, la lune, les étoiles, les immeubles et la route."""
    # le ciel : de plus en plus clair vers le bas
    for y in range(HAUTEUR):
        rectangle(image, 0, y, LARGEUR - 1, y, (13 + y, 2 + y // 2, 34 + y))

    disque(image, 57, 4, 3, (240, 240, 210))
    for etoile in [(20, 2), (30, 5), (41, 1), (50, 6), (4, 3), (15, 9), (60, 9), (36, 3)]:
        rectangle(image, etoile[0], etoile[1], etoile[0], etoile[1], (200, 200, 255))

    # les immeubles : (début, fin, hauteur) et leurs fenêtres allumées
    for immeuble in [(0, 9, 14), (10, 17, 18), (18, 25, 12), (44, 51, 16), (52, 59, 21), (60, 63, 13)]:
        haut = 29 - immeuble[2]
        rectangle(image, immeuble[0], haut, immeuble[1], 28, (28, 14, 55))
        for y in range(haut + 2, 27, 3):
            for x in range(immeuble[0] + 1, immeuble[1], 3):
                if (x // 3 + y // 3) % 3 == 0:
                    rectangle(image, x, y, x, y, (255, 200, 80))

    # la route, avec ses traits blancs
    rectangle(image, 0, 29, LARGEUR - 1, HAUTEUR - 1, (30, 30, 45))
    rectangle(image, 0, 29, LARGEUR - 1, 29, (60, 60, 80))
    for x in range(0, LARGEUR, 10):
        rectangle(image, x, 34, x + 5, 34, (200, 200, 210))


def dessiner_lumieres(image: list) -> None:
    """Le halo rouge et bleu du gyrophare, son reflet sur la route et le faisceau des phares."""
    disque(image, VOITURE_X + 13, VOITURE_Y - 8, 10, (70, 12, 55))
    disque(image, VOITURE_X + 20, VOITURE_Y - 8, 10, (22, 32, 95))
    disque(image, VOITURE_X + 13, VOITURE_Y - 8, 7, (125, 18, 65))
    disque(image, VOITURE_X + 20, VOITURE_Y - 8, 7, (32, 55, 140))
    disque(image, VOITURE_X + 13, VOITURE_Y - 8, 4, (200, 30, 70))
    disque(image, VOITURE_X + 20, VOITURE_Y - 8, 4, (55, 95, 210))
    rectangle(image, VOITURE_X + 6, 30, VOITURE_X + 16, 35, (95, 18, 55))    # reflets sur la route
    rectangle(image, VOITURE_X + 17, 30, VOITURE_X + 27, 35, (30, 50, 125))

    # le faisceau des phares : il s'élargit en s'éloignant de la voiture
    for x in range(VOITURE_X + 34, LARGEUR):
        ecart = 1 + (x - VOITURE_X - 34) // 3
        rectangle(image, x, VOITURE_Y + 2 - ecart, x, VOITURE_Y + 2 + ecart, (88, 78, 72))


def dessiner_voiture(image: list) -> None:
    """La voiture de police, vue de côté, tournée vers la droite (un peu en retrait)."""
    ox = VOITURE_X
    oy = VOITURE_Y

    # le toit : il s'élargit de haut en bas
    for i in range(6):
        rectangle(image, ox + 9 - i, oy - 6 + i, ox + 24 + i, oy - 6 + i, BLANC)
    rectangle(image, ox + 9, oy - 5, ox + 15, oy - 2, FENETRE)       # les vitres
    rectangle(image, ox + 18, oy - 5, ox + 24, oy - 2, FENETRE)

    # le gyrophare sur le toit
    rectangle(image, ox + 11, oy - 9, ox + 15, oy - 7, ROUGE)
    rectangle(image, ox + 18, oy - 9, ox + 22, oy - 7, BLEU_LUMIERE)
    rectangle(image, ox + 10, oy - 7, ox + 23, oy - 7, GRIS)

    # la carrosserie : bande blanche en haut, noire en bas
    rectangle(image, ox, oy, ox + 33, oy + 4, BLANC)
    rectangle(image, ox, oy + 5, ox + 33, oy + 7, NOIR)
    rectangle(image, ox, oy + 8, ox + 33, oy + 8, (15, 15, 25))
    rectangle(image, ox, oy + 1, ox + 1, oy + 3, ROUGE)              # feu arrière
    rectangle(image, ox + 32, oy + 1, ox + 33, oy + 3, JAUNE)        # phare avant

    # le mot POLICE, en bleu sur la bande blanche
    x = ox + 5
    for lettre in "POLICE":
        for rang in range(5):
            for colonne in range(3):
                if LETTRES[lettre][rang][colonne] == "#":
                    rectangle(image, x + colonne, oy + rang, x + colonne, oy + rang, BLEU_POLICE)
        x = x + 4

    # les deux roues
    for centre in [ox + 7, ox + 27]:
        disque(image, centre, oy + 8, 3, (10, 10, 15))
        disque(image, centre, oy + 8, 1, GRIS)


def dessiner_homme(image: list) -> None:
    """Le joueur, debout devant les phares, les mains en l'air."""
    peau = (240, 190, 150)
    x = HOMME_X
    rectangle(image, x - 5, 16, x - 4, 21, peau)          # bras gauche levé
    rectangle(image, x + 4, 16, x + 5, 21, peau)          # bras droit levé
    rectangle(image, x - 2, 22, x + 2, 27, (225, 225, 235))   # chemise
    rectangle(image, x - 4, 22, x - 3, 24, (225, 225, 235))   # épaules
    rectangle(image, x + 3, 22, x + 4, 24, (225, 225, 235))
    rectangle(image, x - 2, 28, x - 1, 33, (40, 45, 90))      # jambes
    rectangle(image, x + 1, 28, x + 2, 33, (40, 45, 90))
    rectangle(image, x - 3, 34, x - 1, 34, (15, 15, 25))      # chaussures
    rectangle(image, x + 1, 34, x + 3, 34, (15, 15, 25))
    disque(image, x, 19, 2, peau)                         # la tête
    rectangle(image, x - 2, 17, x + 2, 17, (60, 40, 30))      # les cheveux


def ascii_police(nom: str) -> None:
    """Affiche l'image fixe de la voiture de police (ou une phrase sans couleurs)."""
    if not couleurs_disponibles():
        print("Une voiture de police vous arrête : " + nom + ", les mains en l'air !")
    else:
        nom = nom[:20]
        image = []
        for y in range(HAUTEUR):
            image.append([(0, 0, 0)] * LARGEUR)
        dessiner_decor(image)
        dessiner_lumieres(image)
        dessiner_voiture(image)
        dessiner_homme(image)

        print("\033[2J\033[H", end="")
        for y in range(0, HAUTEUR, 2):
            ligne = ""
            for x in range(LARGEUR):
                ligne += fg(image[y][x]) + bg(image[y + 1][x]) + "▀"
            print(ligne + RESET)

        # le prénom au-dessus de la tête : on remonte de 11 lignes dans l'image pour l'écrire
        colonne_nom = max(1, HOMME_X - len(nom) // 2 + 1)
        print("\033[11A\033[" + str(colonne_nom) + "G" + bg((28, 14, 55)) + fg(JAUNE) + nom + RESET, end="")
        print("\033[11B\r", end="")

        message = "POLICE ! Ne bougez plus, " + nom + " !"
        print(fg(JAUNE) + message.center(LARGEUR) + RESET)


if __name__ == "__main__":
    ascii_police("Léa")   # pour tester l'image seule : python ASCII/ascii_police.py
