def effacer():
    print("\033[2J\033[H", end="")


def page6(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("                  ")
    print("")
    print("")
    print( "")
    print("")
    print("1 -    2 - ")
    choix: str = input("> ")

    if choix == "1":
        res = 
    elif choix == "2":
        res = 
    else:
        print("Choix invalide.")
        res = 
    return res