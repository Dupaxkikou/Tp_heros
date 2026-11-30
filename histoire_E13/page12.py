import time

from ASCII.ascii_police import ascii_police


def page12(gameState: dict) -> int:
    res: int = -1                     # GAME OVER

    ascii_police(gameState["nom"])    # image fixe de la voiture de police
    time.sleep(4)                     # on la laisse 2 secondes, puis le GAME OVER s'affiche
    return res
