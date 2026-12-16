import random
import time

from ASCII.ascii_cuisson import afficher_simon
from ASCII.ascii_feu import ascii_feu
from OUTILS.ecrire import ecrire, effacer

def page6(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    MANCHES: int = 5
    ERREURS_PERMISES: int = 2

    print("                  ")
    ecrire("Vous mettez les raviolis dans une casserole. Mais quelle était la recette déjà ?")
    ecrire("Attention : si vous vous trompez trop, vous risquez de mettre le feu à toute la cuisine !")
    print("")
    ecrire("Quatre ingrédients vont s'allumer les uns après les autres :")
    ecrire("  1 = EAU    2 = SEL    3 = RAVIOLIS    4 = GAZ")
    ecrire("Retenez l'ordre, puis tapez-le avec les chiffres (par exemple 3124) et validez avec Entrée.")
    ecrire(f"Il y a {MANCHES} manches et la recette s'allonge à chaque fois.")
    ecrire(f"À la {ERREURS_PERMISES + 1}e erreur, la cuisine prend feu !")
    ecrire("Appuyez sur Entrée pour commencer... ")
    print("\033[2J", end="")

    manche: int = 1
    erreurs: int = 0
    while manche <= MANCHES and erreurs <= ERREURS_PERMISES:
        # la recette : une suite de chiffres tirés au hasard, de plus en plus longue
        recette: str = ""
        for i in range(manche + 2):
            recette = recette + str(random.randint(1, 4))

        # on montre la recette, de plus en plus vite
        pause: float = 0.8 - 0.1 * manche
        afficher_simon(0, manche, MANCHES, erreurs, "Regardez bien la recette...")
        time.sleep(1)
        for chiffre in recette:
            afficher_simon(int(chiffre), manche, MANCHES, erreurs, "Regardez bien la recette...")
            time.sleep(pause)
            afficher_simon(0, manche, MANCHES, erreurs, "Regardez bien la recette...")
            time.sleep(0.2)

        afficher_simon(0, manche, MANCHES, erreurs, "À vous ! Tapez la recette (exemple : 3124)")
        reponse: str = input("> ").replace(" ", "")

        if reponse == recette:
            afficher_simon(0, manche, MANCHES, erreurs, "Bien joué, la recette est bonne !")
            manche = manche + 1
        else:
            erreurs = erreurs + 1
            afficher_simon(0, manche, MANCHES, erreurs, "Mauvaise recette ! Les raviolis chauffent...")
        time.sleep(1.5)

    print("\033[2J\033[H", end="")

    if erreurs <= ERREURS_PERMISES:
        ecrire("Vous avez bien mangé. Vous vous dirigez maintenant vers l'entretien.")
        gameState["reputation"] = gameState["reputation"] + 5
        res = 4
    else:
        ascii_feu()
        ecrire("Les raviolis brûlent et la cuisine prend feu !")
        res = 8
    return res
