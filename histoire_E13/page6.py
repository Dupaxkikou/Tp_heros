import random
import time

from ASCII.ascii_cuisson import JAUNE_MAX, ORANGE_MAX, VERT_MAX, scene
from ASCII.ascii_gameover import couleurs_disponibles
from OUTILS.touche import (activer_touches, attendre_touche, desactiver_touches,
                           touches_disponibles, vider_touches)


DUREE: int = 30                              # secondes pour cuire les raviolis
TEMPERATURE_VISEE: list = [18, 42, 66, 100]  # vers quoi chauffe la casserole aux puissances 1 à 4
VITESSE_CUISSON: float = 4.8                 # % de cuisson gagnés par seconde en zone verte
TEMPS_ROUGE_MAX: float = 1.5                 # secondes en zone rouge avant que ça brûle
BONUS_REPUTATION: int = 5
DERIVE_PAS: float = 110                      # force des caprices de la température (plus grand = plus nerveux)
DERIVE_MAX: float = 28                       # écart maximum du caprice, en degrés
REACTIVITE: float = 1.15                     # vitesse à laquelle la casserole suit le thermostat

MESSAGES: dict = {
    "jaune": "Trop froid : la cuisson n'avance pas !",
    "vert": "Parfait, ça cuit !",
    "orange": "Trop chaud : ça n'avance plus, baisse un peu !",
    "rouge": "ÇA BRÛLE !! BAISSE LE THERMOSTAT !",
}


def _zone(temperature: float) -> str:
    """Nom de la zone de la barre de température."""
    res: str = "rouge"
    if temperature < JAUNE_MAX:
        res = "jaune"
    elif temperature < VERT_MAX:
        res = "vert"
    elif temperature < ORANGE_MAX:
        res = "orange"
    return res


def _derive_suivante(derive: float, dt: float) -> float:
    """Courant d'air, gaz capricieux... : la température visée dérive au hasard."""
    res: float = derive + random.uniform(-DERIVE_PAS, DERIVE_PAS) * dt
    return max(-DERIVE_MAX, min(DERIVE_MAX, res))


def _temperature_suivante(temperature: float, puissance: int, derive: float, dt: float) -> float:
    """La casserole se rapproche petit à petit de la température visée."""
    visee: float = TEMPERATURE_VISEE[puissance - 1] + derive
    res: float = temperature + (visee - temperature) * REACTIVITE * dt
    return max(0, min(100, res))


def _cuire() -> str:
    """Joue la cuisson. Retourne "gagne", "brule" ou "temps"."""
    debut: float = time.time()
    dernier: float = debut
    temperature: float = 20
    puissance: int = 1
    derive: float = 0
    cuisson_exacte: float = 0
    cuisson: int = 0
    temps_rouge: float = 0
    fin_plus_un: float = 0
    resultat: str = "temps"
    fini: bool = False

    vider_touches()
    while not fini:
        maintenant: float = time.time()
        dt: float = min(maintenant - dernier, 0.2)
        dernier = maintenant

        # la température évolue toute seule, le thermostat la fait monter ou descendre
        derive = _derive_suivante(derive, dt)
        temperature = _temperature_suivante(temperature, puissance, derive, dt)
        zone: str = _zone(temperature)

        # zone verte : la cuisson avance ; zone rouge : ça finit par brûler
        if zone == "vert":
            cuisson_exacte = cuisson_exacte + VITESSE_CUISSON * dt
            if int(cuisson_exacte) > cuisson:
                cuisson = min(100, int(cuisson_exacte))
                fin_plus_un = maintenant + 0.3
        if zone == "rouge":
            temps_rouge = temps_rouge + dt
        else:
            temps_rouge = max(0, temps_rouge - dt / 2)

        restant: int = min(DUREE, int(DUREE - (maintenant - debut)) + 1)
        print("\033[H" + scene(restant, cuisson, temperature, puissance,
                               maintenant < fin_plus_un, MESSAGES[zone], zone),
              end="", flush=True)

        if cuisson >= 100:
            resultat = "gagne"
            fini = True
        elif temps_rouge >= TEMPS_ROUGE_MAX:
            resultat = "brule"
            fini = True
        elif maintenant - debut >= DUREE:
            fini = True
        else:
            touche: str = attendre_touche(0.05)
            if touche in ["1", "2", "3", "4"]:
                puissance = int(touche)
    return resultat


def page6(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    print("Dans la cuisine du casino, tu trouves une boîte de raviolis. Tu as faim !")
    print("Tu décides de les faire chauffer... mais si tu rates la cuisson,")
    print("tu risques de mettre le feu à toute la cuisine !")
    print()
    print(f"Remplis la barre de CUISSON à 100 % en moins de {DUREE} secondes.")
    print("Les raviolis cuisent seulement quand la température est dans la zone VERTE.")
    print("Règle le THERMOSTAT avec les touches 1, 2, 3 et 4 (1 = doux, 4 = très fort).")
    print("Attention : la température bouge toute seule, et en zone ROUGE ça brûle !")

    if not (touches_disponibles() and couleurs_disponibles()):
        print()
        print("(Ce mini-jeu demande un vrai terminal, pas IDLE ni Thonny : tu manges les raviolis tièdes.)")
        res = 4
    else:
        input("Appuie sur Entrée pour allumer le gaz... ")
        anciens: object = activer_touches()
        print("\033[2J", end="")
        resultat: str = _cuire()
        desactiver_touches(anciens)
        print("\033[2J\033[H", end="")

        if resultat == "gagne":
            print("Les raviolis sont parfaitement chauds ! Tu te régales.")
            print(f"Le chef serait fier de toi : ta réputation augmente de {BONUS_REPUTATION} points.")
            gameState["reputation"] = gameState["reputation"] + BONUS_REPUTATION
            res = 4
        elif resultat == "brule":
            print("Les raviolis noircissent, la fumée monte... et la casserole prend feu !")
            print("La cuisine s'embrase !")
            res = 8
        else:
            print(f"{DUREE} secondes ont passé et les raviolis ne sont toujours pas cuits.")
            print("Tu as oublié la casserole sur le gaz : elle surchauffe et prend feu !")
            res = 8
    return res
