import time

from ASCII.ascii_police import ascii_police


def page12(gameState: dict) -> int:
    res: int = -1                     # GAME OVER

    print("Une sirène de police retentit !")
    print("\a", end="", flush=True)
    ascii_police(gameState["nom"])
    time.sleep(3)                     # on laisse l'image à l'écran 3 secondes
    return res
