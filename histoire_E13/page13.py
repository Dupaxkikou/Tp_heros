import random
import time

from ASCII.ascii_morpion import afficher_morpion

# les 8 lignes gagnantes (numéros de cases de 0 à 8)
LIGNES: list = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]


def _gagnant(plateau: list) -> str:
    """Retourne "X" ou "O" si une ligne est complète, sinon ""."""
    res: str = ""
    for ligne in LIGNES:
        if plateau[ligne[0]] != " " and plateau[ligne[0]] == plateau[ligne[1]] == plateau[ligne[2]]:
            res = plateau[ligne[0]]
    return res


def _case_gagnante(plateau: list, symbole: str) -> int:
    """Retourne la case qui permet à 'symbole' de gagner tout de suite (ou -1)."""
    res: int = -1
    for ligne in LIGNES:
        compte: int = 0
        vide: int = -1
        for case in ligne:
            if plateau[case] == symbole:
                compte = compte + 1
            elif plateau[case] == " ":
                vide = case
        if compte == 2 and vide != -1:
            res = vide
    return res


def _coup_ordi(plateau: list) -> int:
    """L'adversaire (O) : il gagne si possible, sinon il bloque, sinon centre, coins, côtés.
    Mais une fois sur quatre, il joue au hasard (il est distrait)."""
    res: int = -1
    if random.randint(1, 4) == 1:
        while res == -1:
            case: int = random.randint(0, 8)
            if plateau[case] == " ":
                res = case
    if res == -1:
        res = _case_gagnante(plateau, "O")
    if res == -1:
        res = _case_gagnante(plateau, "X")
    if res == -1 and plateau[4] == " ":
        res = 4
    if res == -1:
        for case in [0, 2, 6, 8, 1, 3, 5, 7]:
            if res == -1 and plateau[case] == " ":
                res = case
    return res


def _partie(message: str) -> str:
    """Joue une partie : retourne "gagne", "perdu" ou "egalite"."""
    plateau: list = [" "] * 9
    fin: str = ""
    while fin == "":
        afficher_morpion(plateau, message)
        choix: str = input("Votre case (1 à 9) > ")

        if choix == "0":
            fin = "gagne"                               # code admin secret : on passe l'épreuve
        elif choix not in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            message = "Tapez un chiffre de 1 à 9."
        elif plateau[int(choix) - 1] != " ":
            message = "Cette case est déjà prise."
        else:
            plateau[int(choix) - 1] = "X"
            message = "À vous de jouer."
            if _gagnant(plateau) == "X":
                fin = "gagne"
            elif " " not in plateau:
                fin = "egalite"
            else:
                afficher_morpion(plateau, "L'adversaire réfléchit...")
                time.sleep(random.randint(1, 3))        # il réfléchit entre 1 et 3 secondes
                case_ordi: int = _coup_ordi(plateau)
                plateau[case_ordi] = "O"
                message = "L'adversaire a joué en case " + str(case_ordi + 1) + ". À vous !"
                if _gagnant(plateau) == "O":
                    fin = "perdu"

    afficher_morpion(plateau, "Partie terminée.")
    return fin


def page13(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    print("Vous arrivez devant le bureau du patron : la porte est ouverte, mais il n'est pas encore là.")
    print("Sur son bureau, un post-it jaune dépasse du sous-main : « Code du coffre : 1911 ».")
    print("Vous remettez tout en place avant qu'il arrive.")
    input("Appuyez sur Entrée une fois que vous avez retenu le code... ")
    print("\033[2J\033[H", end="")          # on efface l'écran : le code n'est plus visible

    print("Votre patron a decidé de revoir ses methodes d'embauche.")
    print("Il vous propose de jouer au morpion contre lui pour savoir si vous etes digne de travailler dans son casino.")
    print("Gagnez pour continuer. Si vous perdez, ou si vous faites deux égalités de suite, c'est fini !")
    input("Appuyez sur Entrée pour commencer... ")

    egalites: int = 0
    resultat: str = ""
    message: str = "À vous de jouer."
    while resultat == "":
        partie: str = _partie(message)
        if partie == "egalite":
            egalites = egalites + 1
            if egalites == 2:
                resultat = "perdu"
            else:
                message = "Égalité ! Une 2e égalité de suite vous sera fatale."
                input("Égalité ! Appuyez sur Entrée pour rejouer... ")
        else:
            resultat = partie

    if resultat == "gagne":
        print("Vous avez battu votre adversaire !")
        res = 19                      # A remplacer par la page suivante voulue
    else:
        print("Vous avez perdu...")
        res = 17
    return res
