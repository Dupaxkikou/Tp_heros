"""Dessin du labyrinthe dans le noir (le jeu est dans la page 11)."""

RESET = "\033[0m"
GRIS = "\033[90m"
BLEU = "\033[94m"
JAUNE = "\033[93m"
VERT = "\033[92m"
BLANC = "\033[97m"


def afficher_labyrinthe(labyrinthe: list, vus: list, x: int, y: int,
                        rayon: int, coups: int, message: str) -> None:
    """Affiche ce que le joueur voit : le bout de couloir éclairé autour de lui
    et, en gris, les endroits où il est déjà passé. Chaque case fait 2 caractères."""
    print("\033[H", end="")
    print(BLANC + "LABYRINTHE DANS LE NOIR" + RESET + "   coups : " + str(coups) + "\033[K")
    print("\033[K")

    for ligne in range(len(labyrinthe)):
        texte = ""
        for colonne in range(len(labyrinthe[ligne])):
            case = labyrinthe[ligne][colonne]
            proche = (colonne - x) ** 2 + (ligne - y) ** 2 <= rayon ** 2    # dans la lumière ?

            if colonne == x and ligne == y:
                texte = texte + JAUNE + "@ "
            elif not vus[ligne][colonne]:
                texte = texte + "  "
            elif case == "E":
                texte = texte + VERT + "▓▓"
            elif case == "#" and proche:
                texte = texte + BLEU + "██"
            elif case == "#":
                texte = texte + GRIS + "██"
            elif proche:
                texte = texte + JAUNE + "· "
            else:
                texte = texte + GRIS + "· "
        print(texte + RESET + "\033[K")

    print("\033[K")
    print(JAUNE + message + RESET + "\033[K")
    print("\033[J", end="")
