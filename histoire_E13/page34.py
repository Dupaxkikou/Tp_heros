from OUTILS.ecrire import ecrire, effacer
import time

def page34(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu
    OBJECTIF: int = 30                # nombre d'espaces à taper
    DELAI: int = 6                    # secondes pour y arriver

    effacer()
    ecrire("Fier comme un coq, tu ressors du casino")
    ecrire("Habitant loin dans Vice city, la marche est coriace (flemme de prendre un taxi")

    ecrire("tu rentres, mais t'entends des pas derrière toi...")
    ecrire("Quelqu'un te suit ! Il s'agit du Christ Cosmique (jspr tas la ref) ")
    ecrire("")
    ecrire("Tape le plus d'ESPACES possible puis appuie sur Entrée.")
    ecrire("Il en faut " + str(OBJECTIF) + " en moins de " + str(DELAI) + " secondes !")

    reussi: bool = False
    essais: int = 0
    while not reussi and essais < 3:
        input("Appuie sur entrée pour lancer le jeu")
        essais = essais + 1
        print()
        ecrire("Essai " + str(essais) + "/3 - À TON ESPACE ! (puis Entrée)")
        debut: float = time.time()
        saisie: str = input("> ")
        duree: float = time.time() - debut

        espaces: int = saisie.count(" ")
        ecrire("Tu as tapé " + str(espaces) + " espaces en " + str(round(duree, 1)) + " secondes.")

        if espaces >= OBJECTIF and duree <= DELAI:
            reussi = True
        elif duree > DELAI:
            ecrire("Trop lent ! Ils se rapprochent...")
        else:
            ecrire("Pas assez d'espaces ! Ils se rapprochent...")

    if reussi:
        ecrire("Vous claquez la porte derrière vous, en sécurité !")
        input("Appuyez sur Entrée pour continuer... ")
        res = 37
    else:
        ecrire("Ils vous rattrapent...")
        res = 35
    return res

