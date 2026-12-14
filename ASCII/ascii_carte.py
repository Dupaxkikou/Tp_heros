"""Carte à jouer en pixel art : ascii_carte(["Roi", "Coeur"])."""

from ASCII.ascii_gameover import RESET, bg, couleurs_disponibles, fg


def poser(image: list, motif: list, x: int, y: int, couleurs: dict, zoom: int, retourne: bool) -> None:
    """Dessine un motif sur l'image. Un '.' laisse le pixel tel quel."""
    hauteur: int = len(motif)
    largeur: int = len(motif[0])
    for ligne in range(hauteur * zoom):
        for colonne in range(largeur * zoom):
            i: int = ligne // zoom
            j: int = colonne // zoom
            if retourne:
                i = hauteur - 1 - i
                j = largeur - 1 - j
            if motif[i][j] != ".":
                image[y + ligne][x + colonne] = couleurs[motif[i][j]]


def fond_carte() -> list:
    """Retourne une carte vierge : blanche, bord gris, coins arrondis."""
    blanc: tuple = (245, 242, 232)
    bord: tuple = (150, 145, 160)
    image: list = []
    for y in range(44):
        ligne: list = []
        for x in range(31):
            dx: int = min(x, 30 - x)
            dy: int = min(y, 43 - y)
            if dx + dy < 2:
                ligne.append(None)            # coin transparent
            elif dx == 0 or dy == 0 or dx + dy == 2:
                ligne.append(bord)
            else:
                ligne.append(blanc)
        image.append(ligne)
    return image


def petit_symbole(couleur: str) -> list:
    motifs: dict = {
        "Coeur": [".#.#.", "#####", "#####", ".###.", "..#.."],
        "Carreau": ["..#..", ".###.", "#####", ".###.", "..#.."],
        "Pique": ["..#..", ".###.", "#####", "#####", "..#.."],
        "Trèfle": [".###.", ".###.", "#.#.#", "#####", "..#.."],
    }
    return motifs[couleur]


def grand_symbole(couleur: str) -> list:
    motifs: dict = {
        "Coeur": [".##...##.", "####.####", "#########", "#########", ".#######.",
                  "..#####..", "...###...", "....#....", "........."],
        "Carreau": ["....#....", "...###...", "..#####..", ".#######.", "#########",
                    ".#######.", "..#####..", "...###...", "....#...."],
        "Pique": ["....#....", "...###...", "..#####..", ".#######.", "#########",
                  "#########", ".##.#.##.", "....#....", "..#####.."],
        "Trèfle": ["...###...", "..#####..", "...###...", ".##.#.##.", "#########",
                   "#########", ".##.#.##.", "....#....", "..#####.."],
    }
    return motifs[couleur]


def poser_coins(image: list, valeur: str, couleur: str, encre: tuple) -> None:
    """La valeur et le symbole en haut à gauche, puis à l'envers en bas à droite."""
    chiffres: dict = {
        "A": [".#.", "#.#", "###", "#.#", "#.#"], "V": ["#.#", "#.#", "#.#", "#.#", ".#."],
        "D": ["##.", "#.#", "#.#", "#.#", "##."], "R": ["##.", "#.#", "##.", "#.#", "#.#"],
        "0": ["###", "#.#", "#.#", "#.#", "###"], "1": [".#.", "##.", ".#.", ".#.", "###"],
        "2": ["###", "..#", "###", "#..", "###"], "3": ["###", "..#", "###", "..#", "###"],
        "4": ["#.#", "#.#", "###", "..#", "..#"], "5": ["###", "#..", "###", "..#", "###"],
        "6": ["###", "#..", "###", "#.#", "###"], "7": ["###", "..#", "..#", "..#", "..#"],
        "8": ["###", "#.#", "###", "#.#", "###"], "9": ["###", "#.#", "###", "..#", "###"],
    }
    texte: str = valeur
    if valeur == "As" or valeur == "Valet" or valeur == "Dame" or valeur == "Roi":
        texte = valeur[0]

    teinte: dict = {"#": encre}
    for i in range(len(texte)):
        poser(image, chiffres[texte[i]], 2 + 4 * i, 2, teinte, 1, False)
        poser(image, chiffres[texte[i]], 26 - 4 * i, 37, teinte, 1, True)
    poser(image, petit_symbole(couleur), 2, 8, teinte, 1, False)
    poser(image, petit_symbole(couleur), 24, 31, teinte, 1, True)


def poser_points(image: list, nombre: int, couleur: str, encre: tuple) -> None:
    """Place les symboles des cartes de 2 à 10, comme sur une vraie carte."""
    g: int = 9          # colonne de gauche
    m: int = 13         # colonne du milieu
    d: int = 17         # colonne de droite
    places: dict = {
        2: [(m, 7), (m, 32)],
        3: [(m, 7), (m, 19), (m, 32)],
        4: [(g, 7), (d, 7), (g, 32), (d, 32)],
        5: [(g, 7), (d, 7), (m, 19), (g, 32), (d, 32)],
        6: [(g, 7), (d, 7), (g, 19), (d, 19), (g, 32), (d, 32)],
        7: [(g, 7), (d, 7), (m, 13), (g, 19), (d, 19), (g, 32), (d, 32)],
        8: [(g, 7), (d, 7), (m, 13), (g, 19), (d, 19), (m, 26), (g, 32), (d, 32)],
        9: [(g, 7), (d, 7), (g, 15), (d, 15), (m, 19), (g, 24), (d, 24), (g, 32), (d, 32)],
        10: [(g, 7), (d, 7), (m, 11), (g, 15), (d, 15), (g, 24), (d, 24), (m, 28), (g, 32), (d, 32)],
    }
    for place in places[nombre]:
        # les symboles du bas sont à l'envers
        poser(image, petit_symbole(couleur), place[0], place[1], {"#": encre}, 1, place[1] > 19)


