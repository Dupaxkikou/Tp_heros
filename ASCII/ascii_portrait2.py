"""
ascii_portrait2 : portrait en pixel art (couleurs 24 bits), dans le même style que le GAME OVER.

Chaque caractère de IMAGE est l'indice d'une couleur de PALETTE (0 à 9, puis a à z).
Deux lignes de pixels sont dessinées dans une seule ligne du terminal avec le caractère "▀".
"""

from ASCII.ascii_gameover import RESET, bg, couleurs_disponibles, fg

PALETTE = [
    (255, 255, 255),
    (254, 255, 255),
    (255, 255, 248),
    (251, 238, 231),
    (246, 218, 205),
    (254, 206, 187),
    (253, 193, 172),
    (244, 196, 179),
    (220, 197, 188),
    (244, 182, 161),
    (242, 173, 151),
    (231, 173, 155),
    (202, 174, 165),
    (235, 160, 136),
    (216, 158, 142),
    (219, 145, 124),
    (212, 128, 100),
    (188, 152, 140),
    (178, 136, 123),
    (190, 119, 102),
    (153, 119, 108),
    (183, 96, 73),
    (159, 90, 73),
    (138, 91, 78),
    (110, 88, 81),
    (142, 68, 49),
    (93, 65, 57),
    (102, 49, 36),
    (98, 26, 19),
    (54, 38, 35),
    (34, 21, 24),
    (11, 9, 29),
    (24, 0, 0),
    (0, 0, 16),
    (0, 0, 6),
    (0, 0, 0),
]

