import random
import time

from ASCII.ascii_cuisson import CASSEROLE
from ASCII.ascii_gameover import couleurs_disponibles

ROUGE = "\033[31m"
ORANGE = "\033[38;5;208m"
JAUNE = "\033[93m"
GRIS = "\033[90m"
RESET = "\033[0m"

LARGEUR = 50          # largeur du feu
HAUTEUR = 14          # hauteur maximale des flammes

# les langues de feu : (position, hauteur maximale)
LANGUES = [(5, 6), (11, 9), (17, 11), (25, 14), (33, 12), (39, 9), (45, 6)]

MESSAGES = [
    "Une petite flamme apparaît sur la gazinière...",
    "L'huile prend feu, les flammes montent !",
    "Le torchon et les rideaux s'enflamment !!",
    "LA CUISINE EST EN FEU !!!",
]


def ascii_feu() -> None:
    """Animation automatique : le feu sort de la casserole et envahit la cuisine."""
    if not couleurs_disponibles():
        for message in MESSAGES:
            print(message)
            time.sleep(1)
    else:
        print("\033[2J", end="")
        for image in range(45):
            croissance: int = min(image * 100 // 30, 100)       # de 0 à 100 % : le feu grandit

            # hauteur de chaque colonne = la plus haute des langues de feu
            hauteurs: list = [0] * LARGEUR
            for langue in LANGUES:
                force: int = langue[1] * croissance // 100 + random.randint(-1, 1)
                for colonne in range(LARGEUR):
                    h: int = force - abs(colonne - langue[0]) * force // 7
                    if h > hauteurs[colonne]:
                        hauteurs[colonne] = h

            # on remplit la grille ligne par ligne, du haut vers le bas
            grille: list = []
            for ligne in range(HAUTEUR, 0, -1):
                texte: str = ""
                for colonne in range(LARGEUR):
                    h = hauteurs[colonne]
                    if ligne > h:
                        if random.randint(1, 60) == 1 and ligne <= h + 5 and h > 0:
                            texte = texte + JAUNE + "."        # une étincelle
                        else:
                            texte = texte + " "
                    else:
                        if ligne * 3 > h * 2:
                            texte = texte + ROUGE
                        elif ligne * 3 > h:
                            texte = texte + ORANGE
                        else:
                            texte = texte + JAUNE
                        if ligne == h:
                            texte = texte + "^"
                        else:
                            texte = texte + random.choice(["(", ")", "|", "*"])
                grille.append(texte + RESET)

            print("\033[H", end="")
            for texte in grille:
                print(texte + "\033[K")
            for ligne in CASSEROLE:
                print("    " + GRIS + ligne + RESET + "\033[K")

            # le message change toutes les 10 images, le dernier clignote
            print("\033[K")
            if image < 30:
                print("    " + ORANGE + MESSAGES[image // 10] + RESET + "\033[K")
            elif image % 2 == 0:
                print("    " + ROUGE + MESSAGES[3] + RESET + "\033[K")
            else:
                print("    " + JAUNE + MESSAGES[3] + RESET + "\033[K")
            time.sleep(0.1)
        time.sleep(1.5)
    print("\033[2J\033[H", end="")


if __name__ == "__main__":
    ascii_feu()
