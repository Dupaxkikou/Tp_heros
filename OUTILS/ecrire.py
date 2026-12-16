def attendre(n: int = 300000) -> None:
    for i in range(n):
        pass


def effacer() -> None:
    print("\033[2J\033[H", end="")


def ecrire(texte: str) -> None:
    for lettre in texte:
        print("_", end="", flush=True)      # la petite barre
        attendre(200000)
        print("\b \b", end="", flush=True)  # efface la barre
        print(lettre, end="", flush=True)   # écrit la lettre
        attendre(300000)
        if lettre == ".":
            attendre(1000000)               # pause plus longue après un point
    print()
