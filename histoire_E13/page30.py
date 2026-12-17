from OUTILS.ecrire import ecrire
import random 
from ASCII.ascii_carte import ascii_carte

def page30(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu


    paquet: list = []
    cartes : list = ["As", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Valet", "Dame", "Roi"]
    couleurs : list = ["Coeur", "Carreau", "Trèfle", "Pique"]
    for couleur in couleurs:
        for carte in cartes:
            paquet.append((carte, couleur))
    
    ecrire("Tu as choisi la pilule bleue. Tu dois jouer à un jeu de hasard pour tenter de garder la mallette.")
    ecrire("Voici votre duel : vous allez tirer une carte dans un jeu de 52 cartes. Si vous tirez une carte rouge, vous gardez la mallette. Si vous tirez une carte noire, vous perdez tout.")
    ecrire("Choisissez un nombre entre 1 et 52 :")
    input (">")
    # le nombre tape au dessus sert a rien, tirage au hasard
    carte : list = paquet[random.randint(0,51)]
    ascii_carte([carte[0], carte[1]])
    ecrire(f"Tu as tiré un {carte[0]} de {carte[1]}")
    if carte[1] == "Coeur" or carte[1]=="Carreau" :
        ecrire("Bravo vous pouvez garder le contenu de la mallette qui est de 200 euros")
        gameState["argent"] += 200
        ecrire(f"Vous avez maintenant {gameState['argent']}€")
        input("Appuie sur Entrée pour continuer")
        res = 14
    else :
        ecrire("Pas de chance tu as tiré une carte noire")
        res = 32
        input("Entrée pour avancer")
    return res
