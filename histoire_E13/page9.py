from OUTILS.ecrire import ecrire, effacer

def page9(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("                  ")
    ecrire("Tu as dormi pendant 1h")
    ecrire("En te réveillant tu vois une femme en train de dormir sur le lit en string ficelle Victoria's Secret à côté de toi")
    print("Que fais-tu ?")
    print("1 - Tu passes pas par 4 chemins et tu proposes une collab avec elle   2 - tu sors discrètement de la chambre pour aller à ton entretien")
    choix: str = input("> ")

    if choix == "1":
        res = 15
    elif choix == "2":
        res = 11
    else:
        print("Choix invalide.")
        res = 9
    return res