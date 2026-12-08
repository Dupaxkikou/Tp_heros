"""
ascii_portrait : portrait en pixel art (couleurs 24 bits), dans le même style que le GAME OVER.

Chaque caractère de IMAGE est l'indice d'une couleur de PALETTE (0 à 9, puis a à v).
Deux lignes de pixels sont dessinées dans une seule ligne du terminal avec le caractère "▀".
"""

from ASCII.ascii_gameover import RESET, bg, couleurs_disponibles, fg

PALETTE = [
    (254, 253, 241),
    (253, 238, 209),
    (255, 228, 194),
    (254, 221, 187),
    (255, 214, 182),
    (255, 202, 169),
    (245, 202, 172),
    (250, 189, 157),
    (246, 183, 153),
    (243, 170, 141),
    (229, 169, 140),
    (197, 164, 141),
    (224, 151, 121),
    (223, 140, 115),
    (203, 143, 116),
    (183, 141, 116),
    (186, 124, 98),
    (172, 103, 83),
    (128, 123, 112),
    (113, 99, 87),
    (117, 81, 67),
    (77, 76, 71),
    (87, 60, 51),
    (54, 56, 55),
    (67, 46, 40),
    (65, 31, 25),
    (37, 38, 38),
    (31, 27, 25),
    (20, 15, 14),
    (5, 5, 5),
    (0, 3, 3),
    (0, 0, 0),
]

