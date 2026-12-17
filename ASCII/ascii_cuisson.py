RESET = "\033[0m"
GRIS = "\033[90m"
VERT = "\033[32m"
ROUGE = "\033[31m"
JAUNE = "\033[33m"
BLANC = "\033[97m"

INGREDIENTS = [
    ("EAU", "\033[34m", "\033[44m\033[97m"),
    ("SEL", "\033[97m", "\033[47m\033[30m"),
    ("RAVIOLIS", "\033[33m", "\033[43m\033[30m"),
    ("GAZ", "\033[31m", "\033[41m\033[97m"),
]

CASSEROLE = [
    r"          _______________",
    r"         /               \ ",
    r"    ____/_________________\____",
    r"   (____|                 |____)",
    r"        |    RAVIOLIS     |",
    r"        |_________________|",
]


def afficher_simon(allume: int, manche: int, total: int, erreurs: int, message: str) -> None:
    print("\033[H", end="")

    for ligne in CASSEROLE:
        print(" " * 6 + GRIS + ligne + RESET + "\033[K")
    print("\033[K")

    haut = "    "
    milieu = "    "
    bas = "    "
    for i in range(4):
        nom = INGREDIENTS[i][0]
        if i + 1 == allume:
            style = INGREDIENTS[i][2]
        else:
            style = INGREDIENTS[i][1]
        texte = (str(i + 1) + " " + nom).center(12)
        haut = haut + style + "┌" + "─" * 12 + "┐" + RESET + "  "
        milieu = milieu + style + "│" + texte + "│" + RESET + "  "
        bas = bas + style + "└" + "─" * 12 + "┘" + RESET + "  "
    print(haut + "\033[K")
    print(milieu + "\033[K")
    print(bas + "\033[K")
    print("\033[K")

    print("    " + BLANC + "Manche " + str(manche) + " / " + str(total) + RESET
          + "      Erreurs : " + ROUGE + "X" * erreurs + GRIS + "." * (3 - erreurs) + RESET + "\033[K")
    print("\033[K")
    print("    " + JAUNE + message + RESET + "\033[K")
    print("\033[J", end="")
