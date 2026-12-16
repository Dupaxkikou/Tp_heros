from OUTILS.ecrire import ecrire, effacer


def page33(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""

    effacer()
    print("                  ")
    ecrire("Vous vous retrouvez à la rue, les poches vides, sous une pluie fine.")
    ecrire("En marchant, vous apercevez un portefeuille oublié sur un banc.")
    ecrire("Il contient 50€ et une carte d'identité.")
    print()
    print("1 - Garder les 50€   2 - Le rapporter au commissariat")

    while choix != "1" and choix != "2":
        choix = input("> ")
        if choix != "1" and choix != "2":
            print("Choix invalide.")

    if choix == "1":
        ecrire("Votre conscience proteste, mais votre estomac est plus fort. Vous gardez les 50€.")
        gameState["argent"] += 50
    else:
        ecrire("Le policier vous remercie chaleureusement et vous glisse 10€ de récompense.")
        gameState["argent"] += 10
    ecrire(f"Vous avez maintenant {gameState['argent']}€ et une seule idée en tête : retourner au casino.")
    input("Appuyez sur Entrée pour continuer... ")
    res = 14

    return res
