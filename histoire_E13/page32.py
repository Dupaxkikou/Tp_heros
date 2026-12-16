from OUTILS.ecrire import ecrire


def page32(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    ecrire("Le gang récupère la mallette et vide vos poches. Vous avez tout perdu.")
    ecrire("Il ne vous reste plus qu'à retourner au casino.")
    gameState["argent"] = 0
    if "malette de jetons" in gameState["inventaire"]:
        gameState["inventaire"].remove("malette de jetons")
    input("Appuyez sur Entrée pour continuer... ")
    res = 33

    return res
