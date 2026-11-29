"""Dessin du mini-jeu de cuisson des raviolis (le jeu est dans la page 6)."""

ROUGE = "\033[31m"
VERT = "\033[32m"
JAUNE = "\033[33m"
ORANGE = "\033[38;5;208m"
GRIS = "\033[90m"
BLANC = "\033[97m"
RESET = "\033[0m"

# Limites des zones de la barre de température (de 0 à 100)
JAUNE_MAX = 35      # en dessous : trop froid
VERT_MAX = 55       # jusqu'ici : la cuisson avance
ORANGE_MAX = 70     # jusqu'ici : trop chaud, au-dessus : ça brûle

LARGEUR = 40        # largeur des barres

CASSEROLE = [
    r"          _______________",
    r"         /               \ ",
    r"    ____/_________________\____",
    r"   (____|                 |____)",
    r"        |    RAVIOLIS     |",
    r"        |_________________|",
]


def couleur_zone(temperature: float) -> str:
    """Retourne la couleur de la zone où se trouve la température."""
    if temperature < JAUNE_MAX:
        couleur = JAUNE
    elif temperature < VERT_MAX:
        couleur = VERT
    elif temperature < ORANGE_MAX:
        couleur = ORANGE
    else:
        couleur = ROUGE
    return couleur


def afficher_cuisson(cuisson: int, temperature: float, puissance: int,
                     temps_restant: int, plus_un: bool, message: str) -> None:
    """Affiche l'écran du jeu : la casserole ne bouge pas, seules les barres changent."""
    print("\033[H", end="")                      # retour en haut de l'écran

    for ligne in CASSEROLE:
        print(" " * 12 + GRIS + ligne + RESET + "\033[K")
    print("\033[K")

    # barre de cuisson
    plein = cuisson * LARGEUR // 100
    texte = "Cuisson".ljust(14) + JAUNE + "█" * plein + GRIS + "░" * (LARGEUR - plein) + RESET
    texte = texte + f" {cuisson:3d} %"
    if plus_un:
        texte = texte + VERT + "  +1" + RESET
    print(texte + "\033[K")
    print("\033[K")

    # barre de température : le triangle montre la température actuelle
    print(" " * (14 + int(temperature * LARGEUR / 101)) + BLANC + "▼" + RESET + "\033[K")
    texte = "Température".ljust(14)
    for i in range(LARGEUR):
        texte = texte + couleur_zone(i * 100 / LARGEUR) + "█"
    print(texte + RESET + "\033[K")
    print("\033[K")

    # thermostat
    texte = "Thermostat".ljust(14)
    for i in range(1, 5):
        if i == puissance:
            texte = texte + BLANC + "[" + str(i) + "]" + RESET + "  "
        else:
            texte = texte + GRIS + " " + str(i) + " " + RESET + "  "
    print(texte + "\033[K")
    print("Temps restant".ljust(14) + str(temps_restant) + " s" + "\033[K")
    print("\033[K")

    print(" " * 14 + couleur_zone(temperature) + message + RESET + "\033[K")
    print("\033[J", end="")                      # efface le reste de l'écran
