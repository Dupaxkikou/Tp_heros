from OUTILS.ecrire import ecrire, effacer


def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    effacer()
    ecrire("=== CRÉATION DU PERSONNAGE ===")
    nom: str = input("Quel est votre nom ? ")
    gameState: dict = {
        "nom": nom,
        "argent": 100,
        "reputation": 0,
        "inventaire": [],
    }
    print(f"Bienvenue, {nom} ! \n")
    return gameState
