from OUTILS.ecrire import ecrire, effacer


def page38(gameState: dict) -> int:
    res: int = -2                     # par défaut : cas non prévu

    effacer()
    ecrire("                  ")
    ecrire("C'est con, tu t'en es peut-être pas encore rendu compte, dommage mskn")
    ecrire("À force de refuser, vous êtes resté honnête toute votre vie derrière cette caisse.")
    ecrire("Les années ont passé, la retraite est arrivée, et le casino a fermé sans vous dire merci.")
    ecrire("Vous n'avez jamais rien volé, jamais rien gagné, et personne ne se souviendra de vous.")
    print()
    ecrire("FIN SECRÈTE : L'HONNÊTE HOMME")
    input("Appuyez sur Entrée pour terminer... ")
    res = -1

    return res
