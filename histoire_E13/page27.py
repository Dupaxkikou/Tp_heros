from OUTILS.ecrire import ecrire, effacer
from random import randint
import time

def page27(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    jour : int = 1
    agent_volé : int = 0
    effacer()
    print("                  ")
    ecrire("t'es un mec comme ca en fait")
    ecrire("(En vrai t'as bien choisi )")
    ecrire("Mais bon te fais pas cramer sinon c'est GAME OVERRRRRRRR")
    ecrire("Donc max 200 euros au total")
    while agent_volé < 200 or vole == 2 :
        print("                  ")
        print(f"=== Jour {jour} ===")        
        print(f"Tu as volé {agent_volé} euros jusqu'à présent")
        print(f"Tu as {gameState['argent']} euros sur toi")
        jour += 1
        if jour == 1 :
            print("veut tu encore voler de l'argent ?")
        else :
            print("Veux tu voler de l'argent ?")
        print("1 - Oui  2 - Non")
        vole: int = int(input("> "))
        if vole == 1 :
            caisse: int = randint(20, 100)
            ecrire(f"Il y a {caisse} euros dans la caisse")
            print("Combien d'argent veux-tu voler ?")
            choix: int = int(input("> "))
            if choix > caisse :
                ecrire("Tu ne peux pas voler plus que ce qu'il y a dans la caisse !")
                choix = 0
            agent_volé += choix
            gameState['argent'] += int(agent_volé)
        res = 31

    if agent_volé > 200 :
        ecrire("Tu as volé trop d'argent et tu t'es fait cramer !")
        ecrire("GAME OVER")
        time.sleep(2)
        res = -1
    return res
