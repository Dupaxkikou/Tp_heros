from OUTILS.ecrire import ecrire


def page26(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    paquet: list = []
    cartes : list = ["As", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Valet", "Dame", "Roi"]
    couleurs : list = ["Coeur", "Carreau", "Trèfle", "Pique"]
    for couleur in couleurs:
        for carte in cartes:
            paquet.append((carte, couleur))
    print(paquet)
    print("                  ")
    print("Tu t'es fait enlever par un gang de la mafia de la cité scientifique de Vice City.")
    print("Ils ont remarque que tu as leur mallette et ils veulent te la prendre !")
    print("Le chef du gang te propose un dilemme : te rendre la mallette ou affronter les conséquences.")
    ecrire("Sois tu prends la pilule rouge et tu me rends la mallette. Et tout ce que tu possèdes")
    ecrire("Sois tu prends la pilule bleue et tu dois jouer à un jeu de hasard pour tenter de la garder.")
    print("1 - Pilule rouge")
    print("2 - Pilule bleue")
    choix: str = input("> ")
    if choix == "1":
        ecrire("Tu as choisi la pilule rouge. Tu rends la mallette et tu es libéré. Mais tu as tout perdu meme tes vetements.")
        res = 27
    elif choix == "2":
        ecrire("Tu as choisi la pilule bleue. Tu dois jouer à un jeu de hasard pour tenter de garder la mallette.")
        ecrire("Voici votre duel : vous allez tirez une carte dans un jeu de 52 cartes. Si vous tirez une carte rouge, vous gardez la mallette. Si vous tirez une carte noire, vous perdez tout.")
        res = 31
    else:
        ecrire("Choisis 1 ou 2 !")
        res = 26

    return res
