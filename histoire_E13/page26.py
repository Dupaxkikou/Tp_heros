from OUTILS.ecrire import ecrire
import random
from ASCII.ascii_carte import ascii_carte

def page26(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    paquet: list = []
    cartes : list = ["As", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Valet", "Dame", "Roi"]
    couleurs : list = ["Coeur", "Carreau", "Trèfle", "Pique"]
    for couleur in couleurs:
        for carte in cartes:
            paquet.append((carte, couleur))

    print("                  ")
    print("Tu t'es fait enlever par un gang de la mafia de la cité scientifique.")
    print("Ils ont remarque que tu as leur mallette et ils veulent te la prendre !")
    print("Le chef du gang te propose un dilemme : te rendre la mallette ou affronter les conséquences.")
    print("")
    ecrire("Sois tu prends la pilule rouge et tu me rends la mallette. Et tout ce que tu possèdes")
    ecrire("Sois tu prends la pilule bleue et tu dois jouer à un jeu de hasard pour tenter de la garder.")
    print("1 - Pilule rouge")
    print("2 - Pilule bleue")
    choix: str = input("> ")
    if choix == "1":
        ecrire("Tu as choisi la pilule rouge. Tu rends la mallette et tu es libéré.")
        res = 28
    elif choix == "2":
        ecrire("Tu as choisi la pilule bleue. Tu dois jouer à un jeu de hasard pour tenter de garder la mallette.")
        ecrire("Voici votre duel : vous allez tirez une carte dans un jeu de 52 cartes. Si vous tirez une carte rouge, vous gardez la mallette. Si vous tirez une carte noire, vous perdez tout.")
        ecrire("Choisi un nombre entre 1 et 52 :")
        input (">")
        carte : list = paquet[random.randint(0,51)]
        ascii_carte([carte[0], carte[1]])
        ecrire(f"tu as tiré un {carte[0]} de {carte[1]}")
        if carte[1] == "Coeur" or carte[1]=="Carreau" :
            ecrire("Bravo vous pouvez gardez la mallette")
            res = 14
        else :
            ecrire("pas de chance tu a tiré une carte noir")
            res = 32

    else:
        ecrire("Choisis 1 ou 2 !")
        res = 26

    gameState["inventaire"].append("mafia_passé")
    return res
