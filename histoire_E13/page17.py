import time

from OUTILS.ecriture import ecrire, effacer


def page13(gameState: dict) -> int:
    res: int = -1                     # GAME OVER

    effacer()
    ecrire(f"{gameState['nom']}, l'entretien est un désastre.")
    time.sleep(1)
    ecrire("Le directeur ferme le dossier sans un mot et décroche son téléphone.")
    time.sleep(1)
    ecrire("Deux agents de sécurité arrivent et vous raccompagnent vers la sortie.")
    time.sleep(1)
    ecrire("Votre badge est désactivé. Vous êtes viré du GRAND CASINO ROYAL.")
    time.sleep(2)

    effacer()
    print(r"""
   ____    _    __  __ _____    _____     _______ ____
  / ___|  / \  |  \/  | ____|  / _ \ \   / / ____|  _ \
 | |  _  / _ \ | |\/| |  _|   | | | \ \ / /|  _| | |_) |
 | |_| |/ ___ \| |  | | |___  | |_| |\ V / | |___|  _ <
  \____/_/   \_\_|  |_|_____|  \___/  \_/  |_____|_| \_\
""")
    time.sleep(3)
    return res

