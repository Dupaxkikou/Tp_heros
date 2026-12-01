def effacer():
    print("\033[2J\033[H", end="")


def page2(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    
    effacer()
    print("                  ")
    print("Vous arrivez dans la cuisine, vous mourrez de faim.")
    print("Des raviolis son posés sur le plan de travail.")
    print("Que faites-vous ?")
    print("1 - Vous les cuisinez    2 - La flemme et vous fouillez les vestiairses a la recherche de biscuits")
    choix: str = input("> ")

    if choix == "1":
        res = 6
    elif choix == "2":
        res = 4
    else:
        print("Choix invalide.")
        res = 2  
    return res
