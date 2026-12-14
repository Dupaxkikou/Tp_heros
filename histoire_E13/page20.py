from OUTILS.roulette import roulette


def page20(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""

    print("                  ")
    roulette(gameState)

    while res == -2:                  # on reste à la table tant que le joueur n'a pas choisi 2 ou 3
        print("Que faites-vous ?")
        if gameState["argent"] >= 1:
            print("1 - Vous continuez à jouer à la roulette   2 - Vous voulez changer de jeu  3 - Vous allez rembourser la mafia")
        else:
            gris: str = "\033[38;5;239m"   # texte 239
            gras: str = "\033[1m"
            fin: str = "\033[0m"           # remet le style normal
            print(gris + "1 - Vous continuez à jouer à la roulette   2 - Vous voulez changer de jeu" + fin
                  + gras + "  3 - Vous allez rembourser la mafia" + fin)

        choix = input("> ")           # la saisie avant de tester le choix

        if choix == "3":
            res = 24
        elif choix != "1" and choix != "2":
            print("Choix invalide.")
        elif gameState["argent"] < 1:
            print("Choix invalide, argent insuffisant.")
        elif choix == "1":
            roulette(gameState)
        else:
            res = 14
    return res
