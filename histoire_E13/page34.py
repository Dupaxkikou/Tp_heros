from OUTILS.ecrire import ecrire, effacer
import time

OBJECTIF: int = 30        # nombre d'espaces à taper
DELAI: int = 6            # secondes pour y arriver

def page34(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("Fier comme un coq, tu ressors du casino")
    ecrire("Habitant loin dans Vice city, la marche est coriace (flemme de prendre un taxi")

    ecrire("tu rentres, mais t'entends des pas derrière toi...")
    ecrire("Quelqu'un te suit ! Il s'agirait du Christ Cosmique (jspr tas la ref) ")
    ecrire("")
    ecrire("Tapes le plus d'ESPACES possible puis appuyes sur Entrée.")
    ecrire("Il en faut " + str(OBJECTIF) + " en moins de " + str(DELAI) + " secondes !")
    input("Appuyes sur Entrée pour commencer... ")

    reussi: bool = False
    essais: int = 0
    while not reussi and essais < 3:
        essais = essais + 1
        print()
        print("Essai " + str(essais) + "/3 - À TON ESPACE ! (puis Entrée)")
        debut: float = time.time()
        saisie: str = input("> ")
        duree: float = time.time() - debut

        espaces: int = saisie.count(" ")
        print("Tu as tapé " + str(espaces) + " espaces en " + str(round(duree, 1)) + " secondes.")

        if espaces >= OBJECTIF and duree <= DELAI:
            reussi = True
        elif duree > DELAI:
            print("Trop lent ! Ils se rapprochent...")
        else:
            print("Pas assez d'espaces ! Ils se rapprochent...")

    if reussi:
        print("Vous claquez la porte derrière vous, en sécurité !")
        res = 35                      # A remplacer par la page suivante voulue
    else:
        print("Ils vous rattrapent...")
        res = -1                      # GAME OVER (ou une autre page de ton choix)
    return res