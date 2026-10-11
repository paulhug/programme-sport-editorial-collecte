import json
def V(country,ol,quotes): return dict(work=f"Proverbe {country}",year=None,medium="proverbe",olang=ol,kind="proverb",cats=["PROVERBE",country.upper()],protected=False,quotes=quotes,
  unc=["Proverbe de tradition orale : ni auteur, ni date d’origine ; la page Wikiquote renvoie à un recueil secondaire non consulté."])
def q(t,fr,tones,ref,ctx=None,**k):
    d=dict(q=t,who=None,fr=fr,tones=tones,ref=ref,**k)
    d["ctx"]=ctx or "Proverbe ; sens d’après la traduction anglaise donnée par la page."
    return d
P={}
P["en__Japanese proverbs"]=V("japonais","ja",[q("角を矯めて牛を殺す","Tuer le bœuf en voulant redresser ses cornes.",["REFLECTIVE"],"池田彌三郎, Donald Keene, 常名鉾二郎 (1982), 日英故事ことわざ辞典, p. 56"),
 q("良薬口に苦し","Le bon remède est amer à la bouche.",["REFLECTIVE"],"Maynard (1993), Listen and Learn: 101 Japanese Idioms, p. 123")])
P["en__Russian proverbs"]=V("russe","ru",[q("Алты́нного во́ра ве́шают, а полти́нного че́ствуют.","On pend le voleur d’un altyn, on honore celui d’un demi-rouble.",["CYNICAL"],"Даль, Филиппов (2010), 1000 русских пословиц и поговорок, p. 107",unc=["Les accents toniques sont ceux de la page, pas de l’orthographe courante."]),
 q("Ах, судья, судья: четыре полы, восемь карманов.","Ah, juge, juge : quatre pans de manteau, huit poches.",["CYNICAL","FUNNY"],"page Wikiquote, sans référence propre sur la ligne",unc=["Aucune référence bibliographique propre à ce proverbe sur la page."])])
P["en__Spanish proverbs"]=V("espagnol","es",[q("A cada necio agrada su porrada.","Chaque sot se plaît à sa sottise.",["IRONIC"],"Strauss (1994), Dictionary of European Proverbs, n° 147, p. 139"),
 q("A canas honradas no hay puertas cerradas.","Aux cheveux blancs honorables, aucune porte n’est fermée.",["TENDER"],"Mawr (1885), Analogous Proverbs in Ten Languages, p. 35")])
P["en__Italian proverbs"]=V("italien","it",[q("A chi un segreto? Ad un bugiardo o un muto: questi non parla, e quei non è creduto.","À qui confier un secret ? À un menteur ou à un muet : l’un ne parle pas, l’autre n’est pas cru.",["WITTY"],"Classical and Foreign Quotations (1904), n° 16"),
 q("A padre guadagnatore figlio spenditore.","À père qui gagne, fils qui dépense.",["WRY"],"page Wikiquote, référence non alignée avec certitude",unc=["Référence bibliographique non alignée avec certitude sur la page."])])
P["en__Arabic proverbs"]=V("arabe","ar",[q("كل ساقط له لاقط","Tout ce qui tombe trouve quelqu’un pour le ramasser.",["WRY"],"محمد علي حسن (2011), الامثال الشعبية"),
 q("الوقت كالسيف إن لم تقطعه قطعك","Le temps est comme une épée : si tu ne le tranches pas, il te tranche.",["REFLECTIVE"],"Manṣūr (1987), Mudhakkirāt kāìn maḥmūm")])
P["en__German proverbs"]=V("allemand","de",[q("Am vielen Lachen erkennt man den Narren.","C’est à son rire incessant qu’on reconnaît le fou.",["DRY"],"Strauss (1994), Concise Dictionary of European Proverbs, n° 137, p. 102"),
 q("Alte Füchse gehen schwer in die Falle.","Les vieux renards tombent difficilement dans le piège.",["WRY"],"Strauss (1998), Dictionary of European Proverbs, p. 42")])
P["en__Chinese proverbs"]=V("chinois","zh",[q("小洞不补，大洞吃苦","Petit trou non réparé, grand trou qui fait souffrir.",["REFLECTIVE"],"郭唯真, 魏梅芗, 练习四年级, Pelangi, p. 52"),
 q("宝剑锋从磨砺出，梅花香自苦寒来","Le tranchant de l’épée naît de l’aiguisage ; le parfum de la fleur de prunier naît du froid amer.",["REFLECTIVE"],"page Wikiquote (« The Olympic Spirit »)",unc=["Référence peu précise sur la page."])])
P["en__Yiddish proverbs"]=V("yiddish","yi",[q("אױף אײן שלאָג פֿאַלט קײן בױם ניט אום","Un arbre ne tombe pas d’un seul coup.",["REFLECTIVE"],"Bernstein (1988), Jüdische Sprichwörter und Redensarten, p. 279"),
 q("אַחרי מות קדושים","Après la mort, tous saints.",["IRONIC"],"Bernstein (1988), Jüdische Sprichwörter und Redensarten, p. 10",ctx="Reprend le titre hébreu de deux sections de la Torah ; usage souvent ironique selon la page.")])
P["en__Korean proverbs"]=V("coréen","ko",[q("고래 싸움에 새우등 터진다","Quand les baleines se battent, les crevettes ont le dos brisé.",["DARK","WRY"],"page Wikiquote",unc=["Référence secondaire de la page non identifiée avec certitude pour cette ligne."]),
 q("빈 수레가 요란하다","La charrette vide fait le plus de bruit.",["IRONIC"],"Choe, Torchia (2007), Looking for a Mr. Kim in Seoul, p. 232")])
