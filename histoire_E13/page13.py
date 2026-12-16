import time

from OUTILS.ecrire import ecrire, effacer
from OUTILS.morpion import jouer_partie


def page13(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    ecrire("Votre patron a décidé de revoir ses méthodes d'embauche.")
    ecrire("Il vous propose de jouer au morpion contre lui pour savoir si vous êtes digne de travailler dans son casino.")
    ecrire("Gagnez pour continuer. Si vous perdez, ou si vous faites deux égalités de suite, c'est fini !")
    input("Appuyez sur Entrée pour commencer... ")

    egalites: int = 0
    resultat: str = ""
    message: str = "À vous de jouer."
    while resultat == "":
        partie: str = jouer_partie(message)
        if partie == "egalite":
            egalites = egalites + 1
            if egalites == 2:
                resultat = "perdu"
            else:
                message = "Égalité ! Une 2e égalité de suite vous sera fatale."
                input("Égalité ! Appuyez sur Entrée pour rejouer... ")
        else:
            resultat = partie

    if resultat == "gagne":
        ecrire("Bravo ! Vous avez gagné contre votre patron. Il vous embauche en tant que croupier.")
        time.sleep(2)
        res = 19  
    else:
        ecrire("Vous avez perdu...")
        res = 17
    return res
