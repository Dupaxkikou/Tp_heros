
from OUTILS.ecrire import ecrire, effacer
import random
import time
from ASCII.ascii_mort import ascii_mort


def page39(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu


    effacer()
    ecrire("                  ")
    ascii_mort()
    ecrire("Tout devient noir. Une silhouette en capuche apparaît devant vous : la Mort.")
    ecrire("« Tu as perdu, " + gameState["nom"] + ". Mais je suis d'humeur joueuse. »")
    ecrire("« Je te laisse une dernière chance : un lancer de pièce. »")
    ecrire("« Face, tu meurs. Pile, tu repars. »")
    input("Appuyez sur Entrée pour lancer la pièce... ")


    ecrire("La pièce tourne dans les airs...")
    time.sleep(3)

    piece: int = random.randint(1, 2)     # 1 = face, 2 = pile
    if piece == 1:
        ecrire("FACE...")
        ecrire("La Mort sourit. « Désolé. »")
        time.sleep(2)
        res = -1                      # GAME OVER
    else:
        ecrire("PILE !")
        ecrire("La Mort soupire. « Retourne d'où tu viens. Repars au casino, là où tout a commencé »")
        time.sleep(2)
        res = 14
    return res