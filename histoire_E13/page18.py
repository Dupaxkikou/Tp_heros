from OUTILS.ecrire import effacer, ecrire

def page18(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu



    if "malette de jetons" in gameState["inventaire"] and "mafia_passé" not in gameState["inventaire"]:
        res = 26
    else:
        ecrire("Vous marchez vers la table de lancer de dès")
        ecrire(f"Petit rappel : vous avez {gameState['argent']}€ sur vous.")
        ecrire("Vous vous installez à la table de jeu et vous commencez à jouer.")
        res = 22


    return res
