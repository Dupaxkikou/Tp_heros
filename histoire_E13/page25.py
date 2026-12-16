from OUTILS.ecrire import ecrire, effacer


def page25(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("Tu as choisi de rester honnête, bien ouej")
    ecrire("Cest con l'IMAMI aurait été mieux avec le 1")
    ecrire("l'histoire est moins drôle si tu restes honnête donc recommence et tape 1")
    ecrire("t'auras pas le choix c'est une boucle infernale mais essaye toujours")
    input("Appuie sur Entrée pour continuer")
    gameState["inventaire"].append("honnête")
    if gameState["inventaire"].count("honnête") >= 3:
        res = 38                          # fin secrète : l'honnête homme
    else:
        res = 23
    return res
