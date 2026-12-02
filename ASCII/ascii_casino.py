"""
ascii_casino : image fixe en pixel art de l'entrée du casino : deux portes, la roulette et les dés.

Même style que le GAME OVER : chaque caractère "▀" dessine 2 pixels superposés.
"""

from ASCII.ascii_chambre import afficher_image, nouvelle_image
from ASCII.ascii_gameover import couleurs_disponibles
from ASCII.ascii_police import HAUTEUR, LARGEUR, disque, rectangle

OR = (235, 195, 70)
BOIS = (95, 42, 38)
BOIS_CLAIR = (125, 58, 48)
FOND_PANNEAU = (28, 10, 32)
ROUGE = (200, 30, 50)
NOIR = (20, 20, 25)
NEON = (255, 90, 170)
LUMIERE = (255, 225, 140)

# Les lettres du mot CASINO (3 pixels de large, 5 de haut)
LETTRES = {
    "C": ["###", "#..", "#..", "#..", "###"],
    "A": ["###", "#.#", "###", "#.#", "#.#"],
    "S": ["###", "#..", "###", "..#", "###"],
    "I": ["###", ".#.", ".#.", ".#.", "###"],
    "N": ["#.#", "###", "###", "#.#", "#.#"],
    "O": ["###", "#.#", "#.#", "#.#", "###"],
}


def dessiner_facade(image: list) -> None:
    """Le ciel étoilé, la façade du casino, l'enseigne en néon et le trottoir."""
    for y in range(HAUTEUR):
        rectangle(image, 0, y, LARGEUR - 1, y, (13 + y, 2 + y // 2, 34 + y))
    for etoile in [(3, 2), (60, 3), (2, 9), (61, 10), (10, 5), (54, 6)]:
        rectangle(image, etoile[0], etoile[1], etoile[0], etoile[1], (200, 200, 255))

    # la façade : un mur de briques avec un liseré doré en haut
    rectangle(image, 0, 14, LARGEUR - 1, HAUTEUR - 1, (62, 22, 52))
    for y in range(17, HAUTEUR, 3):
        rectangle(image, 0, y, LARGEUR - 1, y, (48, 14, 42))
    rectangle(image, 0, 14, LARGEUR - 1, 14, OR)

    # l'enseigne : chaque pixel des lettres fait 2 x 2 pixels
    rectangle(image, 6, 1, 57, 13, OR)
    rectangle(image, 7, 2, 56, 12, (45, 8, 30))
    x = 9
    for lettre in "CASINO":
        for rang in range(5):
            for colonne in range(3):
                if LETTRES[lettre][rang][colonne] == "#":
                    rectangle(image, x + colonne * 2, 3 + rang * 2, x + colonne * 2 + 1, 4 + rang * 2, NEON)
        x = x + 8

    # le trottoir
    rectangle(image, 0, 34, LARGEUR - 1, HAUTEUR - 1, (40, 40, 55))


def dessiner_lampes(image: list) -> None:
    """Trois lampes accrochées au mur, avec leur halo de lumière."""
    for x in [4, 31, 59]:
        disque(image, x, 22, 5, (95, 50, 60))
        disque(image, x, 22, 3, (160, 100, 80))
        rectangle(image, x - 1, 21, x + 1, 23, LUMIERE)


def dessiner_porte(image: list, x: int) -> None:
    """Une porte double de 20 x 19 pixels, dont le coin en haut à gauche est en (x, 15)."""
    rectangle(image, x - 1, 14, x + 20, 34, OR)                    # l'encadrement doré
    rectangle(image, x, 15, x + 19, 33, BOIS)
    rectangle(image, x + 2, 17, x + 17, 26, FOND_PANNEAU)         # le panneau du haut : l'emblème
    rectangle(image, x + 2, 28, x + 8, 32, BOIS_CLAIR)            # les panneaux du bas
    rectangle(image, x + 11, 28, x + 17, 32, BOIS_CLAIR)
    rectangle(image, x + 9, 15, x + 10, 33, (60, 25, 25))         # la jonction des deux battants
    rectangle(image, x + 7, 29, x + 8, 31, OR)                    # les poignées
    rectangle(image, x + 11, 29, x + 12, 31, OR)


def dessiner_roulette(image: list, cx: int, cy: int) -> None:
    """Une petite roue de roulette (9 pixels de large) centrée en (cx, cy)."""
    disque(image, cx, cy, 4, OR)
    for y in range(cy - 3, cy + 4):
        for x in range(cx - 3, cx + 4):
            dx = x - cx
            dy = y - cy
            if dx * dx + dy * dy <= 9:
                frontieres = 0
                if dx > 0:
                    frontieres = frontieres + 1
                if dy > 0:
                    frontieres = frontieres + 1
                if abs(dx) > abs(dy):
                    frontieres = frontieres + 1
                if frontieres % 2 == 0:
                    rectangle(image, x, y, x, y, ROUGE)
                else:
                    rectangle(image, x, y, x, y, NOIR)
    disque(image, cx, cy, 1, OR)


def dessiner_de(image: list, x: int, y: int) -> None:
    """Un dé (face 5) de 9 x 9 pixels dont le coin en haut à gauche est en (x, y)."""
    rectangle(image, x, y, x + 8, y + 8, (242, 242, 242))
    for pastille in [(2, 2), (6, 2), (4, 4), (2, 6), (6, 6)]:
        rectangle(image, x + pastille[0], y + pastille[1], x + pastille[0], y + pastille[1], NOIR)


def ascii_casino() -> None:
    """Affiche l'image fixe de l'entrée du casino (ou une phrase sans couleurs)."""
    if not couleurs_disponibles():
        print("Devant vous, deux portes : la roulette à gauche, les dés à droite.")
    else:
        image = nouvelle_image()
        dessiner_facade(image)
        dessiner_lampes(image)
        dessiner_porte(image, 7)
        dessiner_porte(image, 37)
        dessiner_roulette(image, 17, 21)
        dessiner_de(image, 42, 17)
        afficher_image(image)


if __name__ == "__main__":
    ascii_casino()   # pour tester l'image seule : python ASCII/ascii_casino.py
