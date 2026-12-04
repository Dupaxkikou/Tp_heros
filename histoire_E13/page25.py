from OUTILS.ecrire import ecrire, effacer


def page25(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("la tête que l'histoire est moins drôle si tu restes honnête donc recommence et tape 1")
    print("t'auras pas le choix c'est une boucle infernale")
    print("appuie sur ta touche préférée")
    input()
    res = 23
    return res
