from OUTILS.ecrire import ecrire, effacer
from ASCII.ascii_portrait import ascii_portrait
from ASCII.ascii_portrait2 import ascii_portrait2
from ASCII.ascii_gameover import fg, bg, RESET, couleurs_disponibles
from ASCII.ascii_portrait import PALETTE as PALETTE1, IMAGE as IMAGE1
from ASCII.ascii_portrait2 import PALETTE as PALETTE2, IMAGE as IMAGE2
from ASCII.ascii_portrait3 import ascii_portrait3


def ligne_image(palette: list, image: list, y: int) -> str:
    ligne = ""
    for x in range(len(image[y])):
        haut = palette[int(image[y][x], 36)]
        bas = palette[int(image[y + 1][x], 36)]
        ligne += fg(haut) + bg(bas) + "▀"
    return ligne + RESET


def ascii_duo() -> None:
    if not couleurs_disponibles():
        print("Deux hommes vous regardent.")
    else:
        print("\033[2J\033[H", end="")
        for y in range(0, len(IMAGE1), 2):
            print(ligne_image(PALETTE1, IMAGE1, y) + "    " + ligne_image(PALETTE2, IMAGE2, y))

def page1(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ascii_duo()
    ascii_portrait3()
    print("                  ")
    ecrire(f"{gameState['nom']}, 23h10 : vous arrivez devant le GRAND CASINO ROYAL pour votre premier jour de travail.")
    ecrire("Un jeune RS6 full black ABERRANTTT ffro est garé devant l'entrée. Le directeur est introuvable...")
    print(f"Que faites-vous ,{gameState['nom']} ?")
    print("1 - Entrer par la grande porte du casino   2 - Passer discrètement par le porte du staff")
    choix: str = input("> ")

    if choix == "1":
        res = 3
    elif choix == "2":
        res = 2
    else:
        print("Choix invalide.")
        res = 1               # on reste sur cette page

    return res


