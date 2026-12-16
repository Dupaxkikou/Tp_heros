from OUTILS.ecrire import ecrire, effacer
import time


def page24(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("                  ")
    ecrire("Ça y est, vous êtes devant la mafia,")
    ecrire("elle compte votre argent.")
    argent: float = gameState["argent"]
    compte: int = 0
    argent_a_rendre: int = 500
    if "pret" in gameState["inventaire"]:
        argent_a_rendre += 100
        if "pret2" in gameState["inventaire"]:
            argent_a_rendre += 100

    if argent < 1:
        if "pret" in gameState["inventaire"]:
            if "pret2" in gameState["inventaire"]:
                ecrire("VOUS AVEZ ENCORE PERDU TOUT VOTRE ARGENT ???")
                ecrire("Cette fois, ça va très mal se passer pour vous.")
                input("Appuyez sur Entrée pour continuer... ")
                res = -1
            else:
                ecrire("VOUS AVEZ ENCORE PERDU TOUT VOTRE ARGENT ???")
                ecrire("Je vous laisse une dernière chance de vous refaire.")
                ecrire("Je vous prête 100 euros, mais vous devrez me les rendre en plus des 500 et des 100 déjà prêtés.")
                gameState["inventaire"].append("pret2")
                gameState["argent"] += 100
                input("Appuyez sur Entrée pour continuer... ")
                res = 14
        else:
            ecrire("Vous avez perdu tout votre argent ???")
            ecrire("Je vais être gentil, je vous laisse une chance.")
            ecrire("Je vous prête 100 euros, mais vous devrez me les rendre en plus des 500.")
            gameState["inventaire"].append("pret")
            gameState["argent"] += 100
            input("Appuyez sur Entrée pour continuer... ")
            res = 14
    else:
        while argent >= 1:
            time.sleep(0.15)
            if argent >= 100:
                argent -= 100
                compte += 100
            elif argent >= 10:
                argent -= 10
                compte += 10
            else:
                argent -= 1
                compte += 1
            print(compte)
        if gameState["argent"] < argent_a_rendre:
            ecrire("Vous n'avez pas assez, revenez me voir quand vous aurez mon argent.")
            input("Appuyez sur Entrée pour continuer... ")
            res = 14
        else:
            ecrire("C'est bon, votre dette est payée.")
            gameState["argent"] -= argent_a_rendre
            input("Appuyez sur Entrée pour continuer... ")
            res = 34

    return res
