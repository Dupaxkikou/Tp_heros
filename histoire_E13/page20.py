from OUTILS.roulette import roulette

def page20(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""
    
    print("                  ")
    roulette(gameState)

    while res == -2:                  # on reste à la table tant que le joueur n'a pas choisi 2 ou 3
        print("Que faites-vous ?")
        if gameState["argent"] >= 1 :
            print("1 - Vous continuez à jouer à la roulette   2 - Vous voulez changer de jeu  3 - Vous allez rendre votre argent à la mafia ")
            if choix == "1":
                roulette(gameState)
            elif choix == "2":
                res = 14
            elif choix == "3":
                res = 24
            else:
                print("Choix invalide.")
        else :
            style1: str = "\033[38;5;239m"   # texte 239
            jaune: str = "\033[1m"   # gras
            fin: str = "\033[0m"   # remet le style normal

            print(
                style1 + "1 - Vous continuez à jouer à la roulette   2 - Vous voulez changer de jeu" + fin
                + jaune + "  3 - Vous allez rendre votre argent à la mafia" + fin
            )
            if choix == "3":
                res = 24
            elif choix == "3" or choix == "2" :
                print("Choix invaalide argenrt insuffisant")
            else:
                print("Choix invalide.")
            
        choix: str = input("> ")

        
    return res