from OUTILS.ecrire import ecrire, effacer

def page40(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("                  ")
    ecrire("Oupsi, il est mort, mais blc c'était un méchant. Tu conserves donc ton argent : il te reste " + str(gameState["argent"]) + "€ ! ")
    ecrire("Tu peux finir le jeu avec ton argent, ou bien tu es vraiment courageux.")
    print("1. Finir le jeu avec ton argent  2. T'as des BALLS ENORME et tu refais une roulette russeS")

    choix: str = input("> ")

    if choix == "1":
        res = 41
    elif choix == "2":
        if "balls énormes" not in gameState["inventaire"]:
            gameState["inventaire"].append("balls énormes")
        res = 35
    else:
        print("Choix invalide.")
        res = 40
    return res
