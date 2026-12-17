from OUTILS.ecrire import ecrire, effacer
import time

def page19(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    code : int = 0
    essai : int = 3

    effacer()

    print("                  ")
    ecrire("Vous faites votre premier jour de travail en tant que croupier au casino.")
    ecrire("Vous vous installez à la table de lancer de dés et vous commencez à travailler.")
    ecrire("Votre journée se termine enfin et votre chef vous a dit que vous deviez déposer les jetons dans la salle du personnel.")
    ecrire("Vous vous dirigez vers la salle du personnel ")
    print("                  ")
    ecrire("Vous arrivez dans la salle du personnel et vous déposez les jetons.")
    
    if "code coffre" in gameState["inventaire"]:
        ecrire("Avant de partir vous remarquez un gros coffre fort dans la salle du personnel.")
        ecrire("Vous vous souvenez d'un code que vous avez vu tout à l'heure")
        ecrire("Essayez de l'ouvrir !!")

        while code != "1911" and essai != 0:
            code = input("Entrez le code du coffre : ")
            if code == "1911":
                ecrire("Le coffre s'ouvre et vous trouvez une mallette mystérieuse, vous la prenez.")
                gameState["inventaire"].append("malette de jetons")
            else:
                essai -= 1
                ecrire("Le code est incorrect. Veuillez réessayer.")
                ecrire(f"Il vous reste {essai} essai(s).")
     
    ecrire("Vous finissez votre journée de travail et vous rentrez chez vous.")
    input("Appuyez sur entrée pour continuer...")
    res = 23

    return res