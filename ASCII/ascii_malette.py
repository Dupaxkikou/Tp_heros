"""
ascii_malette : image fixe en pixel art d'une malette ouverte pleine de billets (400 dollars).

Même style que le GAME OVER : chaque caractère "▀" dessine 2 pixels superposés.
"""

from ASCII.ascii_chambre import afficher_image, nouvelle_image
from ASCII.ascii_gameover import RESET, couleurs_disponibles, fg
from ASCII.ascii_police import HAUTEUR, LARGEUR, rectangle

CUIR = (110, 62, 40)
CUIR_CLAIR = (150, 90, 55)
DOUBLURE = (110, 25, 45)
OR = (235, 195, 70)
VERT = (60, 150, 85)
VERT_CLAIR = (110, 200, 120)
VERT_FONCE = (30, 100, 60)
PAPIER = (235, 220, 150)

# Le signe $ (3 pixels de large, 5 de haut) écrit sur chaque liasse
DOLLAR = [".##", "##.", ".#.", ".##", "##."]


def dessiner_malette(image: list) -> None:
    """Le fond, puis la malette ouverte : couvercle derrière, coque devant."""
    for y in range(HAUTEUR):
        rectangle(image, 0, y, LARGEUR - 1, y, (13 + y, 2 + y // 2, 34 + y))

    # le couvercle ouvert, avec sa poignée
    rectangle(image, 10, 3, 53, 13, CUIR)
    rectangle(image, 12, 5, 51, 12, DOUBLURE)
    rectangle(image, 27, 0, 36, 1, (40, 25, 20))
    rectangle(image, 27, 0, 28, 3, (40, 25, 20))
    rectangle(image, 35, 0, 36, 3, (40, 25, 20))

    # la coque du bas
    rectangle(image, 8, 14, 55, 31, CUIR)
    rectangle(image, 10, 16, 53, 28, DOUBLURE)
    rectangle(image, 8, 29, 55, 31, CUIR_CLAIR)
    rectangle(image, 14, 13, 17, 16, OR)                # les fermoirs dorés
    rectangle(image, 46, 13, 49, 16, OR)

    # le sol
    rectangle(image, 0, 32, LARGEUR - 1, HAUTEUR - 1, (30, 30, 45))


def dessiner_billets(image: list) -> None:
    """Quatre liasses de 100 dollars, avec une bande de papier et un signe $."""
    for debut in [11, 22, 33, 44]:
        rectangle(image, debut, 17, debut + 8, 27, VERT)
        rectangle(image, debut, 17, debut + 8, 18, VERT_CLAIR)         # le billet du dessus
        rectangle(image, debut + 3, 17, debut + 5, 27, PAPIER)         # la bande de papier
        for rang in range(5):
            for colonne in range(3):
                if DOLLAR[rang][colonne] == "#":
                    rectangle(image, debut + 3 + colonne, 20 + rang, debut + 3 + colonne, 20 + rang, VERT_FONCE)

    # quelques étincelles dans le couvercle
    for etincelle in [(20, 8), (32, 6), (44, 9)]:
        rectangle(image, etincelle[0] - 1, etincelle[1], etincelle[0] + 1, etincelle[1], (255, 240, 160))
        rectangle(image, etincelle[0], etincelle[1] - 1, etincelle[0], etincelle[1] + 1, (255, 240, 160))


def ascii_malette() -> None:
    """Affiche l'image fixe de la malette (ou une phrase sans couleurs)."""
    if not couleurs_disponibles():
        print("Une malette ouverte, remplie de liasses de billets : 400 dollars !")
    else:
        image = nouvelle_image()
        dessiner_malette(image)
        dessiner_billets(image)
        afficher_image(image)
        print(fg(OR) + "Une malette contenant 400 dollars !".center(LARGEUR) + RESET)


if __name__ == "__main__":
    ascii_malette()   # pour tester l'image seule : python ASCII/ascii_malette.py
