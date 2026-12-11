from OUTILS.ecrire import ecrire, effacer
from random import randint
import time


def page27(gameState: dict) -> int:
    """Permet au joueur de voler de l'argent sans dépasser la caisse."""
    res: int = -2
    jour: int = 1
    argent_vole: int = 0
    vole: str = "1"

    effacer()
    ecrire("Tu as choisi de voler de l'argent.")
    ecrire("Mais fais attention à ne pas te faire prendre !")
    ecrire("Si tu voles plus de 200 euros au total, c'est GAME OVER.")

    while argent_vole <= 200 and vole != "2":
        print()
        print(f"=== Jour {jour} ===")
        print(f"Tu as volé {argent_vole} euros jusqu'à présent.")
        print(f"Tu as {gameState['argent']} euros sur toi.")
        print("Veux-tu voler de l'argent ?")
        print("1 - Oui  2 - Non")
        vole = input("> ").strip()

        if vole == "1":
            caisse: int = randint(20, 100)
            ecrire(f"Il y a {caisse} euros dans la caisse.")
            choix_texte: str = input("Combien d'argent veux-tu voler ? ").strip()

            if choix_texte.isdecimal():
                choix: int = int(choix_texte)
                if choix > caisse:
                    ecrire("Tu ne peux pas voler plus que ce qu'il y a dans la caisse !")
                else:
                    argent_vole += choix
                    gameState["argent"] += choix
            else:
                ecrire("Entre un montant entier positif.")
        elif vole != "2":
            ecrire("Choisis 1 pour voler ou 2 pour arrêter.")

        jour += 1

    if argent_vole > 200:
        ecrire("Tu as volé trop d'argent et tu t'es fait cramer !")
        ecrire("GAME OVER")
        time.sleep(2)
        res = -1
    else:
        res = 31

    return res
