"""
ascii_machine : une machine à sous néon en pixel art + écran de résultat.

Deux fonctions à utiliser :
    animer_machine(r1, r2, r3)
        le levier s'abaisse, les trois rouleaux tournent puis s'arrêtent un par un
        sur les symboles r1, r2, r3 ("7", "BAR", "CERISE" ou "CITRON").
    ecran_resultat_machine(r1, r2, r3, gain_net, mise, argent)
        écran JACKPOT (confettis), REMBOURSÉ ou PERDU, avec les gains en chiffres géants.

Nécessite un terminal qui gère les couleurs ANSI 24 bits d'au moins 61 colonnes
sur 20 lignes. Sinon (IDLE, Thonny...), une version texte simple est affichée.

Même technique que la roulette et les dés : deux pixels par caractère "▀".
"""

import math
import random
import time

from ASCII.ascii_gameover import couleurs_disponibles
from ASCII.ascii_roulette import (BLANC, CYAN, FOND, OR, ROSE, animer_ecran, dessiner_nombre,
                                  ecrire, ecrire_degrade, eclaircir, grille_vide,
                                  ligne_composee, ligne_degrade, lignes_image, melanger,
                                  LARGEUR_ECRAN, STYLES)


LARGEUR: int = 61
HAUTEUR: int = 36            # en pixels : 2 pixels par ligne de terminal
NOMS: list = ["7", "BAR", "CERISE", "CITRON"]
VIOLET: tuple = (90, 30, 140)
FENETRE: tuple = (245, 240, 225)
DEPART_X: list = [14, 26, 38]      # colonne de départ de chaque rouleau (10 pixels de large)

STYLES["rembourse"] = {"banniere": "R E M B O U R S É", "degrade": [(255, 170, 60), (200, 60, 40)],
                       "haut": (255, 180, 70), "bas": (200, 80, 50), "ombre": (70, 25, 12),
                       "confettis": False}

# Symboles : 10 x 10 pixels
COULEURS_SYMBOLES: dict = {
    "R": (225, 30, 50), "G": (50, 170, 60), "W": (255, 255, 255), "Y": (255, 225, 50),
    "O": (255, 200, 60), "D": (170, 110, 20), "a": (130, 235, 250), "b": (40, 205, 225),
    "c": (20, 120, 150), "r": (150, 10, 30), "y": (200, 160, 20),
}

SYMBOLES: list = [
    # 7
    ["RRRRRRRRR.", "RWWWWWWRR.", ".......RR.", "......RR..", ".....RR...",
     "....RR....", "...RR.....", "...RR.....", "...rr.....", "...rr....."],
    # BAR
    ["..........", "aaaaaaaaaa", "bbbbbbbbbb", "cccccccccc", "..........",
     "aaaaaaaaaa", "bbbbbbbbbb", "cccccccccc", "..........", ".........."],
    # CERISE
    ["......GG..", ".....G.G..", "....G..G..", "...G....G.", "..RR...RRR",
     ".RRRR.RRRR", ".RWRR.RWRR", ".RRRR.RRRR", "..rr...rr.", ".........."],
    # CITRON
    ["..........", "...YYYYY..", ".YYYYYYYY.", "YYWWYYYYYY", "YYWYYYYYYY",
     "YYYYYYYYYY", ".YYYYYYYY.", "..yyyyyy..", "...yyyy...", ".........."],
]


# ----------------------------------------------------------------------------
# Le décor et la machine
# ----------------------------------------------------------------------------

def construire_fond() -> list:
    """Image du fond : ciel étoilé."""
    hasard = random.Random(7)
    image = []
    for y in range(HAUTEUR):
        ligne = []
        for x in range(LARGEUR):
            ligne.append(FOND)
        image.append(ligne)
    for i in range(45):
        couleur = CYAN
        if hasard.random() < 0.5:
            couleur = ROSE
        image[hasard.randrange(HAUTEUR)][hasard.randrange(LARGEUR)] = melanger(
            FOND, couleur, 0.35 + hasard.random() * 0.4)
    return image


FOND_IMAGE: list = construire_fond()


def dessiner_corps(image: list) -> None:
    """Corps rouge de la machine avec liseré doré."""
    for y in range(1, 36):
        for x in range(8, 53):
            coin = (x in (8, 52) and y in (1, 35)) or (x in (9, 51) and y in (1, 35)) \
                or (x in (8, 52) and y in (2, 34))
            if not coin:
                if x in (8, 52) or y in (1, 35):
                    image[y][x] = (240, 190, 60)
                elif x in (9, 51) or y in (2, 34):
                    image[y][x] = ROSE
                else:
                    image[y][x] = melanger((190, 30, 110), (95, 12, 75), y / 34)


