"""Dessin fixe : la voiture de police arrête le joueur (son nom s'affiche au-dessus de sa tête)."""

from ASCII.ascii_gameover import couleurs_disponibles

ROUGE = "\033[31m"
BLEU = "\033[94m"
JAUNE = "\033[93m"
BLANC = "\033[97m"
GRIS = "\033[90m"
RESET = "\033[0m"

COLONNE_TETE = 52          # colonne de la tête du joueur (le nom est centré dessus)


def colonne(n: int) -> str:
    """Code ANSI qui place le curseur du terminal à la colonne n."""
    return f"\033[{n}G"


def ascii_police(nom: str) -> None:
    """Affiche la voiture de police et le joueur, les mains en l'air, avec son nom."""
    if not couleurs_disponibles():
        print("Une voiture de police vous arrête : " + nom + ", les mains en l'air !")
    else:
        nom = nom[:20]

        print()
        # le nom est centré au-dessus de la tête du joueur
        print(colonne(COLONNE_TETE - len(nom) // 2) + JAUNE + nom + RESET)

        # le joueur, les mains en l'air, à droite de l'écran
        print(GRIS + "  *      ( )           *" + colonne(COLONNE_TETE) + BLANC + "O" + RESET)
        print(colonne(21) + JAUNE + "\"STOP ! POLICE !\"" + colonne(COLONNE_TETE - 1) + BLANC + "\\|/" + RESET)

        # la voiture de police : les gyrophares, le toit, puis la carrosserie
        print(colonne(15) + ROUGE + "▄██▄" + BLEU + " ▄██▄" + colonne(COLONNE_TETE) + BLANC + "|" + RESET)
        print(colonne(11) + BLANC + "____/" + GRIS + "  ____  " + BLANC + "\\____" + colonne(COLONNE_TETE - 1)
              + "/ \\" + RESET)
        print(colonne(9) + BLANC + "_/" + GRIS + "    |       |     " + BLANC + "\\_" + RESET)
        print(colonne(8) + BLANC + "|" + BLEU + "  POLICE  " + BLANC + "------------|" + RESET)
        print(colonne(8) + BLANC + "|______________________|" + RESET)
        print(colonne(12) + GRIS + "(" + BLANC + "O" + GRIS + ")" + colonne(27)
              + GRIS + "(" + BLANC + "O" + GRIS + ")" + RESET)

        print(GRIS + "_" * 64 + RESET)
        print()


if __name__ == "__main__":
    ascii_police("Léa")   # pour tester le dessin seul : python ASCII/ascii_police.py
