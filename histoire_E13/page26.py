from OUTILS.ecrire import ecrire

def page26(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    

    print("                  ")
    ecrire("Tu t'es fait enlever par un gang de la mafia de la cité scientifique.")
    ecrire("Ils ont remarqué que tu as leur mallette et ils veulent te la prendre !")
    ecrire("Le chef du gang te propose un dilemme : te rendre la mallette ou affronter les conséquences.")
    print("")
    ecrire("Soit tu prends la pilule rouge et tu me rends la mallette. Et je te prends la moitié de ton argent")
    ecrire("Soit tu prends la pilule bleue et tu dois jouer à un jeu de hasard pour tenter de la garder.")
    print("1 - Pilule rouge")
    print("2 - Pilule bleue")
    choix: str = input("> ")
    if choix == "1":
        ecrire("Tu as choisi la pilule rouge. Tu rends la mallette et tu es libéré.")
        res = 28
        gameState["inventaire"].append("mafia_passé")
        if "malette de jetons" in gameState["inventaire"]:
            gameState["inventaire"].remove("malette de jetons")
        
    elif choix == "2":
        res = 29
        gameState["inventaire"].append("mafia_passé")
    else:
        ecrire("Choisis 1 ou 2 !")
        res = 26

    
    return res