def dessiner_lumieres(image: list, i: int, lueur: bool) -> None:
    """Bandeau lumineux au-dessus des rouleaux."""
    for y in range(4, 7):
        for x in range(12, 50):
            image[y][x] = (40, 10, 60)
    couleurs = [ROSE, CYAN, OR]
    for j in range(10):
        c = couleurs[(j + i) % 3]
        if not lueur and (j + i) % 3 != 0:
            c = melanger((40, 10, 60), c, 0.35)
        x = 13 + 4 * j
        image[5][x] = c
        image[5][x + 1] = c
        image[4][x] = melanger((40, 10, 60), c, 0.4)
        image[4][x + 1] = melanger((40, 10, 60), c, 0.4)


def couleur_rouleau(u: int, y: int, decalage: float) -> tuple:
    """Couleur du pixel (colonne u du rouleau, ligne y) quand la bande est décalée."""
    s = int(math.floor(y - 13 + decalage))
    v = s % 12
    couleur = FENETRE
    if v < 10:
        code = SYMBOLES[(s // 12) % 4][v][u]
        if code != ".":
            couleur = COULEURS_SYMBOLES[code]
    if y in (11, 24):
        couleur = eclaircir(couleur, 0.55)
    elif y in (12, 23):
        couleur = eclaircir(couleur, 0.8)
    return couleur


def dessiner_rouleaux(image: list, decalages: list) -> None:
    """Fenêtre des trois rouleaux."""
    for y in range(9, 27):
        for x in range(12, 50):
            if y in (9, 26) or x in (12, 49):
                image[y][x] = (240, 190, 60)
            else:
                image[y][x] = (60, 20, 70)
    for k in range(3):
        for y in range(11, 25):
            for u in range(10):
                image[y][DEPART_X[k] + u] = couleur_rouleau(u, y, decalages[k])
    # flèches de la ligne gagnante
    for y in (17, 18):
        image[y][10] = OR
        image[y][11] = OR
        image[y][50] = OR
        image[y][51] = OR


def dessiner_levier(image: list, levier: float) -> None:
    """Levier sur le côté (levier = 0 : en haut, 1 : tiré vers le bas)."""
    bille = 8 + 12 * levier
    for y in range(int(bille), 28):
        image[y][56] = (190, 190, 200)
        image[y][57] = (120, 120, 135)
    for y in range(26, 30):
        for x in range(54, 60):
            image[y][x] = (70, 40, 90)
    for y in range(int(bille) - 3, int(bille) + 4):
        for x in range(54, 60):
            if math.hypot(x + 0.5 - 57, y + 0.5 - bille) <= 3:
                image[y][x] = eclaircir((230, 30, 60), 1.0 - 0.08 * (x - 54))


def dessiner_bac(image: list, pieces: bool) -> None:
    """Bac à pièces sous les rouleaux."""
    for x in range(18, 44):
        image[28][x] = (240, 190, 60)
        for y in range(29, 34):
            image[y][x] = (25, 10, 35)
    if pieces:
        hasard = random.Random(3)
        for i in range(14):
            x = 19 + hasard.randrange(23)
            y = 31 + hasard.randrange(2)
            image[y][x] = OR
            image[y][x + 1] = (255, 235, 140)
            image[y + 1][x] = (190, 130, 30)
            image[y + 1][x + 1] = (190, 130, 30)


def image_machine(decalages: list, levier: float, i: int, lueur: bool, pieces: bool) -> list:
    """Image complète : fond, machine, rouleaux, levier."""
    image = []
    for ligne in FOND_IMAGE:
        image.append(list(ligne))
    dessiner_corps(image)
    dessiner_lumieres(image, i, lueur)
    dessiner_rouleaux(image, decalages)
    dessiner_bac(image, pieces)
    dessiner_levier(image, levier)
    return image


def afficher_image_machine(image: list, titre: str, pied: str) -> None:
    """Redessine tout l'écran : titre, machine, pied de page."""
    print("\033[H" + "\n".join([titre] + lignes_image(image) + [pied]))


# ----------------------------------------------------------------------------
# Animation
# ----------------------------------------------------------------------------

def animation_couleur(r1: str, r2: str, r3: str) -> None:
    """Le levier s'abaisse, les rouleaux tournent et s'arrêtent un par un."""
    titre = ligne_degrade("★  M A C H I N E   À   S O U S  ★", LARGEUR, [ROSE, CYAN])
    finales = [NOMS.index(r1) * 12, NOMS.index(r2) * 12, NOMS.index(r3) * 12]
    durees = [16, 23, 30]
    nb_images = 30

    print("\033[2J", end="")
    for i in range(nb_images + 1):
        decalages = []
        for k in range(3):
            p = min(1.0, i / durees[k])
            freinage = 1 - (1 - p) ** 3
            decalages.append(finales[k] + 48 * (3 + k) * (1 - freinage))
        levier = 0.0
        if i < 8:
            levier = i / 7
        elif i < 14:
            levier = 1 - (i - 8) / 6
        image = image_machine(decalages, levier, i, False, False)
        pulsation = melanger(CYAN, BLANC, abs(math.sin(i / 3)))
        pied = ligne_composee([("LES ROULEAUX TOURNENT...", pulsation, FOND)], LARGEUR)
        afficher_image_machine(image, titre, pied)
        time.sleep(0.04)

    # la machine s'illumine
    pied = ligne_composee([("[ " + r1 + " ]  [ " + r2 + " ]  [ " + r3 + " ]", OR, FOND)], LARGEUR)
    gagne = (r1 == r2 and r2 == r3)
    for j in range(6):
        image = image_machine(finales, 0.0, j, j % 2 == 0, gagne and j % 2 == 0)
        afficher_image_machine(image, titre, pied)
        time.sleep(0.1)


def animation_simple(r1: str, r2: str, r3: str) -> None:
    """Version texte pour les terminaux sans couleurs."""
    print()
    print("Les rouleaux tournent...")
    time.sleep(1)
    print("[ " + r1 + " ]", end="", flush=True)
    time.sleep(0.7)
    print("[ " + r2 + " ]", end="", flush=True)
    time.sleep(0.7)
    print("[ " + r3 + " ]")


def animer_machine(r1: str, r2: str, r3: str) -> None:
    """Anime la machine à sous : les rouleaux s'arrêtent sur r1, r2 et r3."""
    if couleurs_disponibles():
        animation_couleur(r1, r2, r3)
    else:
        animation_simple(r1, r2, r3)


# ----------------------------------------------------------------------------
# Écran de résultat
# ----------------------------------------------------------------------------

def issue_machine(r1: str, r2: str, r3: str) -> str:
    """Retourne jackpot, rembourse ou perdu."""
    res = "perdu"
    if r1 == r2 and r2 == r3:
        res = "jackpot"
    elif r1 == r2 or r2 == r3 or r1 == r3:
        res = "rembourse"
    return res


def construire_ecran_machine(r1: str, r2: str, r3: str, gain_net: float, mise: int,
                             argent: float) -> list:
    """Construit la grille de l'écran de résultat (même mise en page que la roulette)."""
    genre = issue_machine(r1, r2, r3)
    style = STYLES[genre]
    grille = grille_vide()

    ecrire_degrade(grille, 0, style["banniere"], style["degrade"])

    dessiner_nombre(grille, 2, int(gain_net + mise), style)

    pastille = "  " + r1 + "  |  " + r2 + "  |  " + r3 + "  "
    ecrire(grille, 11, (LARGEUR_ECRAN - len(pastille)) // 2, pastille, BLANC, VIOLET)

    if genre == "perdu":
        message = "PERDU : -" + f"{mise:g}" + " €"
    elif genre == "rembourse":
        message = "MISE REMBOURSÉE : 0 €"
    else:
        message = "BÉNÉFICE : +" + f"{gain_net:g}" + " €"
    ecrire_degrade(grille, 13, message, [melanger(BLANC, OR, 0.4), OR])
    ecrire_degrade(grille, 14, "Votre argent : " + f"{argent:g}" + " €", [CYAN, ROSE])
    return grille


def resultat_simple(r1: str, r2: str, r3: str, gain_net: float, mise: int) -> None:
    """Version texte pour les terminaux sans couleurs."""
    genre = issue_machine(r1, r2, r3)
    if genre == "jackpot":
        print("JACKPOT ! Vous gagnez " + f"{gain_net:g}" + "€ de bénéfice !")
    elif genre == "rembourse":
        print("Deux symboles identiques : vous récupérez votre mise.")
    else:
        print("Perdu... Vous perdez " + str(mise) + "€.")


def ecran_resultat_machine(r1: str, r2: str, r3: str, gain_net: float, mise: int,
                           argent: float) -> None:
    """Affiche l'écran de résultat de la machine (jackpot, remboursé ou perdu)."""
    if couleurs_disponibles():
        animer_ecran(construire_ecran_machine(r1, r2, r3, gain_net, mise, argent),
                     issue_machine(r1, r2, r3))
    else:
        resultat_simple(r1, r2, r3, gain_net, mise)
