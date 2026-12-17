from ASCII.ascii_gameover import couleurs_disponibles

RESET = "\033[0m"
GRIS = "\033[90m"
ROUGE = "\033[91m"
CYAN = "\033[96m"
JAUNE = "\033[93m"


def _symbole(plateau: list, i: int) -> str:
    if plateau[i] == "X":
        res = ROUGE + "X" + RESET
    elif plateau[i] == "O":
        res = CYAN + "O" + RESET
    else:
        res = GRIS + str(i + 1) + RESET
    return res


def afficher_morpion(plateau: list, message: str) -> None:
    if not couleurs_disponibles():
        for ligne in range(3):
            texte = ""
            for colonne in range(3):
                case = plateau[ligne * 3 + colonne]
                if case == " ":
                    case = str(ligne * 3 + colonne + 1)
                texte = texte + " " + case + " |"
            print(texte[:-1])
        print(message)
    else:
        print("\033[H", end="")
        print("\033[K")
        print("   " + JAUNE + "M O R P I O N" + RESET + "\033[K")
        print("  ┌───┬───┬───┐\033[K")
        for ligne in range(3):
            texte = "  │"
            for colonne in range(3):
                texte = texte + " " + _symbole(plateau, ligne * 3 + colonne) + " │"
            print(texte + "\033[K")
            if ligne < 2:
                print("  ├───┼───┼───┤\033[K")
        print("  └───┴───┴───┘\033[K")
        print("  Vous : " + ROUGE + "X" + RESET + "   Adversaire : " + CYAN + "O" + RESET + "\033[K")
        print("\033[K")
        print("  " + JAUNE + message + RESET + "\033[K")
        print("\033[J", end="")
