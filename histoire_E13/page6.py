import random
import time

from ASCII.ascii_cuisson import JAUNE_MAX, ORANGE_MAX, VERT_MAX, afficher_cuisson
from ASCII.ascii_gameover import couleurs_disponibles
from OUTILS.touche import activer_touches, attendre_touche, desactiver_touches, touches_disponibles


def page6(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    print("Vous mettez les raviolis dans une casserole et vous allumez le gaz.")
    print("Attention : si vous ratez la cuisson, vous risquez de mettre le feu à toute la cuisine !")
    print()
    print("Remplissez la barre de cuisson à 100 % en moins de 30 secondes.")
    print("Les raviolis cuisent seulement quand la température est dans la zone verte.")
    print("Réglez le thermostat avec les touches 1, 2, 3 et 4.")
    print("Si la température reste trop longtemps dans le rouge, les raviolis brûlent !")

    if not (touches_disponibles() and couleurs_disponibles()):
        print()
        print("(Ce jeu ne marche pas dans IDLE ou Thonny : vous mangez les raviolis tièdes.)")
        res = 4
    else:
        input("Appuyez sur Entrée pour allumer le gaz... ")
        anciens: object = activer_touches()
        print("\033[2J", end="")

        duree: int = 30
        vitesse_cuisson: float = 0.40      # cuisson gagnée à chaque tour (0,1 s) en zone verte
        temperatures_thermostat: list = [20, 45, 65, 100]

        debut: float = time.time()
        cuisson: float = 0
        temperature: float = 20
        puissance: int = 1
        courant_air: int = 0               # décale la température visée par le thermostat
        temps_rouge: int = 0               # nombre de tours passés dans le rouge
        fin: str = ""

        while fin == "":
            temps_restant: int = duree - int(time.time() - debut)
            ancienne_cuisson: int = int(cuisson)

            # de temps en temps, un courant d'air change la température
            if random.randint(1, 25) == 1:
                courant_air = random.randint(-20, 20)

            # la température se rapproche doucement de celle du thermostat
            cible: int = temperatures_thermostat[puissance - 1] + courant_air
            temperature = temperature + (cible - temperature) * 0.1 + random.randint(-3, 3)
            if temperature < 0:
                temperature = 0
            if temperature > 100:
                temperature = 100

            # selon la zone, la cuisson avance ou les raviolis brûlent
            if temperature < JAUNE_MAX:
                message = "Trop froid : la cuisson n'avance pas !"
            elif temperature < VERT_MAX:
                message = "Parfait, ça cuit !"
                cuisson = cuisson + vitesse_cuisson
            elif temperature < ORANGE_MAX:
                message = "Trop chaud : la cuisson n'avance plus !"
            else:
                message = "ÇA BRÛLE ! Baissez le thermostat !"
                temps_rouge = temps_rouge + 1

            afficher_cuisson(int(cuisson), temperature, puissance, temps_restant,
                             int(cuisson) > ancienne_cuisson, message)

            if cuisson >= 100:
                fin = "gagne"
            elif temps_rouge >= 20:
                fin = "brule"
            elif temps_restant <= 0:
                fin = "temps"

            # touche tapée pendant ce tour : 1, 2, 3 ou 4
            touche: str = attendre_touche(0)
            if touche in ["1", "2", "3", "4"]:
                puissance = int(touche)
            time.sleep(0.1)

        desactiver_touches(anciens)
        print("\033[2J\033[H", end="")

        if fin == "gagne":
            print("Vous avez bien mangé. Vous vous dirigez maintenant vers l'entretien.")
            gameState["reputation"] = gameState["reputation"] + 5
            res = 4
        elif fin == "brule":
            print("Les raviolis brûlent et la cuisine prend feu !")
            res = 8
        else:
            print("Le temps est écoulé : les raviolis ne sont pas cuits et le gaz est resté allumé...")
            print("La cuisine prend feu !")
            res = 8
    return res
