import random
import time

from ASCII.ascii_discretion import CENTRE, LARGEUR_BARRE, scene

TOTAL_PAS: int = 8
ERREURS_PERMISES: int = 2

MESSAGES_ERREUR: list = [
    "CRAC ! Le parquet grince... elle remue un peu.",
    "CRAAAC ! Elle ouvre un oeil... une erreur de plus = fin !",
    "CRAAAAC ! Elle se réveille !",
]


def _demi_zone(pas: int) -> int:
    """Taille de la zone verte : elle rétrécit au fil des pas."""
    res: int = 4
    if pas >= 7:
        res = 1
    elif pas >= 4:
        res = 2
    elif pas >= 2:
        res = 3
    return res


def _jouer_un_pas(pas: int, erreurs: int) -> int:
    """Le joueur compte dans sa tête : il appuie sur Entrée pour lever le pied,
    puis une 2e fois après la durée demandée pour le poser.
    Retourne la case du curseur : 8 cases d'écart = 1 seconde d'erreur."""
    cible: float = random.randint(10, 30) / 10          # entre 1,0 et 3,0 secondes

    print("\033[H" + scene(pas, TOTAL_PAS, CENTRE, _demi_zone(pas), erreurs, ERREURS_PERMISES,
                           f"Comptez {cible} secondes dans votre tête", True), end="", flush=True)
    print()
    input("Entrée : vous levez le pied... ")
    debut: float = time.time()
    input("Entrée : vous posez le pied ! ")
    duree: float = time.time() - debut

    curseur: int = CENTRE + int((duree - cible) * 8)
    if curseur < 0:
        curseur = 0
    if curseur > LARGEUR_BARRE - 1:
        curseur = LARGEUR_BARRE - 1
    return curseur


def page11(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    print("Vous vous levez sans un bruit. Elle dort toujours à côté de vous.")
    print("Le parquet est très vieux : chaque pas doit être parfait.")
    print()
    print("Pour chaque pas, on vous donne une durée : appuyez sur Entrée pour lever le pied,")
    print("comptez cette durée dans votre tête, puis appuyez de nouveau sur Entrée pour le poser.")
    print("Plus vous êtes précis, plus le curseur est dans la zone verte.")
    print(f"Il faut faire {TOTAL_PAS} pas jusqu'à la sortie. À la {ERREURS_PERMISES + 1}e erreur, elle se réveille !")
    input("Appuyez sur Entrée pour commencer... ")
    print("\033[2J", end="")

    pas: int = 0
    erreurs: int = 0
    while pas < TOTAL_PAS and erreurs <= ERREURS_PERMISES:
        curseur: int = _jouer_un_pas(pas, erreurs)
        reussi: bool = abs(curseur - CENTRE) <= _demi_zone(pas)
        message: str = "Pas silencieux !"
        if reussi:
            pas = pas + 1
        else:
            erreurs = erreurs + 1
            message = MESSAGES_ERREUR[erreurs - 1]

        print("\033[H" + scene(pas, TOTAL_PAS, curseur, _demi_zone(pas), erreurs,
                                ERREURS_PERMISES, message, reussi), end="", flush=True)
        time.sleep(1.2)

    print("\033[2J\033[H", end="")

    if erreurs > ERREURS_PERMISES:
        print("Elle se réveille en sursaut et se met à hurler à pleins poumons !")
        print("La sécurité du casino arrive en courant.")
        res = -1
    else:
        print("Vous atteignez la porte et la refermez sans un bruit.")
        print("Direction l'entretien d'embauche !")
        res = 12
    return res
