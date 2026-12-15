"""Mallette suspecte en pixel art, avec rendu en couleurs 24 bits."""

from ASCII.ascii_gameover import RESET, bg, couleurs_disponibles, fg

PALETTE = [
    (10, 12, 16),      # fond
    (4, 5, 7),         # ombre
    (31, 24, 20),      # contour
    (59, 37, 27),      # cuir sombre
    (91, 55, 34),      # cuir
    (130, 79, 44),     # reflet cuir
    (184, 129, 67),    # laiton clair
    (232, 188, 91),    # or
    (122, 82, 32),     # laiton sombre
    (20, 68, 43),      # vert sombre
    (38, 125, 75),     # vert billets
    (74, 172, 102),    # reflet vert
    (236, 220, 165),   # billet clair
    (155, 32, 24),     # voyant rouge
]


def _creer_image() -> list[str]:
    """Dessine une mallette fermée, marquée d'un symbole dollar."""
    largeur, hauteur = 50, 28
    pixels = [[0 for _ in range(largeur)] for _ in range(hauteur)]

    def rectangle(x1: int, y1: int, x2: int, y2: int, couleur: int) -> None:
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                if 0 <= x < largeur and 0 <= y < hauteur:
                    pixels[y][x] = couleur

    def pixel(x: int, y: int, couleur: int) -> None:
        if 0 <= x < largeur and 0 <= y < hauteur:
            pixels[y][x] = couleur

    # Ombre au sol et poignée.
    rectangle(10, 25, 39, 25, 1)
    rectangle(18, 3, 31, 3, 2)
    rectangle(16, 4, 17, 8, 2)
    rectangle(32, 4, 33, 8, 2)
    rectangle(18, 4, 31, 7, 4)
    rectangle(18, 5, 31, 5, 5)
    rectangle(18, 8, 31, 9, 2)
    rectangle(19, 8, 30, 8, 5)

    # Corps fermé : contour épais, couvercle et façade en cuir.
    rectangle(6, 9, 43, 24, 2)
    rectangle(8, 10, 41, 23, 4)
    rectangle(9, 11, 40, 14, 5)
    rectangle(9, 15, 40, 21, 4)
    rectangle(8, 22, 41, 23, 3)
    rectangle(8, 14, 41, 15, 2)
    rectangle(9, 14, 40, 14, 6)
    rectangle(10, 11, 11, 13, 6)
    rectangle(38, 11, 39, 13, 3)
    rectangle(10, 20, 39, 21, 3)

    # Petites attaches de poignée et coins métalliques.
    rectangle(17, 8, 20, 10, 6)
    rectangle(29, 8, 32, 10, 6)
    rectangle(18, 9, 19, 10, 8)
    rectangle(30, 9, 31, 10, 8)
    for x in (8, 39):
        rectangle(x, 21, x + 2, 23, 8)
        pixel(x + 1, 21, 7)

    # Deux fermoirs bien visibles : la mallette reste fermée.
    for x in (15, 33):
        rectangle(x, 13, x + 2, 18, 2)
        rectangle(x, 14, x + 2, 17, 7)
        pixel(x + 1, 16, 8)
        pixel(x + 1, 15, 6)

    # Plaque centrale et symbole $ en pixel art, avec un discret reflet de billet.
    rectangle(21, 15, 28, 20, 8)
    rectangle(22, 15, 27, 19, 9)
    dollar = [
        "01110",
        "11000",
        "01110",
        "00011",
        "11110",
    ]
    for dy, ligne in enumerate(dollar):
        for dx, valeur in enumerate(ligne):
            if valeur == "1":
                pixel(23 + dx, 15 + dy, 12 if dy in (0, 4) else 11)

    # Voyant rouge : petit détail qui rend la mallette suspecte.
    pixel(37, 16, 13)
    pixel(37, 17, 2)

    # Encodage base 36, comme dans l'exemple fourni.
    chiffres = "0123456789abcdefghijklmnopqrstuvwxyz"
    return ["".join(chiffres[couleur] for couleur in ligne) for ligne in pixels]


IMAGE = _creer_image()


def ascii_mallette() -> None:
    """Affiche la mallette en couleurs ou une description simple."""
    if not couleurs_disponibles():
        print("Une mallette fermée, lourde et suspecte, marquée d'un symbole dollar.")
        return

    print("\033[2J\033[H", end="")
    for y in range(0, len(IMAGE), 2):
        ligne = ""
        for x in range(len(IMAGE[y])):
            haut = PALETTE[int(IMAGE[y][x], 36)]
            bas = PALETTE[int(IMAGE[y + 1][x], 36)]
            ligne += fg(haut) + bg(bas) + "▀"
        print(ligne + RESET)


if __name__ == "__main__":
    ascii_mallette()
