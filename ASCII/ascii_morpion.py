"""Dessin de la grille de morpion (le jeu est dans la page 13)."""

from ASCII.ascii_gameover import couleurs_disponibles

RESET = "\033[0m"
GRIS = "\033[90m"
ROUGE = "\033[91m"
CYAN = "\033[96m"
JAUNE = "\033[93m"


def _symbole(plateau: list, i: int) -> str:
    """Retourne le contenu de la case i : X en rouge, O en cyan, ou son numéro en gris."""
    if plateau[i] == "X":
        res = ROUGE + "X" + RESET
    elif plateau[i] == "O":
        res = CYAN + "O" + RESET
    else:
        res = GRIS + str(i + 1) + RESET
    return res


def afficher_morpion(plateau: list) -> None:
    """Affiche la grille : les cases vides montrent leur numéro."""
    if not couleurs_disponibles():
        for ligne in range(3):
            texte = ""
            for colonne in range(3):
                case = plateau[ligne * 3 + colonne]
                if case == " ":
                    case = str(ligne * 3 + colonne + 1)
                texte = texte + " " + case + " |"
            print(texte[:-1])
    else:
        print()
        print("   " + JAUNE + "M O R P I O N" + RESET)
        print("  ┌───┬───┬───┐")
        for ligne in range(3):
            texte = "  │"
            for colonne in range(3):
                texte = texte + " " + _symbole(plateau, ligne * 3 + colonne) + " │"
            print(texte)
            if ligne < 2:
                print("  ├───┼───┼───┤")
        print("  └───┴───┴───┘")
        print("  Vous : " + ROUGE + "X" + RESET + "   Adversaire : " + CYAN + "O" + RESET)
        print()