IMAGE = [
    "vvvvvvvvvvvvvvvvvvvvvvvvvniijmjnqjjljiiifbitvvvvvvvvvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvvvvvvvvvtljjlnjibblrronlljibqvvvvvvvvvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvvvvvvvvqbjijjliiiibillinliilinvvvvvvvvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvvvvvtqliiijjifimjjjkf6bijlojjfnvvvvvvvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvvvvsnifijnj6bbbbbb36flqnllltsjijqvvvvvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvvvslqbinibijlbbbbijjj6bjijijnqioilvvvvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvvtjliiqblrqlnjnqliijjllikjlljjljniovvvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvsqjjfqjlnqnjjnnljqniqomjjnlljojorrjovvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvqnsjiqniijiblnjijliiijlilljqllijlolljqvvvvvvvvvvvv",
    "vvvvvvvvvvvvvrnrnnmibjlnlibiijijqljbinjjolssojllojjltvvvvvvvvvvv",
    "vvvvvvvvvvvvtnlnqjbjnqrllqsrjlljjojjjlnqnljtojjslnjitvvvvvvvvvvv",
    "vvvvvvvvvvvtnjnqliqqrrnlrnjjnljiiijlqqqlormnlljlnnqirvvvvvvvvvvv",
    "vvvvvvvvvvvlnsrllrlqrqrnqrsniilljlnlillqrrljliljllllqvvvvvvvvvvv",
    "vvvvvvvvvvrrtulosinqqqnrqlllmlljlllilnlrsqnlililjnlipvvvvvvvvvvv",
    "vvvvvvvvvvrvsnrsnqsrrrqnlnnnqnjjlliilqstrprtolqminqjiuvvvvvvvvvv",
    "vvvvvvvvvsnsrstrnphkmosqqqqnnnqrsnqtssrprrkpplqlillqilvvvvvvvvvv",
    "vvvvvvvvvnnrsronkhc58ekprpopqrqsppppkkhhhhgdhmrsjjmljovvvvvvvvvv",
    "vvvvvvvvvllqtsjkga72127dhegcghhkh8433778cdc9dkolrllloivvvvvvvvvv",
    "vvvvvvvvulqltoehb842111242210000010112278c9ccholqqqlllvvvvvvvvvv",
    "vvvvvvvvvnllrmeae84312222321221222213347897dghlnqrqlilsvvvvvvvvv",
    "vvvvvvvvvrijsjc8887535433232332242244785799dghrlnrqqnjqvvvvvvvvv",
    "vvvvvvvvvnijnkg89ac85453452333224425489888cchkpsosqlrilvvvvvvvvv",
    "vvvvvvvvvqjlnsg999c9885757444444345755797cdcgkrtqsroqmjvvvvvvvvv",
    "vvvvvvvvvllnrsga8acd9755442433233213345779cdgkrttrtqnnivvvvvvvvv",
    "vvvvvvvvvjlqsthccdc874434432452243221378cdddhhpvtstrrnivvvvvvvvv",
    "vvvvvvvvvllrstkgca99743211223312111447c9c9ccghpvususrtisvvvvvvvv",
    "vvvvvvvvvnjnttkeaca95221111122311225479779dcdghrutssssorvvvvvvvv",
    "vvvvvvvvvrlntvkgeda9977553224174357778443477dgghstsssr82qvvvvvvv",
    "vvvvvvvvvrlquvkecc88a9a9985431847955731244559gddkvrusb6hmvvvvvvv",
    "vvvvvvvvvtrruthea9637667677571c77742438a86778ccgdssti2hhlvvvvvvv",
    "vvvvvvvvvmosvsce733872227546e2ec9bbhporokkkhgaad9otrjeg8ovvvvvvv",
    "vvvvvvvvvbfsvmae7chhkkmkhfacg5ehgoprpmibaefmkf8c9ktsmc36rvvvvvvv",
    "vvvvvvvvvoesui8egmommppppohca77ehmgdgiibifdgeea89gvsk325vvvvvvvv",
    "vvvvvvvvvvhmti6fmmf666bgggma1323hpkpkbqvrmmhcaea5htra4c3vvvvvvvv",
    "vvvvvvvvvvfgti6gh89hkvqtommj1117gkfhgge847cggea7egsomgdbvvvvvvvv",
    "vvvvvvvvvvi4si6ebgppfjljhkgh111cca6aa856cc859895agsjgh9bvvvvvvvv",
    "vvvvvvvvvvl3kj6ggkhgedceeefb0239c9adc889988c5776cgrk3d4bvvvvvvvv",
    "vvvvvvvvvvn7mj7ce84689cc9ae80149c857dd9799953454cgpj1h6bvvvvvvvv",
    "vvvvvvvvvvo4kl78aa44858788c9114dcc754cc987422479agmf1k1fvvvvvvvv",
    "vvvvvvvvvvu1hn453433445559c9214dcdc74777873474899hpaa17ivvvvvvvv",
    "vvvvvvvvvvvf8o734113785478ca114d997225555575558achp6g02mvvvvvvvv",
    "vvvvvvvvvvvr1ja31127752112891029d9732124454455a6eho8010tvvvvvvvv",
    "vvvvvvvvvvvvjbf34342232129a23109daagg422335888caghpa736vvvvvvvvv",
    "vvvvvvvvvvvvn1j855343245dg821118d575kk9457588abachk625bvvvvvvvvv",
    "vvvvvvvvvvvvn1ka7454578dk6663228d559fgmd99aceghgeega01jvvvvvvvvv",
    "vvvvvvvvvvvvs0fbaac789ckk4687229d87d28hmheegghhegegh9gvvvvvvvvvv",
    "vvvvvvvvvvvvvb2fhhe99dhkeaecad9ghhmh6achmkcaeggafecgvvvvvvvvvvvv",
    "vvvvvvvvvvvvvsgakh8achkgdekmggegmohbaa8chkk9afb8ghafvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvbffaehmggaagkmmkkkhbbabaeeeme7gbaghcfvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvfegcgphfeebeghkkkheba8aafeahh7gaaghcfvvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvjaeeemebbaabfgghhheba8cghkfff4hedhggivvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvmabeahffgecccdc888dhhkppkhag87haakehbuvvvvvvvvvvv",
    "vvvvvvvvvvvvvvvtaae7gghkmmkkkmmkpppkjgc95aa4ch6ekhk0isvvvvvvvvvv",
    "vvvvvvvvvvvvvvvvicf96fa8dhhhghggd81259c95a85gg9hghh00qnvvvvvvvvv",
    "vvvvvvvvvvvvvvvvraee8bc89c97746448cdgdc89abakfckhhb00jnqvvvvvvvv",
    "vvvvvvvvvvvvvvvvvkafeceaacfghhhhkhhhfea98cbfkchhhk000iqlrvvvvvvv",
    "vvvvvvvvvvvvvvvvvvjegfeaaeehhkhhghhggcca9eckhekkhb000lqqlrvvvvvv",
    "vvvvvvvvvvvvvvvvvvufggfaaeeeghhhhgeceeccaefkggkhj0000tqqnlqvvvvv",
    "vvvvvvvvvvvvvvvvvvvsegfb8ccdca874459aa88cehhbkkk0000btrqnnlnvvvv",
    "vvvvvvvvvvvvvvvvvvvvqeffa8a8688a7988758aehkgkkk00000lsqqqnnlqvvv",
    "vvvvvvvvvvvvvvvvvvvvvrffb8aaaaaaa878a8cchkkkmk000000uqqqqnnnllru",
    "vvvvvvvvvvvvvvvvvvvvvvtkicaacc88accdecegklkmf000000isrrqnnnnnlnl",
    "vvvvvvvvvvvvvvvvvvvvvvtbkhefeeegcdegehgkjkkb0000000qqqrnnnnnnlnn",
    "vvvvvvvvvvvvvvvvvvvvvvj6gkhhhhghghkhkkkkkf00000000btqqqnnnnnnnnn",
]


def ascii_portrait() -> None:
    """Affiche le portrait (ou une phrase simple si le terminal n'a pas les couleurs)."""
    if not couleurs_disponibles():
        print("Un homme en costume sombre vous regarde avec un petit sourire.")
    else:
        print("\033[2J\033[H", end="")
        for y in range(0, len(IMAGE), 2):
            ligne = ""
            for x in range(len(IMAGE[y])):
                haut = PALETTE[int(IMAGE[y][x], 32)]
                bas = PALETTE[int(IMAGE[y + 1][x], 32)]
                ligne += fg(haut) + bg(bas) + "▀"
            print(ligne + RESET)


if __name__ == "__main__":
    ascii_portrait()   # pour tester l'image seule : python ASCII/ascii_portrait.py
