import time

from ASCII.ascii_police import ascii_police


def page12(gameState: dict) -> int:
    res: int = -1                     # GAME OVER

    print("                  ")
    print("Vous poussez la porte et vous vous retrouvez dehors, dans la rue déserte.")
    time.sleep(2)
    print("Vous respirez enfin... quand une sirène retentit au loin !")
    print("\a", end="", flush=True)
    time.sleep(2)
    print("Des gyrophares rouges et bleus illuminent la rue. Une voiture de police freine devant vous.")
    time.sleep(2)

    ascii_police(gameState["nom"])
    time.sleep(3)                     # on laisse l'image à l'écran 3 secondes

    print("Les policiers vous passent les menottes : vous êtes arrêté, " + gameState["nom"] + " !")
    time.sleep(2)
    return res
