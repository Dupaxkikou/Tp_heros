from OUTILS.ecrire import ecrire, effacer
import random


def page37(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""

    effacer()
    print("                  ")
    ecrire("Vous êtes enfin chez vous, le souffle court.")
    ecrire("Mais des phares éclairent la rue : les hommes d'Igor ont retrouvé votre adresse !")
    ecrire("Ils frappent à la porte. Vous n'avez que quelques secondes pour vous cacher.")
    print()
    print("1 - Dans le placard   2 - Sous le lit   3 - Dans la salle de bain")

    while choix != "1" and choix != "2" and choix != "3":
        choix = input("> ")
        if choix != "1" and choix != "2" and choix != "3":
            print("Choix invalide.")

    mauvaise: int = random.randint(1, 3)    # une seule cachette est mauvaise
    ecrire("Vous retenez votre souffle...")
    if int(choix) == mauvaise:
        ecrire("La porte s'ouvre. Ils fouillent la pièce, ouvrent la cachette... et vous trouvent.")
        ecrire("Cette fois, vous ne pourrez pas leur échapper.")
        input("Appuyez sur Entrée pour continuer... ")
        res = -1                          # GAME OVER
    else:
        ecrire("Ils fouillent la pièce, jurent dans une langue étrangère... puis repartent.")
        ecrire("Vous êtes sauvé. Cette fois, c'est vraiment terminé.")
        input("Appuyez sur Entrée pour continuer... ")
        res = 41

    return res
