from OUTILS.ecrire import effacer,ecrire
from ASCII.ascii_malette import ascii_mallette

def page4(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    
    effacer()
    print("                  ")
    ascii_mallette()
    ecrire("Vous vous approchez des vestiaires du personnel")
    ecrire("Vous trouvez une malette étrange")
    print("Que faites-vous ?")
    print("1 - Vous volez la malette    2 - Vous passez votre chemin et vous allez directement à votre l'entretien d'embauche")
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