IMAGE = [
    "0000000000000000000000000000000000000000000000000000000000000000",
    "0000000000000000000000000000000000000000000000000000000000000000",
    "0000000000000000000000000000000000000000000000000000000000000000",
    "0000000000000000000001248888hc8300000000000000000000000000000000",
    "00000000000000000004orspnuuqrrrrk8200000000000000000000000000000",
    "000000000000000000ckprqrnntoqqqrrtqqnnh8200000000000000000000000",
    "00000000000000004krstqqoqkuqqtqttqqqqturo40000000000000000000000",
    "000000000000000crstrqqokoouuututkooootuuun4200000000000000000000",
    "000000000000003sssttqtutnqtuutqonknnnkkkqttk00000000000000000000",
    "00000000000000kspnhkkoqttquwtqqkkihknnkoqqtui0000000000000000000",
    "00000000000002ppkkqqohcqtqwuutkknoqok88cooqro8000000000000000000",
    "0000000000000hmkquuuutoktquwtonnnnqtwwkcckqoqo300000000000000000",
    "0000000000008pprtqqoouwttqtuonnjinnqqqtoohknqrc00000000000000000",
    "000000000000imrtuttqtvzwtqoonmfeefjmnnkhhqkkkhc30000000000000000",
    "000000000000lmszwuwuuuuutnkmjjdfadddfjmnk8kiiic40000000000000000",
    "000000000002lmtwuuutuurnjjijffafdda99afdehcc88h80000000000000000",
    "000000000004pmzuutqqomffddfddaad9a9666da66in884c0000000000000000",
    "000000000007lrutuppmlfffddaaaaaaab96769a66bkccc81000000000000000",
    "000000000008lsutrpplgfddafa9d9add9a99996969cc88c0000000000000000",
    "000000000000frutmpmgggfdaa9bdaddd9aa9b77666ccc8c0000000000000000",
    "000000000000dlrrlllgggfaabbddafdd9aa6554555ehc8c3000000000000000",
    "0000000000006gmmgllgjjfadbbbddfda6754566655bi8ch4000000000000000",
    "0000000000004gpjgllgggfddaaaddfa643334655459hkhhc000000000000000",
    "0000000000004lpmggjggfd6a996da95333347b54545bkhcc000000000000000",
    "0000000000008pppgggfa6556654d53337hkoutmb4447ic88000000000000000",
    "0000000000008pspgfgda9965544d446kwzzzwutqne57och8000000000000000",
    "0000000000003pspddgntrttokb6d6ertuqkh84enrotkhooc300000000000000",
    "0000000000000pspaarzzzzzzzuuprthe949ih87epookcqnld50000000000000",
    "0000000000000psmdgttnic45gpriqq4mfqkzqot95887hnf5mj0000000000000",
    "0000000000000rspcqwj5iqoonprj66hmtsjnkhjb4844eh56fs2000000000000",
    "0000000000000pswhnpgqovvqzsrj54rhnmf944975e449845bs0000000000000",
    "0000000000002gsw249msnnfjrrwg64itbjd656997h4447j99l0000000000000",
    "000000000000gpsp92bjj965dppwla47pe9bffdjie5544isld90000000000000",
    "000000000000psgpd8ijf959glpsla569ieeeggb575544bspd00000000000000",
    "000000000000rslj9feflejmmrspga666imj46999975445sp900000000000000",
    "000000000000kwlj9fmppmjjlssmfaa66abs9557765555bpg600000000000000",
    "0000000000003wplddjllfdfsspmd643433rm95447565575a400000000000000",
    "0000000000000cpsgdgpld6fsrmm95424niipl9545565565d200000000000000",
    "00000000000000gsmaglg65bsruwneb7hhehhpf6555757994000000000000000",
    "000000000000004sr9gle54bmprrnnnkhcchchpa555776dd2000000000000000",
    "000000000000000mlafgf65ehppmnkkicccchcnl657776la0000000000000000",
    "0000000000000008sdggga6hirpmieee4447ccir957969c40000000000000000",
    "0000000000000000jggljb9iirnjdfjjjeffbccp9477a7000000000000000000",
    "00000000000000003lgllb7nimprsssrrrmppjhm7776a4000000000000000000",
    "00000000000000000mglle5jiswwsrrmje96aeij7776d2000000000000000000",
    "0000000000000000005glf79lpppl974777769fj9779b0000000000000000000",
    "0000000000000000000dljb4lmlplec7ce9776efb779n4000000000000000000",
    "00000000000000000003lmf4jlgjmihebb99b79bb779ot000000000000000000",
    "00000000000000000000bpjfjlfglmieeefb9799bbb6czk00000000000000000",
    "000000000000000000000gjjmmf9lpjeeeeb77beki963zz30000000000000000",
    "000000000000000000000ngfmlgelpfeee7577einib92tzv4000000000000000",
    "00000000000000000000iuggjljflmfeb9b97eiiieda2ozzz800000000000000",
    "00000000000000000008zwggmpmjjpiehcebiiiihee90ozzzzc0000000000000",
    "000000000000000000kzzudgmpppmnnkkkiiieiheee50tzzxzzh000000000000",
    "00000000000000004uzzzy4lmppppnkihhjjfeiheed20uzyxxzzuo8000000000",
    "00000000000003iuzzzzzx08prppppjd9ejjfihhef401zzxvvxyzzzzqc000000",
    "000000000004ozzzzzzzzz008srplmpg6ifjfheeei00czzxvvvvzzzzzzzk4000",
    "000000004itzzzzzzzzzzzc008spllplbhegbbedk000qzyvvvvvzyyzzzzzzuc0",
    "000003iuzzzzzzzzyzyzzzq0008rllpj7959abfn2002zzxvvvvvxxxxyzzzzzzv",
    "000iuzzzzzzzzzzzxyyzzzz40003ilpl755addm3000kzyvvvvvvxxxxxzzzzzzz",
    "3kyzzzzzzzzyyzzxxyyyzzzo000004jl5556dm80000vzxvvvvvvxyxxxyxyyyyz",
    "zzzzzzzzyyyxxzzxxyyyzzzz203300087b4im400008zzvvvvvvvvyxxxxxyxxxx",
    "zzzzzyxxxxxxxzzxxxyyyzzzk03320002qwq300000ozzxvvvvvvvzzxxxyyxxxx",
    "zzzyyyyxxxxxxzzxxxyyyzzzu0343004uzzww80000wzzxxvvvvvvzzxxyzyxxxv",
]


def ascii_portrait2() -> None:
    """Affiche le portrait (ou une phrase simple si le terminal n'a pas les couleurs)."""
    if not couleurs_disponibles():
        print("Un homme en costume bleu et lunettes vous regarde d'un air sérieux.")
    else:
        print("\033[2J\033[H", end="")
        for y in range(0, len(IMAGE), 2):
            ligne = ""
            for x in range(len(IMAGE[y])):
                haut = PALETTE[int(IMAGE[y][x], 36)]
                bas = PALETTE[int(IMAGE[y + 1][x], 36)]
                ligne += fg(haut) + bg(bas) + "▀"
            print(ligne + RESET)


if __name__ == "__main__":
    ascii_portrait2()   # pour tester l'image seule : python ASCII/ascii_portrait2.py
