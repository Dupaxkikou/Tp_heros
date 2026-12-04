import time

from OUTILS.ecrire import ecrire, effacer
from ASCII.ascii_chambre import ascii_chambre


def page15(gameState: dict) -> int:
    res: int = -1                     # A remplacer par la page suivante voulue (-1 = GAME OVER)

    ascii_chambre()                   # le couple dans le lit, une pause, puis le patron qui entre
    time.sleep(2)
    return res
