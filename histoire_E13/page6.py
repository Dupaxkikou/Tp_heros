import time

from ASCII.ascii_cuisson import JAUNE_MAX, VERT_MAX, afficher_cuisson
from ASCII.ascii_feu import ascii_feu
from OUTILS.touche import activer_touches, attendre_touche, desactiver_touches, touches_disponibles


def page6(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    print("Vous mettez les raviolis dans une casserole et vous allumez le gaz.")
    print("Attention : si vous ratez la cuisson, vous risquez de mettre le feu à toute la cuisine !")
    print()
    print("Remplissez la barre de cuisson à 100 %")
    print("Les raviolis cuisent seulement quand la température est dans la zone VERTE.")
    print("Réglez la puissance du thermostat avec les touches 1, 2, 3 et 4 :")
    print("Si la température reste plus d'une seconde dans le rouge, la cuisine prend feu !")

    input("Appuyez sur Entrée pour allumer le gaz... ")
    anciens: object = activer_touches()
    print("\033[2J", end="")

    vitesse_cuisson: float = 0.60      # cuisson gagnée à chaque tour (0,1 s) en zone verte
    variations: list = [-4, 5, 12]     # de combien la température change à chaque tour (touches 1, 2, 3)

    cuisson: float = 0
    temperature: float = 20
    puissance: int = 1
    temps_rouge: int = 0               # nombre de tours de suite passés dans le rouge
    fin: str = ""

    while fin == "":
        ancienne_cuisson: int = int(cuisson)

        # le thermostat fait monter ou baisser la température
        if puissance < 4:
            temperature = temperature + variations[puissance - 1]
        if temperature < 0:
            temperature = 0
        if temperature > 100:
            temperature = 100

        # selon la zone, la cuisson avance ou les raviolis brûlent
        if temperature < JAUNE_MAX:
            message = "Trop froid : la cuisson n'avance pas !"
            temps_rouge = 0
        elif temperature < VERT_MAX:
            message = "Parfait, ça cuit !"
            cuisson = cuisson + vitesse_cuisson
            temps_rouge = 0
        else:
            message = "ÇA BRÛLE ! Baissez le thermostat !"
            temps_rouge = temps_rouge + 1

        afficher_cuisson(int(cuisson), temperature, puissance,
                            int(cuisson) > ancienne_cuisson, message)

        if cuisson >= 100:
            fin = "gagne"
        elif temps_rouge >= 10 or puissance == 4:
            fin = "brule"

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
    else:
        ascii_feu()
        print("Les raviolis brûlent et la cuisine prend feu !")
        res = 8
    return res
