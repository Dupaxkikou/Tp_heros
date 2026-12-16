from OUTILS.ecrire import ecrire, effacer

def page40(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("                  ")
    ecrire("Oupsi, il est mort, mais blc c'était un méchant. Tu conserves donc ton argent : il te reste " + str(gameState["argent"]) + "€ ! ")
    ecrire("Tu peux finir le jeu avec ton argent, ou bien continuer à jouer pour tenter d'en gagner plus.")
    print("1. Finir le jeu avec ton argent  2. Continuer à jouer pour tenter d'en gagner plus")

    choix: str = input("> ")

    if choix == "1":
        res = 41
    elif choix == "2":
        res = 14
    else:
        print("Choix invalide.")
        res = 40
    return res
