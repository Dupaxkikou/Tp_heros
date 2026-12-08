"""
ascii_portrait : portrait en pixel art (couleurs 24 bits), dans le même style que le GAME OVER.

Chaque caractère de IMAGE est l'indice d'une couleur de PALETTE (0 à 9, puis a à z).
Deux lignes de pixels sont dessinées dans une seule ligne du terminal avec le caractère "▀".
"""

from ASCII.ascii_gameover import RESET, bg, couleurs_disponibles, fg

PALETTE = [
    (255, 255, 255),
    (242, 255, 255),
    (245, 243, 236),
    (254, 219, 205),
    (255, 203, 189),
    (255, 189, 176),
    (239, 184, 172),
    (246, 168, 156),
    (230, 166, 150),
    (232, 156, 142),
    (231, 144, 129),
    (215, 153, 138),
    (185, 152, 144),
    (209, 136, 121),
    (177, 135, 124),
    (203, 119, 103),
    (182, 115, 100),
    (164, 113, 101),
    (123, 112, 111),
    (160, 93, 81),
    (118, 92, 88),
    (127, 66, 55),
    (88, 86, 90),
    (78, 73, 78),
    (77, 62, 62),
    (57, 60, 68),
    (70, 47, 45),
    (50, 48, 57),
    (42, 44, 54),
    (77, 23, 17),
    (33, 27, 31),
    (17, 18, 23),
    (8, 4, 6),
    (0, 4, 11),
    (0, 0, 2),
    (0, 0, 0),
]

