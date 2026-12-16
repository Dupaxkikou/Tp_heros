import time

from OUTILS.ecrire import ecrire, effacer


def page17(gameState: dict) -> int:
    res: int = -2

    effacer()
    ecrire(f"{gameState['nom']}, l'entretien est un désastre.")
    time.sleep(0.2)
    ecrire("Le directeur ferme le dossier sans un mot et décroche son téléphone.")
    time.sleep(0.2)
    ecrire("Deux agents de sécurité arrivent et vous raccompagnent vers la sortie.")
    time.sleep(0.2)
    ecrire("Votre badge est désactivé. Vous êtes viré du GRAND CASINO ROYAL.")
    time.sleep(4)
    res = -1

    effacer()
    time.sleep(3)
    return res

