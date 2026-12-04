from OUTILS.ecrire import effacer
from ASCII.ascii_malette import ascii_malette

def page4(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    
    effacer()
    print("                  ")
    ascii_malette()
    print("Vous vous approchez des vestiaires du personnel")
    print("Vous trouvez une malette étrange qui contient 200 euros de jetons de casinp")
    print("Que faites-vous ?")
    print("1 - Vous volez le contenus de la malette    2 - Vous passez votre chemin et vous allez directement à votre l'entretien d'embauche")
    choix: str = input("> ")

    if choix == "1":
        gameState["inventaire"].append("malette de jetons")
        res = 13
    elif choix == "2":
        res = 13
    else:
        print("Choix innvalide.")
        res = 4
    return res