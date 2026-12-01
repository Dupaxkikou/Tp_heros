def attendre(n=300000):
    for i in range(n):
        pass

def effacer():
    print("\033[2J\033[H", end="")

def ecrire(texte):
    for lettre in texte:
        print("_", end="", flush=True)
        attendre()
        print("\b \b", end="", flush=True)
        print(lettre, end="", flush=True)
        attendre()
    print()

def effacer():
    print("\033[2J\033[H", end="")

def page1(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    print("                  ")
    ecrire(f"{gameState['nom']}, 23h10 : vous arrivez devant le GRAND CASINO ROYAL pour votre premier jour de travail.")
    ecrire("Un jeune RS6 full black ABERRANTTT ffro est garé devant l'entrée. Le directeur est introuvable...")
    print(f"Que faites-vous ,{gameState['nom']} ?")
    print("1 - Entrer par la grande porte du casino   2 - Passer discrètement par le porte du staff")
    choix: str = input("> ")

    if choix == "1":
        res = 3
    elif choix == "2":
        res = 2
    else:
        print("Choix invalide.")
        res = 1               # on reste sur cette page

    return res


