import time

from ASCII.ascii_gameover import RESET, bg, couleurs_disponibles, fg
from ASCII.ascii_police import HAUTEUR, LARGEUR, disque, rectangle

BOIS = (110, 62, 40)
BOIS_CLAIR = (150, 90, 55)
DRAP = (235, 225, 235)
COUVERTURE = (150, 28, 62)
COUVERTURE_CLAIRE = (185, 50, 85)
PEAU = (240, 190, 150)
ROUGE = (255, 60, 90)
JAUNE = (255, 220, 110)

COEUR = [
    ".##.##.",
    "#######",
    "#######",
    ".#####.",
    "..###..",
    "...#...",
]


def dessiner_chambre(image: list) -> None:
    for y in range(HAUTEUR):
        rectangle(image, 0, y, LARGEUR - 1, y, (40 + y, 18 + y // 2, 58 + y))

    rectangle(image, 3, 4, 14, 16, BOIS)
    rectangle(image, 4, 5, 13, 15, (14, 8, 40))
    rectangle(image, 8, 5, 9, 15, BOIS)
    rectangle(image, 4, 10, 13, 10, BOIS)
    disque(image, 11, 7, 2, (240, 240, 210))
    rectangle(image, 5, 12, 5, 12, (200, 200, 255))

    rectangle(image, 0, 31, LARGEUR - 1, HAUTEUR - 1, (55, 32, 30))
    rectangle(image, 0, 31, LARGEUR - 1, 31, (80, 48, 40))

    disque(image, 59, 18, 9, (70, 40, 60))
    disque(image, 59, 18, 6, (110, 65, 70))
    rectangle(image, 56, 17, 62, 20, JAUNE)
    rectangle(image, 58, 21, 60, 25, BOIS_CLAIR)
    rectangle(image, 54, 26, 63, 31, BOIS)

    rectangle(image, 8, 10, 52, 30, BOIS)
    rectangle(image, 8, 10, 52, 11, BOIS_CLAIR)
    rectangle(image, 10, 16, 50, 30, DRAP)
    rectangle(image, 12, 17, 27, 21, (250, 245, 250))
    rectangle(image, 33, 17, 48, 21, (250, 245, 250))
    rectangle(image, 10, 24, 50, 31, COUVERTURE)
    for x in range(12, 50, 6):
        rectangle(image, x, 25, x + 2, 30, COUVERTURE_CLAIRE)
    rectangle(image, 10, 24, 50, 24, (205, 80, 110))


def dessiner_couple(image: list) -> None:
    disque(image, 25, 20, 3, PEAU)
    disque(image, 35, 20, 3, PEAU)
    rectangle(image, 22, 16, 28, 18, (85, 50, 30))
    rectangle(image, 32, 16, 38, 18, (235, 195, 95))
    rectangle(image, 21, 18, 22, 22, (85, 50, 30))
    rectangle(image, 38, 18, 39, 23, (235, 195, 95))
    rectangle(image, 21, 23, 29, 24, PEAU)
    rectangle(image, 31, 23, 39, 24, PEAU)
    rectangle(image, 14, 26, 46, 30, COUVERTURE)
    for x in range(14, 46, 6):
        rectangle(image, x, 26, x + 2, 30, COUVERTURE_CLAIRE)


def dessiner_coeur(image: list, x: int, y: int) -> None:
    for rang in range(len(COEUR)):
        for colonne in range(len(COEUR[rang])):
            if COEUR[rang][colonne] == "#":
                rectangle(image, x + colonne, y + rang, x + colonne, y + rang, ROUGE)


def dessiner_couple_surpris(image: list) -> None:
    dessiner_couple(image)
    rectangle(image, 14, 23, 46, 30, COUVERTURE)
    for x in range(14, 46, 6):
        rectangle(image, x, 24, x + 2, 30, COUVERTURE_CLAIRE)
    for centre in [25, 35]:
        rectangle(image, centre - 2, 19, centre - 1, 20, (255, 255, 255))
        rectangle(image, centre + 1, 19, centre + 2, 20, (255, 255, 255))
        rectangle(image, centre - 1, 20, centre - 1, 20, (20, 10, 10))
        rectangle(image, centre + 1, 20, centre + 1, 20, (20, 10, 10))
        rectangle(image, centre, 22, centre, 22, (120, 30, 40))
    for x in [24, 36]:
        rectangle(image, x, 3, x + 1, 9, ROUGE)
        rectangle(image, x, 11, x + 1, 12, ROUGE)


def dessiner_porte_et_patron(image: list) -> None:
    rectangle(image, 53, 2, 63, 31, BOIS)
    rectangle(image, 54, 3, 63, 31, (255, 235, 170))
    for y in range(32, HAUTEUR):
        rectangle(image, 54 - (y - 31) * 3, y, 63, y, (170, 130, 90))

    disque(image, 58, 9, 3, (120, 75, 60))
    rectangle(image, 55, 5, 61, 6, (30, 25, 25))
    rectangle(image, 55, 13, 61, 14, (25, 30, 60))
    rectangle(image, 54, 13, 54, 22, (25, 30, 60))
    rectangle(image, 62, 13, 62, 22, (25, 30, 60))
    rectangle(image, 55, 15, 61, 27, (25, 30, 60))
    rectangle(image, 57, 13, 59, 17, (235, 235, 245))
    rectangle(image, 58, 14, 58, 20, ROUGE)
    rectangle(image, 56, 28, 57, 31, (15, 15, 35))
    rectangle(image, 59, 28, 60, 31, (15, 15, 35))
    rectangle(image, 56, 8, 57, 8, (255, 255, 255))
    rectangle(image, 59, 8, 60, 8, (255, 255, 255))
    rectangle(image, 56, 7, 57, 7, (30, 25, 25))
    rectangle(image, 59, 7, 60, 7, (30, 25, 25))
    rectangle(image, 57, 11, 59, 11, (90, 20, 30))


def nouvelle_image() -> list:
    res = []
    for y in range(HAUTEUR):
        res.append([(0, 0, 0)] * LARGEUR)
    return res


def afficher_image(image: list) -> None:
    print("\033[2J\033[H", end="")
    for y in range(0, HAUTEUR, 2):
        ligne = ""
        for x in range(LARGEUR):
            ligne += fg(image[y][x]) + bg(image[y + 1][x]) + "▀"
        print(ligne + RESET)


def ascii_lit() -> None:
    if not couleurs_disponibles():
        print("La nuit tombe sur la chambre... Vous passez un moment très tendre.")
    else:
        image = nouvelle_image()
        dessiner_chambre(image)
        dessiner_couple(image)
        dessiner_coeur(image, 27, 3)
        afficher_image(image)


def ascii_patron() -> None:
    if not couleurs_disponibles():
        print("La porte s'ouvre d'un coup : le patron est là, furieux !")
    else:
        image = nouvelle_image()
        dessiner_chambre(image)
        dessiner_couple_surpris(image)
        dessiner_porte_et_patron(image)
        afficher_image(image)


def ascii_chambre() -> None:
    ascii_lit()
    time.sleep(2)
    ascii_patron()


if __name__ == "__main__":
    ascii_chambre()
