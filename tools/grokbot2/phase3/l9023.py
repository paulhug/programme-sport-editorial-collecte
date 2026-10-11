exec(open("l9022.py").read().split("ITEMS=[")[0])
exec(open("l9021a.py").read().split("ITEMS=[")[0].replace('D=json.load(open("dahl/dahl.json"))','D=json.load(open("dahl/dahl.json"))'))
WT="Traduction française de travail Grok Bot 2, non officielle."
def PL(title,stitle,rights,q,fr,work,year,tones,olang=None,unc=None,level=None):
    u,rev=U("pl",title)
    d=dict(url=u,rev=f"oldid {rev}",stitle=stitle+f" — pl.wikisource (révision {rev})",rights=rights,prot=False,lang="pl",q=q,author=None,kind="proverb",work=work,year=year,medium="proverbe",
      cats=["PROVERBE","POLOGNE"],tones=tones,fr=fr,level=level or "transcription Wikisource (scans sur Commons), fac-similé non contrôlé par Grok Bot 2",grade="A",unc=[WT]+(unc or []))
    if olang: d["olang"]=olang
    return d
KR=lambda m:("Przysłowia i zwyczaje gospodarskie/"+m,f"Józef Ignacy Kraszewski, « Przysłowia i zwyczaje gospodarskie », Kalendarz Gospodarski na rok 1870, mois « {m} »","Calendrier de 1870 ; Kraszewski mort en 1887 : domaine public.")
AD=("Przysłowia żydowskie","Samuel Adalberg, « Przysłowia żydowskie » (tiré à part de Wisła, t. IV, Varsovie, 1890)","Publication de 1890 ; Adalberg mort en 1939 : domaine public.")
CI=("Przysłowia, przypowieści i ciekawsze zwroty językowe ludu polskiego na Śląsku, w księstwie Cieszyńskiém","Andrzej Cinciała, « Przysłowia, przypowieści i ciekawsze zwroty językowe ludu polskiego na Śląsku » (Cieszyn, 1885)","Ouvrage de 1885 ; Cinciała mort en 1898 : domaine public.")
def SA(q,gloss,fr,tones):
    u,rev=U("es","Refranes glosados (López de Mendoza)")
    return dict(url=u,rev=f"oldid {rev}",stitle=f"« Refranes glosados » attribués à Íñigo López de Mendoza, édition de 1541 reproduite par J. M. Sbarbi, El Refranero general español — es.wikisource (révision {rev})",
      rights="Texte du XVIe siècle, domaine public.",prot=False,lang="es",q=q,author=None,kind="proverb",work="Refranes glosados (recueil attribué au marquis de Santillane)",year=1541,medium="proverbe",
      cats=["PROVERBE","ESPAGNE"],tones=tones,fr=fr,level="transcription Wikisource « en cours de travail », orthographe d’époque ; fac-similé non contrôlé",grade="A",
      ctx=f"Glose imprimée : « {gloss} ».",unc=[WT,"Espagnol ancien, orthographe de l’édition ; transcription Wikisource signalée en cours.","Attribution du recueil au marquis de Santillane traditionnelle, discutée."])
