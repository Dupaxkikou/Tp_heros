from ASCII.ascii_portrait3 import ascii_portrait3
import time
from OUTILS.ecrire import ecrire,effacer


def page39(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    ascii_portrait3()
    time(3)
    ecrire("Vous venez de mourrir que faites vous ?")
    ecrire("1 - Vous ressusciter  2 - Vous acceptez votre mort")
    choix : str = (">")
    if choix == "1" :
        ecrire("Tu pensais vrmt t'allais ressuciter ? MISKINEEEE")
        res = -1
    elif choix == "2" :
        res=-1
    else : 
        print ("Choix invalide")
        res = 39



    return res