def poser_figure(image: list, valeur: str, couleur: str, encre: tuple) -> None:
    """Dessine le Valet, la Dame ou le Roi dans un cadre doré."""
    teintes: dict = {
        "O": (232, 185, 50),     # or
        "P": (240, 190, 150),    # peau
        "N": (30, 25, 40),       # yeux
        "B": (205, 208, 222),    # barbe et col
        "H": (120, 72, 40),      # cheveux
        "S": (50, 90, 175),      # bleu
        "R": encre,              # habit
    }
    personnages: dict = {
        "Roi": [
            ".O...O...O.", ".OO.OOO.OO.", ".OOOOOOOOO.", ".OSOOROOSO.",
            "..HPPPPPH..", "..HPNPNPH..", "..HPPPPPH..", "..HBBPBBH..",
            "..BBBNBBB..", "..BBBBBBB..", ".RRBBBBBRR.", "RRRRBBBRRRR",
            "RRORRBRRORR", "RRORSOSRORR", "RRORSOSRORR", "PPORSOSRORR",
            "RRORSOSRORR", "RRRRSOSRRRR", "OOOOOOOOOOO", "RRRSSOSSRRR",
            "RRRSSOSSRRR", "OOOOOOOOOOO",
        ],
        "Dame": [
            ".....S.....", "..O.OOO.O..", "..OOOSOOO..", ".HHHHHHHHH.",
            "HHHPPPPPHHH", "HHPPPPPPPHH", "HHPNPPPNPHH", "HHPPPPPPPHH",
            "HH.PPRPP.HH", "HH..PPP..HH", "HH.OPPPO.HH", "HRRROSORRRH",
            "RRRRROORRRR", "RRSRRRRRSRR", "RRSORRROSRR", "PPSRORORSPP",
            ".RRRROORRR.", "..OOOOOOO..", ".RRRRORRRR.", ".RRSRORSRR.",
            "RRRSRORSRRR", "OOOOOOOOOOO",
        ],
        "Valet": [
            "........SS.", ".......SS..", "..RRRRRS...", ".RRRRRRRR..",
            ".OOOOOOOOO.", "..HPPPPPH.O", "..HPNPNPHOO", "..HPPPPPHOO",
            "..H.PRP.H.H", "....PPP...H", "..BBBBBBB.H", ".SSOBBBOSSH",
            "SSSSOBOSSSH", "SSRSSOSSRPP", "SSRSSOSSR.H", "PPRSSOSSR.H",
            "..OOOOOOO.H", "..RRR.RRR.H", "..RRR.RRR.H", "..SSS.SSS.H",
            "..SSS.SSS.H", ".NNNN.NNNNH",
        ],
    }
    # cadre doré
    for y in range(8, 36):
        for x in range(9, 22):
            if x == 9 or x == 21 or y == 8 or y == 35:
                image[y][x] = teintes["O"]
    poser(image, personnages[valeur], 10, 11, teintes, 1, False)


def afficher_pixels(image: list) -> None:
    """Affiche l'image : deux pixels l'un sur l'autre par caractère."""
    for y in range(0, len(image), 2):
        ligne: str = ""
        for x in range(len(image[y])):
            haut: tuple | None = image[y][x]
            bas: tuple | None = image[y + 1][x]
            if haut is None and bas is None:
                ligne += RESET + " "
            elif haut is None:
                ligne += RESET + fg(bas) + "▄"
            elif bas is None:
                ligne += RESET + fg(haut) + "▀"
            else:
                ligne += fg(haut) + bg(bas) + "▀"
        print(ligne + RESET)


def ascii_carte(carte: list) -> None:
    """Affiche la carte tirée. carte = ["valeur", "couleur"], ex : ["As", "Pique"]."""
    valeur: str = carte[0]
    couleur: str = carte[1]

    if not couleurs_disponibles():
        print(f"Carte tirée : {valeur} de {couleur}")
    else:
        encre: tuple = (30, 28, 45)
        if couleur == "Coeur" or couleur == "Carreau":
            encre = (200, 30, 55)

        image: list = fond_carte()
        poser_coins(image, valeur, couleur, encre)
        if valeur == "As":
            poser(image, grand_symbole(couleur), 6, 13, {"#": encre}, 2, False)
        elif valeur == "Valet" or valeur == "Dame" or valeur == "Roi":
            poser_figure(image, valeur, couleur, encre)
        else:
            poser_points(image, int(valeur), couleur, encre)
        afficher_pixels(image)


if __name__ == "__main__":
    ascii_carte(["Roi", "Coeur"])   # pour tester : python -m ASCII.ascii_carte
