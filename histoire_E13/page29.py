from OUTILS.ecrire import ecrire, effacer


def page29(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""

    effacer()
    print("                  ")
    ecrire("Le chef du gang vous fait asseoir à une table bancale, au fond d'un entrepôt.")
    ecrire("Un de ses hommes, Vincenzo, mélange un paquet de cartes avec un sérieux inquiétant.")
    ecrire("« Une carte rouge et vous gardez la mallette. Une carte noire et vous perdez tout. Simple, non ? »")
    print()
    print("1 - Accepter le duel   2 - Tenter de vous enfuir par la porte")

    while choix != "1" and choix != "2":
        choix = input("> ")
        if choix != "1" and choix != "2":
            print("Choix invalide.")

    if choix == "1":
        ecrire("Vous inspirez un grand coup et vous tendez la main vers le paquet.")
    else:
        ecrire("Vous courez vers la porte... qui est fermée à clé. Les gangsters éclatent de rire.")
        ecrire("« Bien tenté. Maintenant, vous tirez. »")
    input("Appuyez sur Entrée pour continuer... ")
    res = 30

    return res
