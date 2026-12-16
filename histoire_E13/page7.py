from OUTILS.ecrire import effacer, ecrire


def page7(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("                  ")
    ecrire("En tant qu'honnête citoyen, vous décidez de vous rendre à votre entretien d'embauche.")
    ecrire("Le chemin jusqu'au bureau est siiiiiiiiiiiiiiiiiiii longgg")
    ecrire("TIENS, une porte ouverte qui mène à une suite")
    ecrire("Que faites-vous ?")
    print("1 - Vous tapez une petite sieste en bien   2 - Vous passez votre chemin et vous allez directement à votre l'entretien d'embauche")
    choix: str = input("> ")

    if choix == "1":
        print("    ")
        jaune: str = "\033[1;38;5;220m"   # gras, texte 220
        fin: str = "\033[0m"   # remet le style normal
        ecrire("Sur la table de chevet, un post-it jaune dépasse : « " + jaune + "Code du coffre : 1911" + fin + " ».")
        gameState["inventaire"].append("code coffre")
        ecrire("Appuyer sur entrée une fois que vous avez retenu le code...")
        input()
        res = 9
    elif choix == "2":
        ecrire("Vous arrivez devant le bureau du patron : la porte est ouverte, mais il n'est pas encore là.")
        jaune: str = "\033[1;38;5;220m"   # gras, texte 220
        fin: str = "\033[0m"   # remet le style normal
        ecrire("Sur la table de chevet, un post-it jaune dépasse : « " + jaune + "Code du coffre : 1911" + fin + " ».")
        ecrire("Vous remettez tout en place avant qu'il arrive.")
        gameState["inventaire"].append("code coffre")
        ecrire("Appuyer sur entrée une fois que vous avez retenu le code...")
        input()
        res = 13
    else:
        print("Choix innvalide.")
        res = 7
    return res