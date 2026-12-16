from OUTILS.ecrire import effacer, ecrire

def page3(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    effacer()

    print("                  ")
    ecrire("Vous entrez dans le casino. Un réceptionniste vous accueille avec un grand sourire")
    ecrire(f"Monsieur {gameState['nom']} ! Votre suite love roooooom  est prête")
    ecrire( "Il vous prend visiblement pour un riche client...")
    ecrire("Que faites-vous ?")
    print("1 - Jouer le jeu et profiter de la suite   2 - Lui expliquer qu'il y a confusion et que vous êtes juste le nouvel employé")
    choix: str = input("> ")

    if choix == "1":
        res = 5
    elif choix == "2":
        res = 7
    else:
        print("Choix invalide.")
        res = 3
    return res
