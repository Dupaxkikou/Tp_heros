from OUTILS.des import lancer_des


def page22(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""

    print("                  ")
    lancer_des(gameState)

    while res == -2:
        print("Que faites-vous ?")
        if gameState["argent"] >= 1:
            print("1 - Vous continuez à jouer aux dés   2 - Vous voulez changer de jeu  3 - Vous allez rembourser la mafia")
        else:
            gris: str = "\033[38;5;239m"
            gras: str = "\033[1m"
            fin: str = "\033[0m"
            print(gris + "1 - Vous continuez à jouer aux dés   2 - Vous voulez changer de jeu" + fin
                  + gras + "  3 - Vous allez rembourser la mafia" + fin)

        choix = input("> ")

        if choix == "3":
            res = 24
        elif choix != "1" and choix != "2":
            print("Choix invalide.")
        elif gameState["argent"] < 1:
            print("Choix invalide, argent insuffisant.")
        elif choix == "1":
            lancer_des(gameState)
        else:
            res = 14
    return res
