from OUTILS.ecrire import effacer, ecrire


def page14(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("                  ")
    ecrire("Vous entrez enfin dans les salles de jeu du casino")
    ecrire("On te rappelle que tu es endetté suite à un pari de 500 euros perdu sur un match de foot,")
    ecrire("et que tu dois rembourser cette somme à ton ami d'ici 24 heures.")
    ecrire("Tu dois imperativement gagner de l'argent choisis un jeu de hasard pour tenter de remporter le jackpot.")
    print("1 - La roulette   2 - les lances de dés ")
    choix: str = input("> ")

    if "malette de jetons" in gameState["inventaire"]:
        res = 26
    elif choix == "1":
        res = 16
    elif choix == "2":
        res = 18
    else:
        print("Choix invalide.")
        res = 6
    return res