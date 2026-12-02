from OUTILS.roulette import roulette

def page20(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""
    
    print("                  ")
    roulette(gameState)

    while choix != "2" or choix != "3" or gameState["argent"] > 0:
        print("Que faites-vous ?")
        print("1 - Vous continuez à jouer à la roulette   2 - Vous voulez changer de jeu  3 - Vous allez rendre votre argent à la mafia ")
        choix: str = input("> ")

        if choix == "1":
            roulette(gameState)
        elif choix == "2":
            res = 14
        elif choix == "3":
            res = 24
    return res