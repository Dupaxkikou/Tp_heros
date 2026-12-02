import time

from OUTILS.ecrire import ecrire, effacer


def page17(gameState: dict) -> int:
    res: int = -1                     # GAME OVER

    effacer()
    ecrire(f"{gameState['nom']}, l'entretien est un désastre.")
    time.sleep(0.2)
    ecrire("Le directeur ferme le dossier sans un mot et décroche son téléphone.")
    time.sleep(0.2)
    ecrire("Deux agents de sécurité arrivent et vous raccompagnent vers la sortie.")
    time.sleep(0.2)
    ecrire("Votre badge est désactivé. Vous êtes viré du GRAND CASINO ROYAL.")
    time.sleep(4)

    effacer()
    print(r"""
   ____    _    __  __ _____    _____     _______ ____
  / ___|  / \  |  \/  | ____|  / _ \ \   / / ____|  _ \
 | |  _  / _ \ | |\/| |  _|   | | | \ \ / /|  _| | |_) |
 | |_| |/ ___ \| |  | | |___  | |_| |\ V / | |___|  _ <
  \____/_/   \_\_|  |_|_____|  \___/  \_/  |_____|_| \_\       mskn
""")
    time.sleep(3)
    return res

