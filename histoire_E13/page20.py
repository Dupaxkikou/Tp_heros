from OUTILS.roulette import roulette

def page20(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""
    
    print("                  ")
    roulette(gameState)

    while res == -2:                  # on reste à la table tant que le joueur n'a pas choisi 2 ou 3
        print("Que faites-vous ?")
        print("1 - Vous continuez à jouer à la roulette   2 - Vous voulez changer de jeu  3 - Vous allez rendre votre argent à la mafia ")
        choix: str = input("> ")

        if choix == "1":
            roulette(gameState)
        elif choix == "2":
            res = 14
        elif choix == "3":
            res = 24
        else:
            print("Choix invalide.")
    return res