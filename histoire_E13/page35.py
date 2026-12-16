import time
from OUTILS.ecrire import ecrire,effacer
import random
from ASCII.ascii_portrait import ascii_portrait

def page35(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    if "balls énormes" in gameState["inventaire"]:
        adversaire: str = "Hector"
        ecrire("Vous n'avez pas fini de faire parler de vous...")
        ecrire("Hector d'Hossegor, le frère d'Igor, vous attend de pied ferme.")
        ecrire("<<Vous avez tué mon frère. Vous allez le payer, à la roulette russe.>>")
    else:
        adversaire: str = "Igor"
        ecrire("T'es une sou-sou, il t'as rattrapé !")
        ecrire("<<Hey l'ami, donne tout ton flouz (qui dit ça même) >>")
        ecrire("t'es quand même pas tombé si bas donc tu dis <<NON slp>>")
        ecrire("Ce malotru (prénommé Igor, Igor d'hossegor et ancien agent du KGB) te propose donc une roulette russe")
    print()
    print(adversaire + " pose un revolver sur la table. Une seule balle dans le barillet.")
    print("Vous tirez chacun votre tour, toi en premier. Le dernier debout gagne.")
    input("Appuyez sur Entrée pour commencer... ")

    position: int = random.randint(1,6)            # emplacement actuel du barillet
    tour: str = "joueur"
    fin: bool = False

    while not fin:
        if tour == "joueur":            #tour du joueur
            print("")
            print("=== C'est à vous. ===")
            choix: str = ""
            while choix != "1" and choix != "2":
                print("1 - Tirer   2 - Faire tourner le barillet puis tirer")
                choix = input(">")
            if choix == "2":
                ecrire("Vous faites tourner le barillet...")
                time.sleep(1)
                position = random.randint(1, 6)

            print("Vous appuyez sur la détente...")
            time.sleep(2)
            if random.randint(1, 6) == position:
                print("BANG !")

                res = 39                  # GAME OVER

                fin = True
            else:
                ecrire("Clic. Vous êtes sauf.")
                position = position + 1
                if position == 7:
                    position = 1
                tour = "adversaire"
        else:                   #tour de l'adversaire
            print("")
            print("=== L'adversaire prend le revolver et tourne le barillet. ===")
            time.sleep(2)
            if random.randint(1, 6) == position :
                ecrire("BANG ! Il s'effondre. Vous avez gagné !")
                res = 40               
                fin = True
                ascii_portrait()
                time.sleep(2)
            else:
                ecrire("Clic. Il est sauf.")
                position = position + 1
                if position == 7:
                    position = 1
                tour = "joueur"
    return res

