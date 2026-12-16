from OUTILS.ecrire import ecrire, effacer


def page10(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    effacer()
    print("                  ")
    ecrire("En cherchant un extincteur, vous tombez sur une malette étrange")
    ecrire("Ca a l'air d'etre une malette de jetons de casino, mais vous ne savez pas à qui elle appartient.")
    ecrire("Que faites-vous ?")
    print("1 - Vous volez le contenus de la malette    2 - Vous passez votre chemin et vous allez directement au casino.")
    choix: str = input("> ")

    if choix == "1":
        gameState["inventaire"].append("malette de jetons")
        res = 14
    elif choix == "2":
        res = 14
    else:
        print("Choix innvalide.")
        res = 10
    return res