import time
from OUTILS.ecrire import ecrire, effacer
from ASCII.ascii_police import ascii_police


def page12(gameState: dict) -> int:
    res: int = -2

    res = -1
    effacer()
    ascii_police(gameState["nom"])
    time.sleep(4)
    return res
