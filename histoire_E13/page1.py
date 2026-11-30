def page1(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    print("                  ")
    print(f"{gameState['nom']}, 23h10 : vous arrivez devant le GRAND CASINO ROYAL pour votre premier jour de travail.")
    print("Un jeune RS6 full black ABERRANTTT ffro est garé devant l'entrée. Le directeur est introuvable...")
    print(f"Que faites-vous ,{gameState['nom']} ?")
    print("1 - Entrer par la grande porte du casino   2 - Passer discrètement par le porte du staff")
    jaune: str = "\033[1;38;5;220m"   # gras, texte 220
    vert: str = "\033[38;5;46m"   # texte 46
    fin: str = "\033[0m"   # remet le style normal

    print(
    "Vous trouvez "
    + jaune + "une clé" + fin
    + " et une "
    + vert + "potion" + fin
    + " !"
    )
    choix: str = input("> ")

    if choix == "1":
        res = 3
    elif choix == "2":
        res = 2
    else:
        print("Choix invalide.")
        res = 1               # on reste sur cette page

    return res


