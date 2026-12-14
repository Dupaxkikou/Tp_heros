from OUTILS.ecrire import ecrire, effacer


def page28(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("                  ")
    ecrire("Vous reprenez vos esprits et vous retournez au casino.")
    input("Appuyez sur Entrée pour continuer... ")
    res = 14

    return res
