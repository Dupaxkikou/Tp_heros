from OUTILS.ecrire import ecrire, effacer
import random

from ASCII.ascii_machine import animer_machine, ecran_resultat_machine


def page21(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""
    symboles: list = ["7", "BAR", "CERISE", "CITRON"]
    mise: int = 10
    deja_joue: bool = False

    effacer()
    print("                  ")
    if "malette de jetons" in gameState["inventaire"] and "mafia_passé" not in gameState["inventaire"]:
        res = 26
    else:
        ecrire("Vous marchez vers les machines à sous.")
        ecrire(f"Petit rappel : vous avez {gameState['argent']}€ sur vous.")
        ecrire("Chaque partie coûte 10€. Trois symboles identiques rapportent 60€,")
        ecrire("deux symboles identiques vous rendent votre mise.")

    while res == -2:                  # on reste à la machine tant que le joueur n'a pas choisi 2 ou 3
        print("Que faites-vous ?")
        if deja_joue and gameState["argent"] >= mise:
            print("(Entrée : relancer la machine)")
        if gameState["argent"] >= mise:
            print("1 - Vous lancez la machine (10€)   2 - Vous voulez changer de jeu  3 - Vous allez rembourser la mafia")
        else:
            gris: str = "\033[38;5;239m"   # texte 239
            fin: str = "\033[0m"           # remet le style normal
            print(gris + "1 - Vous lancez la machine (10€)" + fin + "   2 - Vous voulez changer de jeu  3 - Vous allez rembourser la mafia")

        choix = input("> ")           # la saisie avant de tester le choix
        if choix == "" and deja_joue:
            choix = "1"               # Entrée seule : on relance la machine

        if choix == "2":
            res = 14
        elif choix == "3":
            res = 24
        elif choix != "1":
            print("Choix invalide.")
        elif gameState["argent"] < mise:
            print("Choix invalide, argent insuffisant.")
        else:
            gameState["argent"] -= mise
            rouleau1: str = random.choice(symboles)
            rouleau2: str = random.choice(symboles)
            rouleau3: str = random.choice(symboles)
            animer_machine(rouleau1, rouleau2, rouleau3)
            gain_net: int = -mise
            if rouleau1 == rouleau2 and rouleau2 == rouleau3:
                gain_net = 50
                gameState["argent"] += 60
            elif rouleau1 == rouleau2 or rouleau2 == rouleau3 or rouleau1 == rouleau3:
                gain_net = 0
                gameState["argent"] += mise
            ecran_resultat_machine(rouleau1, rouleau2, rouleau3, gain_net, mise, gameState["argent"])
            deja_joue = True
    return res
