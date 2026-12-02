from OUTILS.ecrire import effacer, ecrire
from ASCII.ascii_casino import ascii_casino 


def page14(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ascii_casino()
    ecrire("                  ")
    ecrire("Vous entrez enfin dans les salles de jeu du casino")
    ecrire("On te rappelle que tu as 500€ remboursé a la mafia")
    ecrire("et que tu dois rembourser cette somme à ton ami d'ici 24 heures.")
    ecrire("Tu dois imperativement gagner de l'argent choisis un jeu de hasard pour tenter de remporter le jackpot.")
    print("1 - La roulette   2 - les lances de dés ")
    choix: str = input("> ")

    if choix == "1":
        res = 16
    elif choix == "2":
        res = 18
    else:
        print("Choix invalide.")
        res = 14
    return res