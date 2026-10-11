exec(open("l9022.py").read().split("ITEMS=[")[0])
def NL(path,author,year,q,lang,fr,tones,ctx=""):
    u=f"https://www.nobelprize.org/prizes/literature/{path}/"
    return dict(url=u,stitle=f"{author} — Conférence Nobel de littérature {year}, version originale (NobelPrize.org)",rights="Conférence du lauréat ; © The Nobel Foundation. Extrait court ; revue juridique requise.",prot=True,
      lang=lang,q=q,author=author,work=f"Conférence Nobel de littérature {year}",year=year,medium="discours",cats=["LITTERATURE","DISCOURS"],tones=tones,fr=fr,ctx=ctx,
      level="transcription officielle en ligne (Fondation Nobel), version en langue originale",grade="A",ref=u,
      unc=(["Traduction française de travail Grok Bot 2 ; une traduction française publiée par la Fondation Nobel existe peut-être et n’a pas été reprise."] if fr else []))
SA_="1998/saramago/25345-jose-saramago-nobel-lecture-1998"; VL="2010/vargas_llosa/25185-mario-vargas-llosa-discurso-nobel"; MO="2014/modiano/25249-conference-nobel"
ER="2022/ernaux/201000-nobel-lecture-french"; GM="1982/marquez/25603-gabriel-garcia-marquez-nobel-lecture-spanish"; PA="2006/pamuk/25307-orhan-pamuk-nobel-konusmasi"
HA="2019/handke/105007-peter-handke-lecture-german"; JE="2004/jelinek/25215-elfriede-jelinek-nobelvorlesung"; GR="1999/grass/199760-nobel-lecture-german"
ITEMS=[
NL(SA_,"José Saramago",1998,"Os nomes dos vivos e os nomes dos mortos.","pt","Les noms des vivants et les noms des morts.",["SOLEMN"],ctx="À propos de son roman « Tous les noms »."),
NL(SA_,"José Saramago",1998,"Não escritos, todos os nossos nomes estão lá.","pt","Non écrits, tous nos noms sont là.",["REFLECTIVE"]),
NL(VL,"Mario Vargas Llosa",2010,"Igual que escribir, leer es protestar contra las insuficiencias de la vida.","es","Comme écrire, lire, c’est protester contre les insuffisances de la vie.",["REFLECTIVE"]),
NL(VL,"Mario Vargas Llosa",2010,"La literatura dejó de ser un juego.","es","La littérature cessa d’être un jeu.",["SOLEMN"]),
NL(MO,"Patrick Modiano",2014,"Curieuse activité solitaire que celle d’écrire.","fr",None,["REFLECTIVE"]),
NL(MO,"Patrick Modiano",2014,"Oui, le lecteur en sait plus long sur un livre que son auteur lui-même.","fr",None,["WRY"]),
NL(ER,"Annie Ernaux",2022,"J’écrirai pour venger ma race.","fr",None,["SOLEMN"],ctx="Phrase de son journal de jeunesse qu’elle cite et commente."),
NL(ER,"Annie Ernaux",2022,"Quand l’indicible vient au jour, c’est politique.","fr",None,["SOLEMN"]),
NL(ER,"Annie Ernaux",2022,"Aucun choix d’écriture ne va de soi.","fr",None,["REFLECTIVE"]),
NL(GM,"Gabriel García Márquez",1982,"Sin embargo, frente a la opresión, el saqueo y el abandono, nuestra respuesta es la vida.","es","Pourtant, face à l’oppression, au pillage et à l’abandon, notre réponse est la vie.",["SOLEMN"],ctx="Conférence « La soledad de América Latina »."),
NL(GM,"Gabriel García Márquez",1982,"Este es, amigos, el nudo de nuestra soledad.","es","Voilà, mes amis, le nœud de notre solitude.",["SOLEMN"]),
NL(PA,"Orhan Pamuk",2006,"Hayat, dünya, her şey inanılmayacak kadar güzel ve şaşırtıcı olduğu için yazıyorum.","tr","J’écris parce que la vie, le monde, tout est incroyablement beau et surprenant.",["TENDER"],ctx="Conférence « La valise de mon père »."),
NL(PA,"Orhan Pamuk",2006,"Benim yazdığım gibi kitaplar yazılsın da okuyayım diye yazıyorum.","tr","J’écris pour que s’écrivent des livres comme ceux que j’écris, et que je puisse les lire.",["WRY"]),
NL(HA,"Peter Handke",2019,"Dich liebend, erwache ich zu mir.","de","En t’aimant, je m’éveille à moi-même.",["TENDER"]),
NL(HA,"Peter Handke",2019,"Was von weitem der drohende Kopf des Todes war, entfaltet sich beim Näherkommen als Kinderspiel.","de","Ce qui, de loin, était la tête menaçante de la mort se déploie, à l’approche, en jeu d’enfant.",["REFLECTIVE"]),
NL(JE,"Elfriede Jelinek",2004,"Man achtet mich vielleicht schon, aber meiner achtet man nicht.","de","On me respecte peut-être, mais on ne fait pas attention à moi.",["IRONIC"],ctx="Conférence « Im Abseits » (Hors jeu), lue en vidéo."),
NL(JE,"Elfriede Jelinek",2004,"Die Welt schaut schon auf uns, nur keine Sorge.","de","Le monde nous regarde déjà, ne vous inquiétez pas.",["IRONIC"]),
NL(GR,"Günter Grass",1999,"Diese Anmaßung, diese Verstiegenheit, gehört zur Literatur.","de","Cette présomption, cette extravagance, appartient à la littérature.",["WRY"]),
NL(GR,"Günter Grass",1999,"Weltweit sind Flüchtlingsströme unterwegs; Hunger begleitet sie.","de","Partout dans le monde, des flots de réfugiés sont en route ; la faim les accompagne.",["SOLEMN"]),
B("Fiducia, diffidenza","Fidàs le bé e no fidas l’è mèi","Fidarsi è bene, il non fidarsi è meglio","Se fier, c’est bien ; ne pas se fier, c’est mieux.",["CYNICAL"]),
B("Fiducia, diffidenza","Pensa bé per no pecà, pensa mal per no sbaglià","Pensa bene per non peccare, pensa male per non sbagliare","Pense bien pour ne pas pécher, pense mal pour ne pas te tromper.",["CYNICAL"]),
B("Guadagno, mercedi","Gna i cà i ména la cua per ol negót","Nemmeno i cani dimenano la coda per nulla","Même les chiens ne remuent pas la queue pour rien.",["CYNICAL","FUNNY"]),
B("Guadagno, mercedi","Chi gh’à i us e chi gh’à i nus","Chi ha le voci e chi ha le noci","L’un a les voix, l’autre a les noix.",["IRONIC"]),
B("Gioventù, vecchiezza","Al mör piò agnei a Pasqua che pégore ’n töt l’an","Muoiono più agnelli a Pasqua che pecore in tutto l’anno","Il meurt plus d’agneaux à Pâques que de brebis dans toute l’année.",["DARK"]),
B("Gioventù, vecchiezza","Caàl pissenì al par semper poledrì","Cavallo piccolino pare sempre polledrino","Petit cheval a toujours l’air d’un poulain.",["FUNNY"]),
B("Libertà, servitù","L’ è mèi osèl de bosc che osèl de gabia","—","Mieux vaut oiseau des bois qu’oiseau de cage.",["TENDER"]),
B("Libertà, servitù","Polenta e öna spiga d’ai, ma la sò libertà","Polenta ed uno spicchio d’aglio, ma la libertà","Polenta et une gousse d’ail, mais la liberté.",["TENDER"]),
]
for it in ITEMS:
    if "« — »" in it.get("ctx",""): it["ctx"]="Pas de glose italienne immédiatement associée dans la transcription."
