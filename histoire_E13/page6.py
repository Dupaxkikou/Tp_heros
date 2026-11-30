from ASCII.ascii_cuisson import JAUNE_MAX, VERT_MAX, afficher_cuisson
from ASCII.ascii_feu import ascii_feu


def page6(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    print("Vous mettez les raviolis dans une casserole et vous allumez le gaz.")
    print("Attention : si vous ratez la cuisson, vous risquez de mettre le feu à toute la cuisine !")
    print()
    print("Remplissez la barre de cuisson à 100 %")
    print("Les raviolis cuisent seulement quand la température est dans la zone VERTE.")
    print("À chaque tour, réglez le thermostat avec les chiffres 1, 2, 3 ou 4 :")
    print("  1 = la température baisse, 2 = elle monte, 3 = elle monte très vite")
    print("  4 = les raviolis brûlent tout de suite, n'y touchez pas !")
    print("Si la température reste dans le rouge pendant 2 tours, la cuisine prend feu !")
    input("Appuyez sur Entrée pour allumer le gaz... ")
    print("\033[2J", end="")

    vitesse_cuisson: float = 12        # cuisson gagnée à chaque tour passé dans la zone verte
    variations: list = [-8, 10, 22]    # de combien la température change à chaque tour (choix 1, 2, 3)

    cuisson: float = 0
    temperature: float = 20
    puissance: int = 0                 # 0 = le thermostat n'est pas encore réglé
    temps_rouge: int = 0               # nombre de tours de suite passés dans le rouge
    message: str = "Choisissez la puissance du thermostat."
    plus_un: bool = False
    fin: str = ""

    while fin == "":
        afficher_cuisson(int(cuisson), temperature, puissance, plus_un, message)

        choix: str = input("Thermostat (1, 2, 3 ou 4) > ")
        while choix not in ["1", "2", "3", "4"]:
            choix = input("Tapez 1, 2, 3 ou 4 > ")
        puissance = int(choix)

        # le thermostat fait monter ou baisser la température
        if puissance < 4:
            temperature = temperature + variations[puissance - 1]
        if temperature < 0:
            temperature = 0
        if temperature > 100:
            temperature = 100

        # selon la zone, la cuisson avance ou les raviolis brûlent
        ancienne_cuisson: int = int(cuisson)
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
        plus_un = int(cuisson) > ancienne_cuisson

        if cuisson >= 100:
            fin = "gagne"
        elif temps_rouge >= 2 or puissance == 4:
            fin = "brule"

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
