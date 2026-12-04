import time
from OUTILS.ecrire import ecrire, effacer
from ASCII.ascii_police import ascii_police

def effacer():
    print("\033[2J\033[H", end="")


def page12(gameState: dict) -> int:
    res: int = -1                     # GAME OVER

    effacer()
    ascii_police(gameState["nom"])    # image fixe de la voiture de police
    time.sleep(4)                     # on la laisse 2 secondes, puis le GAME OVER s'affiche
    return res