IMAGE = [
    "zzzzzzzzzzzzzzzzzzzzzzzzsmmquomcmvzvrnkccozzzzzzzzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzzzzzvieikkkiieeiiiiprnmimzzzzzzzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzzzvmeiioiceimecciniiiounimvzzzzzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzzuocemmeccc626ccccprqmpvoiknzzzzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzummeqiqurrioroomomiekmomoiminzzzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzunieumpusnnrsrspmrqomnonmomoskozzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzpvoirniimiinnmnniiioinmosokksomiqzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzssuqieenoniimiiipuneirooouwqkoroikwzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzunppkcnuvsquvupmiimnprrrrrnwsmmusniwzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzunpvnnuvwwuuvnmiinoonmmpsuvrnmmknpskuzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzyrvzsrupvxvsusspoonnnpmnnswvrnkimmnmkuzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzvwwuuwsvvwxvuuvsusnmnmmpxyyywwprqknrkmzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzpwvwzuvqlqwzxuvvvuvxxuvxzwwwtturvkinpiuzzzzzzzzzzzzz",
    "zzzzzzzzzzzvmuwwuold58gtwwvuwyzzwttllljjgfltwumomkszzzzzzzzzzzzz",
    "zzzzzzzzzzzpnszukhb43237ggfadfgh8434557aa9dlupuononzzzzzzzzzzzzz",
    "zzzzzzzzzzzrsnwlg884322334322222222234577aajsswuoinzzzzzzzzzzzzz",
    "zzzzzzzzzzzupmvj9995434344433333334455777afksrvuqmkzzzzzzzzzzzzz",
    "zzzzzzzzzzzumiuk969a9775454455455455a9899ajlwuuupuivzzzzzzzzzzzz",
    "zzzzzzzzzzzummsqd7add9877775565667979999ddglzyvvqsirzzzzzzzzzzzz",
    "zzzzzzzzzzzsmpxuf79ffd97775555555455589addglzzyyurnnzzzzzzzzzzzz",
    "zzzzzzzzzzzrmsywhadfb86555556654544469ddffjlzzzzwunmzzzzzzzzzzzz",
    "zzzzzzzzzzzuiuzwjdabb8543344554433559dddddgjwzzzywwmzzzzzzzzzzzz",
    "zzzzzzzzzzzwirzzkdddb7543333454345779757aaffjzzzzywhuzzzzzzzzzzz",
    "zzzzzzzzzzzznszzjfdbbb99975454758868644345afflzzzzh29zzzzzzzzzzz",
    "zzzzzzzzzzzzqvzzgd975888888654d796643464558daauzzl39azzzzzzzzzzz",
    "zzzzzzzzzzzzqxzub85355346866d4gbb8eooqkjjheb9alzzj79dzzzzzzzzzzz",
    "zzzzzzzzzzzkbwzka77hjkkkkhddg7jjqvwwulhhktle89gzzq73czzzzzzzzzzz",
    "zzzzzzzzzzzwavze8dltqquwwtlgb6bjtllllihjgjhe87dzzl23ezzzzzzzzzzz",
    "zzzzzzzzzzzzllze6kqhb8hlllth333dtttoiwvqtlgbd5dwzd45izzzzzzzzzzz",
    "zzzzzzzzzzzzidze6hcfqrzxwttl203fjejedb68bdgd79gwulf7lzzzzzzzzzzz",
    "zzzzzzzzzzzzq3ue8glttjkijjjj225fdbba77dd889757gvq993ozzzzzzzzzzz",
    "zzzzzzzzzzzzu5qi6dgcdddffdhb227da8bf979aa94556jto492ozzzzzzzzzzz",
    "zzzzzzzzzzzzw5tk8bb647798bed339ff75bffa7753458htl3f2qzzzzzzzzzzz",
    "zzzzzzzzzzzzz3lk5544465779fd33affa75997755559ahth423uzzzzzzzzzzz",
    "zzzzzzzzzzzzzc8o543347755bfd329ff944555577769djwe703zzzzzzzzzzzz",
    "zzzzzzzzzzzzzw3k5333575334bb325fgb6433455576bbluc20czzzzzzzzzzzz",
    "zzzzzzzzzzzzzzic654443344de4324dfbgl9444579bdblvb32izzzzzzzzzzzz",
    "zzzzzzzzzzzzzzm6d7544457fl65334a977ltg797bdghbhl602ozzzzzzzzzzzz",
    "zzzzzzzzzzzzzzo3g888779fth46434aa7a8jtlfdgjlljggd36zzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzw36dhg99glldbd988jjjj6djtthghlhgefhtwzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzq8flcbflljdlojhjovqh88bjqqdbhbdgddzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzqbhbgltjfbhttqoqlhc88behqj8h8dhddzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzw8dbjtkhdbchloolhc88behehj8gbfjagzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzz88dflhecbbehhehgddfjltkeg6hfgjfjzzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzh6b8jjllhggjgffjltttqgbe68h9jjj3uzzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzq8b7bedjttttttlljdbda7665ghblll02vzzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzd896db8db75575579dfa78ebkggllj00puzzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzq9d8bb8bdggghhjhjhf98behlglll600nuuzzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzzobedbbdgjlllklljgfd8delljttl000uwsrzzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzzzkeed8dggjjlljgfgfbbdhojltt2001zysnpzzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzzzzhee89ddb875557987agkljtt6000czyurnnzzzzzzzz",
    "zzzzzzzzzzzzzzzzzzzzzwheb776688886675adlqott60000szyuspmnzzzzzzz",
    "zzzzzzzzzzzzzzzzzzzzzzzohb8bbb88b89dbfjuutt300002zzwusppnmsuzzzz",
    "zzzzzzzzzzzzzzzzzzzzzzzsjjedddddbfggjjqutl100000izzvsrrrpnnpnryz",
    "zzzzzzzzzzzzzzzzzzzzzzzcblkjhjgghjjlqtttc0010000yzxurrrrpppppmms",
    "zzzzzzzzzzzzzzzzzzzzzzz1bglooooonooqttj10111000izxvsprsrrpsrppnn",
    "zzzzzzzzzzzzzzzzzzzzzzz0hfghkoqqqtttt6111111000xyvuspprrrpsssrpp",
    "zzzzzzzzzzzzzzzzzzzzyvu0kgghhjlllttk1111111000czvusrprprrrssssrr",
    "zzzzzzzzzzzzzzzzzysnnux0ctggjjjlttc11111111000vzvssrpprppsussssr",
    "zzzzzzzzzzzzzzzunimpsxv00klgjlllt611111111000czyvsrsrrrrrrusssrr",
    "zzzzzzzzzzzzzummnppruys000cgglll2011111111000uzvuspppprsvzussrsr",
    "zzzzzzzzzzzunmnppsssvzp00006fjg00011111110003zyusssprpvzwsssssrr",
    "zzzzzzzzzumnnprrssssxzp002i21031000111111000mzvussrsuzyusrsrsrsr",
    "zzzzzzzummnpprrsrsssxzm02wzxyxzzi00011111000yzvssrrsuusrssrsssrr",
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
                haut = PALETTE[int(IMAGE[y][x], 36)]
                bas = PALETTE[int(IMAGE[y + 1][x], 36)]
                ligne += fg(haut) + bg(bas) + "▀"
            print(ligne + RESET)


if __name__ == "__main__":
    ascii_portrait()   # pour tester l'image seule : python ASCII/ascii_portrait.py