ITEMS=[
PL(*KR("Styczeń"),"Na nowy rok jasno, i w gumnach ci będzie ciasno.","Nouvel An clair, et tes granges seront à l’étroit.","Proverbe agricole polonais (janvier), recueilli par J. I. Kraszewski",1870,["TENDER"]),
PL(*KR("Styczeń"),"Stary w nogi, Nowy Rok na progi.","Le vieux prend ses jambes à son cou, le Nouvel An est sur le seuil.","Proverbe polonais (janvier), recueilli par J. I. Kraszewski",1870,["FUNNY"]),
PL(*KR("Maj"),"Na Wniebowstąpienie Pan Bóg w niebo, Robak w mięso, kwas w piwo, a djabeł w babę","À l’Ascension, le Seigneur au ciel, le ver dans la viande, l’aigre dans la bière et le diable dans la bonne femme",
   "Proverbe polonais (mai), recueilli par J. I. Kraszewski",1870,["FUNNY","ABSURD"]),
PL(*KR("Maj"),"Wniebowstąpienie deszcz mały, Mało paszy przez rok cały.","Petite pluie à l’Ascension, peu de fourrage toute l’année.","Proverbe agricole polonais (mai), recueilli par J. I. Kraszewski",1870,["WRY"]),
PL(*KR("Listopad"),"Święty Marcin po lodzie, Boże Narodzenie po wodzie.","Saint-Martin sur la glace, Noël dans l’eau.","Proverbe météorologique polonais (novembre), recueilli par J. I. Kraszewski",1870,["WRY"]),
PL(*KR("Listopad"),"Na świętego Marcina, Dużo gęs’ się zarzyna.","À la Saint-Martin, on égorge beaucoup d’oies.","Proverbe polonais (novembre), recueilli par J. I. Kraszewski",1870,["DARK","FUNNY"]),
PL(*KR("Kwiecień"),"Suchy Marzec, Maj nie chłodny, Kwiecień mokry, rok nie głodny.","Mars sec, mai pas froid, avril humide : année sans faim.","Proverbe agricole polonais (avril), recueilli par J. I. Kraszewski",1870,["TENDER"]),
PL(*KR("Kwiecień"),"Na świętego Wojciecha, Rośnie w polu pociecha.","À la Saint-Adalbert, la consolation pousse dans les champs.","Proverbe agricole polonais (avril), recueilli par J. I. Kraszewski",1870,["TENDER"]),
PL(*KR("Luty"),"Na Gromnicznę Maryją Niedzwiedź budę rozwali lub poprawi ją.","À la Chandeleur, l’ours défait sa tanière ou la répare.","Proverbe météorologique polonais (février), recueilli par J. I. Kraszewski",1870,["FUNNY"]),
PL(*KR("Luty"),"O świętéj Dorocie Wyschną chusty na płocie.","À la Sainte-Dorothée, le linge sèche sur la clôture.","Proverbe météorologique polonais (février), recueilli par J. I. Kraszewski",1870,["TENDER"]),
PL(*AD,"Kiedy ubogi je kurę, to albo on chory, albo kura chora","Quand le pauvre mange une poule, c’est que lui est malade, ou que la poule l’est.","Proverbe juif (yiddish) en version polonaise, recueilli par S. Adalberg",1890,["DARK","FUNNY"],olang="yi",unc=["Témoin polonais d’un proverbe yiddish ; original non contrôlé."]),
PL(*AD,"Człowiek przemyśla, Bóg się śmieje","L’homme réfléchit, Dieu rit.","Proverbe juif (yiddish) en version polonaise, recueilli par S. Adalberg",1890,["IRONIC"],olang="yi",unc=["Témoin polonais ; forme yiddish connue « Der mentsh trakht un got lakht », non contrôlée ici."]),
PL(*AD,"Gdy Bóg chce, to i miotła strzela","Quand Dieu le veut, même le balai fait feu.","Proverbe juif (yiddish) en version polonaise, recueilli par S. Adalberg",1890,["ABSURD","FUNNY"],olang="yi",unc=["Témoin polonais d’un proverbe yiddish ; original non contrôlé."]),
PL(*CI,"Ani pies za darmo nie szczeká.","Même le chien n’aboie pas gratis.","Proverbe silésien (Cieszyn), recueilli par A. Cinciała",1885,["CYNICAL","FUNNY"],unc=["Parler polonais de Silésie de Cieszyn, graphie dialectale de l’édition."]),
PL(*CI,"Aniołowi lekko biáłym być, ale diábła trudno mydłem myć.","Il est facile à un ange d’être blanc, mais le diable est difficile à laver au savon.","Proverbe silésien (Cieszyn), recueilli par A. Cinciała",1885,["IRONIC"],unc=["Graphie dialectale de l’édition."]),
PL(*CI,"Bez práce nie bedą kołácze.","Sans travail, pas de gâteaux.","Proverbe silésien (Cieszyn), recueilli par A. Cinciała",1885,["WRY"],unc=["Graphie dialectale de l’édition."]),
SA("A pan duro. diente agudo","Para passar grãdes trabajos. nescessario es tener generoso y esforzado coracon.","À pain dur, dent aiguë.",["WRY"]),
SA("A chica cama. echate en medio","En los peligros y necessidades / prudẽcia es escoger lo mas seguro.","Petit lit : couche-toi au milieu.",["FUNNY"]),
SA("A cauallo comedor. cabestro corto","El q̃ es prodigo y gastador. a menester gouernador.","À cheval gros mangeur, licou court.",["WRY"]),
SA("A concejo ruyn. campana de madera","—","À conseil minable, cloche de bois.",["IRONIC"]),
R("Богатство — Убожество","Он ассигнациями трубку раскуривает.","Il allume sa pipe avec des billets de banque.",["FUNNY","IRONIC"]),
R("Богатство — Убожество","Без рубля — без ума.","Sans rouble, sans cervelle.",["CYNICAL"]),
R("Богатство — Убожество","Богатому и умирать не хочется.","Le riche n’a même pas envie de mourir.",["DARK","IRONIC"]),
R("Гость — Хлебосольство","Мил гость, да велик пост.","L’invité est cher, mais le carême est long.",["FUNNY"]),
R("Гость — Хлебосольство","Ломливый гость голодный уходит.","L’invité qui se fait prier repart le ventre vide.",["WRY"]),
R("Гость — Хлебосольство","Будь, что дома: полезай на печь.","Fais comme chez toi : grimpe sur le poêle.",["FUNNY","TENDER"]),
R("Жизнь — Смерть","Кто родится — кричит; кто умирает — молчит.","Qui naît crie ; qui meurt se tait.",["DARK","REFLECTIVE"]),
R("Жизнь — Смерть","Живем, пока мышь головы не отъела.","Nous vivons tant que la souris ne nous a pas rongé la tête.",["DARK","ABSURD"]),
R("Жизнь — Смерть","Не живем, дни провожаем.","Nous ne vivons pas, nous reconduisons les jours.",["REFLECTIVE"]),
R("Зависть — Жадность","Сытых глаз на свете нет.","Il n’y a pas au monde d’yeux rassasiés.",["REFLECTIVE"]),
R("Зависть — Жадность","Хороша рыба на чужом блюде.","Le poisson est bon dans l’assiette d’autrui.",["WRY"]),
R("Зависть — Жадность","Сосед спать не дает: хорошо живет.","Le voisin m’empêche de dormir : il vit bien.",["IRONIC","FUNNY"]),
]
for it in ITEMS:
    if it.get("ctx")=="Glose imprimée : « — »." : it["ctx"]="Glose de l’édition non reprise ici."
