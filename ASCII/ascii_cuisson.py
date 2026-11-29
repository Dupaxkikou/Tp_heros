"""
ascii_cuisson : le dessin du mini-jeu « cuisson des raviolis » (le jeu est dans la page 6).

    scene(restant, cuisson, temperature, puissance, plus_un, message, zone)
        retourne l'écran complet : la casserole (vapeur et flammes), la barre de cuisson,
        la barre de température à 4 zones, le thermostat et le chrono.
"""

from ASCII.ascii_gameover import fg

JAUNE: tuple = (255, 225, 70)
VERT: tuple = (120, 255, 160)
ORANGE: tuple = (255, 150, 50)
ROUGE: tuple = (255, 70, 70)
CYAN: tuple = (40, 205, 225)
BLANC: tuple = (255, 255, 255)
GRIS: tuple = (80, 60, 120)
FER: tuple = (170, 170, 200)
PATE: tuple = (240, 200, 90)

# Limites des zones de température (de 0 à 100) :
# jaune (trop froid) -> vert (ça cuit) -> orange (trop chaud) -> rouge (ça brûle)
JAUNE_MAX: int = 32
VERT_MAX: int = 52
ORANGE_MAX: int = 66

LARGEUR_BARRE: int = 36
COLONNE_BARRE: int = 13

COULEURS_ZONE: dict = {"jaune": JAUNE, "vert": VERT, "orange": ORANGE, "rouge": ROUGE}

CASSEROLE: list = [
    "  ┌───────────┐  ",
    "══╡ ▒▒ ▒▒ ▒▒  ╞══",
    "  └───────────┘  ",
]


def colonne(n: int) -> str:
    """Code ANSI qui place le curseur du terminal à la colonne n."""
    return f"\033[{n}G"


def couleur_temperature(temperature: float) -> tuple:
    """Couleur de la zone qui contient cette température."""
    res = ROUGE
    if temperature < JAUNE_MAX:
        res = JAUNE
    elif temperature < VERT_MAX:
        res = VERT
    elif temperature < ORANGE_MAX:
        res = ORANGE
    return res


def scene(restant: int, cuisson: int, temperature: float, puissance: int,
          plus_un: bool, message: str, zone: str) -> str:
    """Retourne l'écran de la scène (chaque ligne est effacée avant d'être redessinée)."""
    lignes = [""]

    # vapeur : une volute par quart de température
    vapeur = ""
    for i in range(int(temperature / 25)):
        vapeur += colonne(25 + 4 * i) + fg(FER) + ")"
    lignes.append(vapeur)

    for ligne in CASSEROLE:
        lignes.append(colonne(23) + fg(FER) + ligne)

    # flammes : autant que la puissance choisie
    flammes = ""
    for i in range(4):
        couleur = GRIS
        if i < puissance:
            couleur = couleur_temperature(35 + 20 * i)
        flammes += colonne(27 + 3 * i) + fg(couleur) + "▲"
    lignes.append(flammes)
    lignes.append("")

    # barre de cuisson
    plein = cuisson * LARGEUR_BARRE // 100
    ligne = colonne(2) + fg(CYAN) + "CUISSON" + colonne(COLONNE_BARRE) + fg(PATE) + "█" * plein
    ligne += fg(GRIS) + "░" * (LARGEUR_BARRE - plein)
    ligne += colonne(51) + fg(BLANC) + f"{cuisson:3d} %"
    if plus_un:
        ligne += colonne(57) + fg(VERT) + "+1"
    lignes.append(ligne)
    lignes.append("")

    # barre de température
    lignes.append(colonne(COLONNE_BARRE + int(temperature * LARGEUR_BARRE / 101)) + fg(BLANC) + "▼")
    barre = colonne(2) + fg(CYAN) + "TEMPÉRATURE" + colonne(COLONNE_BARRE)
    for i in range(LARGEUR_BARRE):
        barre += fg(couleur_temperature((i + 0.5) * 100 / LARGEUR_BARRE)) + "█"
    lignes.append(barre)
    lignes.append("")

    # thermostat et chrono
    thermostat = colonne(2) + fg(CYAN) + "THERMOSTAT"
    for i in range(1, 5):
        if i == puissance:
            thermostat += colonne(COLONNE_BARRE + 5 * (i - 1)) + fg(BLANC) + "[" + str(i) + "]"
        else:
            thermostat += colonne(COLONNE_BARRE + 5 * (i - 1)) + fg(GRIS) + " " + str(i) + " "
    couleur_chrono = BLANC
    if restant <= 5:
        couleur_chrono = ROUGE
    thermostat += colonne(46) + fg(CYAN) + "TEMPS " + fg(couleur_chrono) + f"{restant:2d} s"
    lignes.append(thermostat)
    lignes.append("")

    lignes.append(colonne(max(1, 1 + (61 - len(message)) // 2)) + fg(COULEURS_ZONE[zone]) + message)

    return "\033[2K" + "\n\033[2K".join(lignes) + "\033[J"
