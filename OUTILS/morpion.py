import random
import time

from ASCII.ascii_morpion import afficher_morpion


def _lignes() -> list:
    res: list = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]
    return res


def _gagnant(plateau: list) -> str:
    res: str = ""
    lignes: list = _lignes()
    for ligne in lignes:
        if plateau[ligne[0]] != " " and plateau[ligne[0]] == plateau[ligne[1]] == plateau[ligne[2]]:
            res = plateau[ligne[0]]
    return res


def _case_gagnante(plateau: list, symbole: str) -> int:
    res: int = -1
    lignes: list = _lignes()
    for ligne in lignes:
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
    res: int = -1
    # 1 coup / 4 au hasard sinon il serait imbattable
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


def jouer_partie(message: str) -> str:
    plateau: list = [" "] * 9
    fin: str = ""
    while fin == "":
        afficher_morpion(plateau, message)
        choix: str = input("Votre case (1 à 9) > ")

        if choix == "0":
            fin = "gagne"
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
                time.sleep(random.randint(1, 3))
                case_ordi: int = _coup_ordi(plateau)
                plateau[case_ordi] = "O"
                message = "L'adversaire a joué en case " + str(case_ordi + 1) + ". À vous !"
                if _gagnant(plateau) == "O":
                    fin = "perdu"

    afficher_morpion(plateau, "Partie terminée.")
    return fin
