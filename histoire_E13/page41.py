from OUTILS.ecrire import ecrire, effacer
from ASCII.ascii_victoire import ascii_victoire
import time

def page41(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("YOU WIN AGAINST YOURSELF F**KING BRO LETS GOOOOOOOOOOOOOOOOOOO ******** ********** ** ******* *** [censured]")

    ascii_victoire(gameState["nom"])
    time.sleep(3)
    res = 0

    return res