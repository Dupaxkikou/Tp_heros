from OUTILS.ecrire import ecrire, effacer


def page28(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("                  ")
    ecrire("Vous reprenez vos esprits et vous retournez au casino.")
    gameState["argent"] = int(gameState["argent"]//2)
    ecrire(f"Vous avez maintenant {gameState['argent']} sur vous")
    input("Appuyez sur Entrée pour continuer... ")
    res = 14

    return res
