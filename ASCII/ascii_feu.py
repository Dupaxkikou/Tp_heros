import random
import time

from ASCII.ascii_gameover import couleurs_disponibles

ROUGE = "\033[31m"
ORANGE = "\033[38;5;208m"
JAUNE = "\033[93m"
GRIS = "\033[90m"
RESET = "\033[0m"

LARGEUR = 50          # largeur du feu
HAUTEUR = 14          # hauteur maximale des flammes

MESSAGES = [
    "Une petite flamme apparaît sur la gazinière...",
    "L'huile prend feu, les flammes montent !",
    "Le torchon et les rideaux s'enflamment !!",
    "LA CUISINE EST EN FEU !!!",
]


def ascii_feu() -> None:
    """Animation automatique : le feu grandit jusqu'à envahir la cuisine."""
    if not couleurs_disponibles():
        for message in MESSAGES:
            print(message)
            time.sleep(1)
    else:
        print("\033[2J", end="")
        for image in range(40):
            hauteur_max: int = min(HAUTEUR, image // 3 + 2)      # le feu grandit peu à peu

            # hauteur de chaque colonne : plus haute au milieu, avec un peu de hasard
            hauteurs: list = []
            for colonne in range(LARGEUR):
                distance: int = abs(colonne - LARGEUR // 2)
                h: int = hauteur_max - distance * hauteur_max // LARGEUR - random.randint(0, 3)
                hauteurs.append(max(h, 1))

            print("\033[H", end="")
            for ligne in range(HAUTEUR, 0, -1):
                texte: str = ""
                for colonne in range(LARGEUR):
                    h = hauteurs[colonne]
                    if ligne > h:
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
                print(texte + RESET + "\033[K")
            print(GRIS + "=" * LARGEUR + RESET)

            # le message change toutes les 10 images
            print("\033[K")
            if image < 30:
                print(ORANGE + MESSAGES[image // 10] + RESET + "\033[K")
            else:
                print(ROUGE + MESSAGES[3] + RESET + "\033[K")
            time.sleep(0.12)
        time.sleep(1.5)
    print("\033[2J\033[H", end="")


if __name__ == "__main__":
    ascii_feu()
