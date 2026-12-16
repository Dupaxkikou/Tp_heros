from OUTILS.ecrire import ecrire, effacer
import time

def page24(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    ecrire("Ca y est, tu es devant la mafia,")
    ecrire("elle compte ton argent")
    argent : int = gameState["argent"]
    compté : int = 0
    argent_a_rendre = 500
    if "pret" in gameState["inventaire"] :
        argent_a_rendre += 100
        if "pret2" in gameState["inventaire"] :
            argent_a_rendre +=100
    if argent < 1 :
        if "pret" in gameState["inventaire"]:
            if "pret2" in gameState["inventaire"] :
                ecrire("T'AS ENCORE PERDU TOUT TON ARGENT ???")
                ecrire("Cette fois ca va mal se passer pour tout")
                res = -1
            else :
                ecrire("T'AS ENCORE PERDU TOUT TON ARGENT ???")
                ecrire("je te laisse encore une derniere chance de te refaire ")
                ecrire("je te prete 100 euros mais tu dervas me les rendre en plus des 500 en plus des 100")        
                gameState["inventaire"].append("pret2")
                gameState["argent"]+=100
                res = 14
        else:
            ecrire("T'as perdu tout ton argent ???")
            ecrire("Je vais etre gentil je vais te laisser une chance")
            ecrire("je te prete 100 euros mais tu dervas me les rendre en plus des 500")
            gameState["inventaire"].append("pret")
            gameState["argent"]+=100
            res = 14
    else :    
        while argent >= 1 :
            time.sleep(0,5)
            if argent > 99 :
                argent-= 100
                compté+=100
                print (compté)
            elif argent > 9 :
                argent-=10
                compté+=10
                print(compté)
            elif argent > 0 :
                argent-=1
                compté+=1
                print (compté)    
        if gameState["argent"] < argent_a_rendre : 
            ecrire ("T'as pas assez nullos reviens me voir quand t'auras mes tales")     
            res = 14
        else :
            ecrire("c'est bon ta dette est payée")
            gameState["argent"]-=argent_a_rendre
            res = 34

    
    
    return res