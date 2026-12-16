jaune: str = "\033[1;38;5;220m"   # gras, texte 220
fin: str = "\033[0m"   # remet le style normal
from OUTILS.ecrire import effacer, ecrire


def page5(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("         ")
    ecrire("tu rentre dans ta suite ")
    ecrire("tu va dans la chambre pour faire un dodo avant ton entretient")
    ecrire("Dans la table de chevet tu trouve un papier avec un code dessus, tu le prend et tu le met dans ta poche")
    jaune: str = "\033[1;38;5;220m"   # gras, texte 220
    fin: str = "\033[0m"   # remet le style normal
    ecrire("Sur la table de chevet, un post-it jaune dépasse : « " + jaune + "Code du coffre : 1911" + fin + " ».")
    ecrire("Quand tu as bien retenu le code appuie sur n'importe quelle touche pour t'endormir")
    gameState["inventaire"].append("code coffre")
    choix: str = input("> ")


    if choix == "":
            res = 9
    else:
            res = 9
    return res 