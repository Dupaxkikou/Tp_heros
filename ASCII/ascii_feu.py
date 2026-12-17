import random
import time

from ASCII.ascii_gameover import POLICE, RESET, bg, couleurs_disponibles, fg

LARGEUR = 60
HAUTEUR = 36
NB_IMAGES = 70

PALETTE_FEU = [(13, 2, 34), (50, 5, 40), (90, 8, 45), (140, 12, 40),
               (190, 25, 35), (225, 50, 25), (240, 90, 15), (250, 130, 10),
               (255, 170, 20), (255, 205, 50), (255, 230, 110), (255, 248, 190)]
COULEUR_TEXTE = (209, 248, 255)

POLICE_FEU = {
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "E": POLICE["E"],
}

MESSAGES = [
    "Une petite flamme apparaît sur la gazinière...",
    "L'huile prend feu, les flammes montent !",
    "Le torchon et les rideaux s'enflamment !!",
    "LA CUISINE EST EN FEU !!!",
]


def grille_texte() -> list:
    res = []
    for y in range(HAUTEUR):
        ligne = []
        for x in range(LARGEUR):
            ligne.append(False)
        res.append(ligne)

    for rang in range(7):
        motif = ""
        for lettre in "FEU":
            if lettre != "F":
                motif += "."
            motif += POLICE_FEU[lettre][rang]
        for x in range(len(motif)):
            if motif[x] == "#":
                for dy in range(2):
                    for dx in range(2):
                        res[10 + rang * 2 + dy][(LARGEUR - len(motif) * 2) // 2 + x * 2 + dx] = True
    return res


def mettre_a_jour_feu(chaleur: list, croissance: float) -> None:
    derniere = len(chaleur) - 1
    for x in range(LARGEUR):
        chaleur[derniere][x] = int((len(PALETTE_FEU) - 1) * croissance)

    for y in range(derniere):
        for x in range(LARGEUR):
            # la chaleur vient de la ligne du dessous, un peu decalee (reste ds l'ecran)
            source = min(max(x + random.randint(-1, 1), 0), LARGEUR - 1)
            valeur = chaleur[y + 1][source]
            # 4 chances / 10 de refroidir
            if random.randint(0, 9) < 4:
                valeur -= 1
            chaleur[y][x] = max(valeur, 0)


def couleur_pixel(chaleur: list, grille: list, seuils: list, progression: float,
                  x: int, y: int) -> tuple:
    if grille[y][x] and seuils[y][x] <= progression:
        res = COULEUR_TEXTE
    else:
        res = PALETTE_FEU[chaleur[y][x]]
    return res


def afficher_image(chaleur: list, grille: list, seuils: list, progression: float) -> None:
    print("\033[H", end="")
    for y in range(0, HAUTEUR, 2):
        ligne = ""
        for x in range(LARGEUR):
            haut = couleur_pixel(chaleur, grille, seuils, progression, x, y)
            bas = couleur_pixel(chaleur, grille, seuils, progression, x, y + 1)
            ligne += fg(haut) + bg(bas) + "▀"
        print(ligne + RESET)


def ascii_feu() -> None:
    if not couleurs_disponibles():
        for message in MESSAGES:
            print(message)
            time.sleep(1)
    else:
        chaleur = []
        seuils = []
        for y in range(HAUTEUR):
            chaleur.append([0] * LARGEUR)
            seuils.append([])
            for x in range(LARGEUR):
                seuils[y].append(random.random())
        grille = grille_texte()

        print("\033[2J", end="")
        for image in range(NB_IMAGES):
            croissance = min(image / 35, 1)
            progression = max((image - 40) / 25, 0)
            mettre_a_jour_feu(chaleur, croissance)
            afficher_image(chaleur, grille, seuils, progression)
            time.sleep(0.06)
        time.sleep(1.5)
    print("\033[2J\033[H", end="")


if __name__ == "__main__":
    ascii_feu()
