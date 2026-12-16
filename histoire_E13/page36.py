from OUTILS.ecrire import ecrire, effacer


def page36(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    choix: str = ""

    effacer()
    print("                  ")
    ecrire("Un sac sur la tête, vous êtes jeté à l'arrière d'une voiture qui roule longtemps.")
    ecrire("Personne ne dit un mot. On entend seulement le cliquetis d'un barillet qui tourne.")
    print()
    print("1 - Vous débattre   2 - Rester calme")

    while choix != "1" and choix != "2":
        choix = input("> ")
        if choix != "1" and choix != "2":
            print("Choix invalide.")

    if choix == "1":
        ecrire("Une main ferme vous cloue au siège. « Du calme, vous aurez bientôt de quoi vous agiter. »")
    else:
        ecrire("Vous restez immobile. « Un homme qui garde son sang-froid... Ça va être intéressant. »")
    ecrire("La voiture s'arrête. On vous retire le sac : vous êtes dans un entrepôt vide.")
    ecrire("Igor vous attend, un revolver à la main.")
    input("Appuyez sur Entrée pour continuer... ")
    res = 35

    return res
