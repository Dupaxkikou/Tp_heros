from OUTILS.ecrire import ecrire, effacer


def page23(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("")
    ecrire("Les années passent, tes cheveux tombent, tu vieillis, bref le temps passe.")
    ecrire("Maintenant que tu maitrises tout le fonctionnement, toi seul manipule l'argent désormais")
    ecrire("Après tout, pourquoi ne pas profiter avant ta retraite ?")
    print("1 - Oui, en vrai personne va rien capter si je tape dans la caisse 2 - Non, je suis un honnête homme, je ne ferais jamais ça")
    choix: str = input("> ")


    if choix == "1":
        res = 27

    elif choix == "2":
        res = 25

    else:
        print("Choix invalide.")
        res = 23

    return res