P["en__Turkish proverbs"]=V("turc","tr",[q("Bilmemek değil, öğrenmemek ayıptır.","Ce n’est pas d’ignorer qui est honteux, c’est de ne pas apprendre.",["REFLECTIVE"],"Aksoy (1993), Atasözleri ve Deyimler Sözlüğü, p. 87"),
 q("Babası oğluna bir bağ bağışlamış, oğul babaya bir salkım üzüm vermemiş.","Le père a donné une vigne à son fils ; le fils n’a pas donné une grappe de raisin à son père.",["CYNICAL"],"Sakaoğlu (2003), 101 Türk efsanesi, p. 200")])
P["en__Irish proverbs"]=V("irlandais","ga",[q("Casar na daoiní ar a chéile, ach ní chastar na cnuic.","Les gens se rencontrent, mais les collines jamais.",["TENDER"],"Paczolay (1997), European Proverbs in 55 languages, p. 213"),
 q("Is trian de'n obair tús a chur.","Commencer, c’est le tiers du travail.",["REFLECTIVE"],"Paczolay (1997), European Proverbs in 55 languages, p. 228")])
P["en__Polish proverbs"]=V("polonais","pl",[q("Anielskie usta, a szatańskie serce.","Bouche d’ange et cœur de Satan.",["CYNICAL"],"Strauss (1998), Concise Dictionary of European Proverbs, p. 108"),
 q("Biada bez dzieci, biada i z dziećmi.","Malheur sans enfants, malheur aussi avec des enfants.",["WRY","FUNNY"],"Strauss (1994), Dictionary of European Proverbs, vol. 2, p. 654")])
P["en__Portuguese proverbs"]=V("portugais","pt",[q("A experiência é mãe da ciência.","L’expérience est la mère de la science.",["REFLECTIVE"],"Strauss (1994), Dictionary of European Proverbs, vol. 2, p. 808"),
 q("A fome é o melhor tempero.","La faim est le meilleur assaisonnement.",["WRY"],"page Wikiquote, sans référence propre sur la ligne",unc=["Aucune référence propre à la ligne."])])
P["en__Greek proverbs"]=V("grec","el",[q("Είπε ο γάιδαρος τον πετεινό κεφάλα.","L’âne a traité le coq de grosse tête.",["FUNNY","IRONIC"],"Aravantinos (1863), Paroimiasterion, n° 294, p. 38"),
 q("Αγάλι-αγάλι γίνεται η αγουρίδα μέλι.","Doucement, doucement, le raisin vert devient miel.",["TENDER"],"Proverbium 23 (2006), p. 129")])
P["en__Hindi proverbs"]=V("hindi","hi",[q("जंगल में मोर नाचा किस ने देखा ?","Un paon a dansé dans la forêt : qui l’a vu ?",["IRONIC"],"India Today vol. 25 (2000), p. viii"),
 q("जान है तो जहान है","Tant qu’il y a la vie, il y a le monde.",["REFLECTIVE"],"Phansi se Poorv, Atmaram & Sons, p. 360")])
P["en__Vietnamese proverbs"]=V("vietnamien","vi",[q("Cái nết đánh chết cái đẹp.","Le caractère l’emporte sur la beauté.",["REFLECTIVE"],"Manser (2007), The Facts on File Dictionary of Proverbs, p. 113",unc=["Traduction de travail du sens ; le littéral est « le caractère bat à mort la beauté »."]),
 q("Cẩn tắc vô ưu.","Prudence évite le malheur.",["REFLECTIVE"],"Quang Mân Trần (2002), Thành ngữ & Tục ngữ Việt Nam chọn lọc, p. 90")])
P["en__Persian proverbs"]=V("persan","fa",[q("کوه به کوه نمیرسد, آدم به آدم میرسد","Une montagne ne rencontre pas une montagne, un homme rencontre un homme.",["TENDER"],"Paczolay (1997), European Proverbs in 55 languages",unc=["Équivalent de sens du proverbe irlandais de ce lot (montagnes/collines) : proverbe distinct, mais variante thématique signalée."])])
P["en__Welsh proverbs"]=V("gallois","cy",[q("A fo ben, bid bont.","Qui veut être chef, qu’il soit pont.",["REFLECTIVE"],"Evans (1992), Y geiriadur cyfoes, p. 296",ctx="Proverbe gallois ; la tradition le rattache à Bendigeidfran dans le Mabinogi, rattachement non vérifié ici."),
 q("A ddwg wy a ddwg fwy.","Qui vole un œuf volera davantage.",["DRY"],"Evans (1992), Y geiriadur cyfoes, p. 296")])
P["en__Danish proverbs"]=V("danois","da",[q("Alderdom beskytter ikke mod dårskab.","La vieillesse ne protège pas de la folie.",["WRY"],"Strauss (1998), Concise Dictionary of European Proverbs, p. 39"),
 q("Alder er en ond reisebroder.","L’âge est un mauvais compagnon de voyage.",["WRY"],"Strauss (1994), Dictionary of European Proverbs, vol. 2, p. 177",unc=["Orthographe ancienne de la page (« reisebroder »)."])])
json.dump({"pages":P},open("lot9004.json","w"),ensure_ascii=False)
