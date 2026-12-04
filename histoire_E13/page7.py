def effacer():
    print("\033[2J\033[H", end="")

def page7(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("                  ")
    print("En tant qu'honnête citoyen, vous décidez de vous rendre à votre entretien d'embauche.")
    print("Le chemin jusqu'au bureau est siiiiiiiiiiiiiiiiiiii longgg")
    print("TIENS, une porte ouverte qui mène à une suite")
    print("Que faites-vous ?")
    print("1 - Vous tapez une petite sieste en bien   2 - Vous passez votre chemin et vous allez directement à votre l'entretien d'embauche")
    choix: str = input("> ")

    if choix == "1":
        print("Vous entrez dans la suite et vous vous allongez sur le lit pour une petite sieste.")
        print("Dans la table de chevet, vous trouvez un papier avec un code : 1911.")
        print("Vous le glissez dans votre poche, il pourrait servir plus tard.")
        input("Appuyez sur Entrée pour vous endormir... ")
        if "code 1911" not in gameState["inventaire"]:
            gameState["inventaire"].append("code 1911")
        res = 9
    elif choix == "2":
        res = 13
    else:
        print("Choix innvalide.")
        res = 7
    return res