from OUTILS.ecrire import ecrire, effacer

def page27(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    jour : int = 1
    agent_volé : int = 0
    effacer()
    print("                  ")
    ecrire("t'es un mec comme ca en fait")
    ecrire("(En vrai t'as bien choisi )")
    ecrire("Mais bon te fais pas cramer sinon c'est GAME OVERRRRRRRR")
    ecrire("Donc max 300 euros au total")
    while agent_volé < 300 or choix == 2 :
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
        vole: int = input("> ")
        if vole == 1 :
            print("Combien d'argent veux-tu voler ?")
            choix: int = input("> ")
            argent_volé += choix
            gameState['argent'] += int(argent_volé)
    return res
