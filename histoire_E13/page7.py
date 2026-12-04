<<<<<<< HEAD
from OUTILS.ecrire import ecrire,effacer
=======
from OUTILS.ecrire import ecrire, effacer
>>>>>>> ed2d93e1e59fdf1aca0bd3a446c25575aa090aaa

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
        print("    ")
        ecrire("Sur le bureau, un post-it jaune dépasse du sous-main : « Code du coffre : 1911 ».")
        gameState["inventaire"].append("code coffre")
        ecrire("Appuyer sur entrée une fois que vous avez retenu le code...")
        res = 9
    elif choix == "2":
        print("Vous arrivez devant le bureau du patron : la porte est ouverte, mais il n'est pas encore là.")
        print("Sur son bureau, un post-it jaune dépasse du sous-main : « Code du coffre : 1911 ».")
        print("Vous remettez tout en place avant qu'il arrive.")
        input("Appuyez sur Entrée une fois que vous avez retenu le code... ")
        gameState["inventaire"].append("code coffre")
        ecrire("Appuyer sur entrée une fois que vous avez retenu le code...")
        res = 13
    else:
        print("Choix innvalide.")
        res = 7
    return res