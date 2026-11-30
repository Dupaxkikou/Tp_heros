"""
ascii_police : image fixe en pixel art d'une voiture de police, dans le même style que le GAME OVER.

Chaque caractère "▀" dessine 2 pixels l'un au-dessus de l'autre.
Nécessite un terminal qui gère les couleurs ANSI, sinon une phrase simple est affichée.
"""

from ASCII.ascii_gameover import RESET, bg, couleurs_disponibles, fg

LARGEUR = 64          # largeur de l'image en pixels
HAUTEUR = 36          # hauteur de l'image en pixels (2 pixels par ligne du terminal)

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

    disque(image, 8, 5, 3, (240, 240, 210))
    for etoile in [(20, 2), (30, 5), (41, 1), (50, 4), (58, 2), (15, 9), (60, 9), (36, 3)]:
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
    """Le halo rouge et bleu du gyrophare, et son reflet sur la route."""
    disque(image, 29, 10, 11, (70, 12, 55))
    disque(image, 34, 10, 11, (22, 32, 95))
    disque(image, 29, 10, 7, (125, 18, 65))
    disque(image, 34, 10, 7, (32, 55, 140))
    disque(image, 29, 10, 4, (200, 30, 70))
    disque(image, 34, 10, 4, (55, 95, 210))
    rectangle(image, 24, 30, 31, 35, (95, 18, 55))     # reflets sur la route
    rectangle(image, 32, 30, 39, 35, (30, 50, 125))
    rectangle(image, 54, 20, 63, 21, (110, 100, 60))   # faisceau des phares
    rectangle(image, 56, 19, 63, 22, (70, 65, 50))


def dessiner_voiture(image: list) -> None:
    """La voiture de police, vue de côté, tournée vers la droite."""
    # le toit : il s'élargit de haut en bas
    for y in range(12, 18):
        rectangle(image, 24 - (y - 12), y, 38 + (y - 12), y, BLANC)
    rectangle(image, 23, 14, 30, 17, FENETRE)            # les vitres
    rectangle(image, 33, 14, 40, 17, FENETRE)
    rectangle(image, 31, 14, 32, 17, BLANC)

    # le gyrophare sur le toit
    rectangle(image, 27, 9, 31, 11, ROUGE)
    rectangle(image, 32, 9, 36, 11, BLEU_LUMIERE)
    rectangle(image, 26, 11, 37, 11, GRIS)

    # la carrosserie : bande blanche en haut, noire en bas
    rectangle(image, 10, 18, 53, 22, BLANC)
    rectangle(image, 10, 23, 53, 27, NOIR)
    rectangle(image, 10, 28, 53, 28, (15, 15, 25))
    rectangle(image, 10, 19, 11, 21, ROUGE)              # feu arrière
    rectangle(image, 52, 19, 53, 21, JAUNE)              # phare avant

    # le mot POLICE, en bleu sur la bande blanche
    x = 20
    for lettre in "POLICE":
        for rang in range(5):
            for colonne in range(3):
                if LETTRES[lettre][rang][colonne] == "#":
                    rectangle(image, x + colonne, 18 + rang, x + colonne, 18 + rang, BLEU_POLICE)
        x = x + 4

    # les deux roues
    for centre in [18, 45]:
        disque(image, centre, 28, 4, (10, 10, 15))
        disque(image, centre, 28, 2, GRIS)


def ascii_police(nom: str) -> None:
    """Affiche l'image fixe de la voiture de police (ou une phrase sans couleurs)."""
    if not couleurs_disponibles():
        print("Une voiture de police vous arrête : " + nom + ", les mains en l'air !")
    else:
        image = []
        for y in range(HAUTEUR):
            image.append([(0, 0, 0)] * LARGEUR)
        dessiner_decor(image)
        dessiner_lumieres(image)
        dessiner_voiture(image)

        print("\033[2J\033[H", end="")
        for y in range(0, HAUTEUR, 2):
            ligne = ""
            for x in range(LARGEUR):
                ligne += fg(image[y][x]) + bg(image[y + 1][x]) + "▀"
            print(ligne + RESET)

        message = "POLICE ! Ne bougez plus, " + nom + " !"
        print(fg(JAUNE) + message.center(LARGEUR) + RESET)


if __name__ == "__main__":
    ascii_police("Léa")   # pour tester l'image seule : python ASCII/ascii_police.py
