from OUTILS.ecrire import ecrire, effacer


def page23(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("")
    ecrire("Les années passent, tes cheveux tombent, tu vieillis, tu t'assèches, bref le temps passe.")
    ecrire("Désormais tu es le croupier principal du casino, celui que l'on appelle l'escroqueur de keuh.")
    ecrire("Maintenant que tu maitrises tout le fonctionnement, toi seul manipule l'argent désormais")
    ecrire("Après tout, pourquoi ne pas profiter avant ta retraite ?")
    print("1. Oui, en vrai personne va rien capter si je tape dans la caisse")
    print("2. Non, je suis un honnête homme, je ne ferais jamais ça")
    choix: str = input("> ")


    if choix == "1":
        ecrire("T'es comme ca en fait ....")
       
        res = 27

    elif choix == "2":
        ecrire("Tu as choisi de rester honnête, bien ouej")
        ecrire("Cest con l'IMAMI aurait été mieux avec le 1")
        res = 25

    else:
        print("Choix invalide.")
        res = 23

    return res
