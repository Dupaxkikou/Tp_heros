# les 8 lignes gagnantes (numéros de cases de 0 à 8)
LIGNES: list = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]


def _afficher(plateau: list) -> None:
    """Affiche la grille : les cases vides montrent leur numéro."""
    cases: list = []
    for i in range(9):
        if plateau[i] == " ":
            cases.append(str(i + 1))
        else:
            cases.append(plateau[i])
    print()
    print(" " + cases[0] + " | " + cases[1] + " | " + cases[2])
    print("---+---+---")
    print(" " + cases[3] + " | " + cases[4] + " | " + cases[5])
    print("---+---+---")
    print(" " + cases[6] + " | " + cases[7] + " | " + cases[8])
    print()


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
    """L'adversaire (O) : il gagne si possible, sinon il bloque, sinon centre, coins, côtés."""
    res: int = _case_gagnante(plateau, "O")
    if res == -1:
        res = _case_gagnante(plateau, "X")
    if res == -1 and plateau[4] == " ":
        res = 4
    if res == -1:
        for case in [0, 2, 6, 8, 1, 3, 5, 7]:
            if res == -1 and plateau[case] == " ":
                res = case
    return res


def _demander_case(plateau: list) -> int:
    """Demande une case au joueur jusqu'à ce qu'elle soit valide."""
    res: int = -1
    while res == -1:
        choix: str = input("Votre case (1 à 9) > ")
        if choix in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            if plateau[int(choix) - 1] == " ":
                res = int(choix) - 1
            else:
                print("Cette case est déjà prise.")
        else:
            print("Tapez un chiffre de 1 à 9.")
    return res


def _partie() -> str:
    """Joue une partie : retourne "gagne", "perdu" ou "egalite"."""
    plateau: list = [" "] * 9
    fin: str = ""
    while fin == "":
        _afficher(plateau)
        plateau[_demander_case(plateau)] = "X"
        if _gagnant(plateau) == "X":
            fin = "gagne"
        elif " " not in plateau:
            fin = "egalite"
        else:
            plateau[_coup_ordi(plateau)] = "O"
            if _gagnant(plateau) == "O":
                fin = "perdu"
    _afficher(plateau)
    return fin


def page13(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    print("Un inconnu vous propose une partie de morpion. Vous jouez X et vous commencez.")
    print("Gagnez pour continuer. Si vous perdez, ou si vous faites deux égalités de suite, c'est fini !")

    egalites: int = 0
    resultat: str = ""
    while resultat == "":
        partie: str = _partie()
        if partie == "egalite":
            egalites = egalites + 1
            if egalites == 2:
                resultat = "perdu"
            else:
                print("Égalité ! On rejoue, mais une deuxième égalité de suite vous sera fatale.")
        else:
            resultat = partie

    if resultat == "gagne":
        print("Vous avez battu votre adversaire !")
        res = 14                      # A remplacer par la page suivante voulue
    else:
        print("Vous avez perdu...")
        res = -1
    return res
