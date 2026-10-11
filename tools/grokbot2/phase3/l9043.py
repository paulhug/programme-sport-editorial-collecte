exec(open("wsh.py").read())
def SP(lang,title,q,fr,t,author,work,year,rights,level,grade="A",unc=None,ctx="",cats=None,medium="discours"):
    return WS(lang,title,q,fr,t,author,work,year,medium,cats or ["DISCOURS","HISTOIRE"],rights,level,ctx=ctx,grade=grade,unc=unc)
USG="Texte d’un président des États-Unis prononcé dans l’exercice de ses fonctions : œuvre du gouvernement fédéral, domaine public aux États-Unis."
TB=lambda q,fr,t:SP("en","Speech to the Troops at Tilbury",q,fr,t,"Élisabeth Ire d’Angleterre","Discours aux troupes de Tilbury (août 1588)",1588,"Texte de 1588 : domaine public.",
  "transcription en.wikisource sans source imprimée indiquée (page signalée « source à vérifier ») ; texte connu par une lettre de Leonel Sharp publiée en 1691",grade="B",
  unc=["Page en.wikisource sans source identifiée ; le texte n’est connu que par la lettre tardive de Leonel Sharp (publiée en 1691) : formulation exacte de 1588 non garantie."],cats=["DISCOURS","HISTOIRE","ROYAUME_UNI"])
L2=lambda q,fr,t:SP("en","Abraham Lincoln's Second Inaugural Address",q,fr,t,"Abraham Lincoln","Second discours d’investiture (4 mars 1865)",1865,"Texte de 1865 : domaine public.","transcription en.wikisource d’après Life and Works of Abraham Lincoln ; fac-similé non contrôlé",cats=["DISCOURS","HISTOIRE","ETATS_UNIS"])
HD=lambda q,fr,t:SP("en","Life and Works of Abraham Lincoln/Volume 4/A House Divided Against Itself Cannot Stand",q,fr,t,"Abraham Lincoln","Discours « A House Divided » (Springfield, 16 juin 1858)",1858,"Texte de 1858, édition 1907 : domaine public.","transcription en.wikisource de Life and Works of Abraham Lincoln, vol. 4 (éd. M. M. Miller, 1907) ; fac-similé non contrôlé",cats=["DISCOURS","HISTOIRE","ETATS_UNIS"])
JK=lambda q,fr,t:SP("en","John F. Kennedy's Inaugural Address",q,fr,t,"John F. Kennedy","Discours d’investiture (20 janvier 1961)",1961,USG,"transcription en.wikisource du texte officiel ; enregistrement non réécouté",cats=["DISCOURS","HISTOIRE","ETATS_UNIS"])
FR=lambda q,fr,t:SP("en","Franklin D. Roosevelt's First Inaugural Address",q,fr,t,"Franklin D. Roosevelt","Premier discours d’investiture (4 mars 1933)",1933,USG,"transcription en.wikisource du texte officiel ; enregistrement non réécouté",cats=["DISCOURS","HISTOIRE","ETATS_UNIS"])
TR=lambda q,fr,t:SP("en","Theodore Roosevelt's Inaugural Address",q,fr,t,"Theodore Roosevelt","Discours d’investiture (4 mars 1905)",1905,USG,"transcription en.wikisource du texte officiel ; fac-similé non contrôlé",cats=["DISCOURS","HISTOIRE","ETATS_UNIS"])
FD=lambda q,fr,t:SP("en","What to the Slave Is the Fourth of July?",q,fr,t,"Frederick Douglass","« What to the Slave Is the Fourth of July? », discours de Rochester (5 juillet 1852)",1852,"Texte de 1852 : domaine public.","transcription en.wikisource liée au fac-similé de la brochure de 1852 ; fac-similé non contrôlé",cats=["DISCOURS","HISTOIRE","ETATS_UNIS"])
GW=lambda q,fr,t:SP("en","George Washington's Farewell Address",q,fr,t,"George Washington","Discours d’adieu (Farewell Address, 1796)",1796,"Texte de 1796 : domaine public.","transcription en.wikisource ; fac-similé non contrôlé",cats=["DISCOURS","HISTOIRE","ETATS_UNIS"])
ZO=lambda q,t:SP("fr","J’accuse…!",q,None,t,"Émile Zola","« J’accuse…! », lettre au président de la République, L’Aurore (13 janvier 1898)",1898,"Zola mort en 1902 : domaine public.","transcription Wikisource de L’Aurore du 13 janvier 1898 ; fac-similé non contrôlé",cats=["HISTOIRE","CORRESPONDANCE","FRANCE"],medium="lettre ouverte")
JA=lambda q,t:SP("fr","Discours à la jeunesse (1903)",q,None,t,"Jean Jaurès","Discours à la jeunesse, lycée d’Albi (30 juillet 1903)",1903,"Jaurès mort en 1914 : domaine public.","transcription Wikisource ; fac-similé non contrôlé",cats=["DISCOURS","HISTOIRE","FRANCE"])
GA=lambda q,t:SP("fr","Discours de Léon Gambetta à Bordeaux - 26 juin 1871",q,None,t,"Léon Gambetta","Discours de Bordeaux (26 juin 1871)",1871,"Gambetta mort en 1882 : domaine public.","transcription Wikisource de la brochure de 1871, liée au fac-similé ; fac-similé non contrôlé",cats=["DISCOURS","HISTOIRE","FRANCE"])
GL=lambda q,fr,t:SP("it","Le opere di Galileo Galilei - Vol. V/Scritture in difesa del sistema Copernicano/Lettera a madama Cristina di Lorena",q,fr,t,"Galileo Galilei","Lettera a madama Cristina di Lorena (1615), éd. nationale Favaro, vol. V",1615,"Galilée mort en 1642, édition Favaro (1895) : domaine public.","transcription it.wikisource de l’édition nationale (Favaro, vol. V, 1895) ; fac-similé non contrôlé",cats=["SCIENCES","HISTOIRE","CORRESPONDANCE"],medium="lettre")
ITEMS=[
TB("I know I have the body but of a weak and feeble woman","Je sais que j’ai le corps d’une femme faible et frêle",["DEFIANT"]),
L2("Both read the same Bible, and pray to the same God","Tous deux lisent la même Bible et prient le même Dieu",["IRONIC","REFLECTIVE"]),
L2("The Almighty has his own purposes.","Le Tout-Puissant a ses propres desseins.",["REFLECTIVE"]),
HD("I believe this government cannot endure permanently half slave and half free.","Je crois que ce gouvernement ne peut durer indéfiniment à moitié esclavagiste et à moitié libre.",["DEFIANT"]),
JK("those who foolishly sought power by riding the back of the tiger ended up inside.","ceux qui ont sottement cherché le pouvoir en chevauchant le tigre ont fini dedans.",["DARK","IRONIC"]),
FR("They concern, thank God, only material things.","Elles ne concernent, Dieu merci, que des choses matérielles.",["WRY"]),
FR("We are stricken by no plague of locusts.","Nous ne sommes frappés par aucune plaie de sauterelles.",["WRY"]),
TR("Power invariably means both responsibility and danger.","Le pouvoir signifie invariablement à la fois responsabilité et danger.",["REFLECTIVE"]),
TR("We know that self-government is difficult.","Nous savons que se gouverner soi-même est difficile.",["WRY"]),
FD("At a time like this, scorching irony, not convincing argument, is needed.","En un temps comme celui-ci, c’est l’ironie cinglante, et non l’argument convaincant, qui est nécessaire.",["IRONIC","DEFIANT"]),
FD("it is not light that is needed, but fire","ce n’est pas de lumière qu’on a besoin, mais de feu",["DEFIANT"]),
GW("The Nation, which indulges towards another an habitual hatred, or an habitual fondness, is in some degree a slave.","La nation qui s’abandonne envers une autre à une haine habituelle, ou à une affection habituelle, est en quelque sorte esclave.",["REFLECTIVE"]),
ZO("Mon devoir est de parler, je ne veux pas être complice.",["DEFIANT"]),
ZO("Tout cela n’a été fait que pour cacher le plus saugrenu des romans-feuilletons.",["IRONIC"]),
JA("Le courage, c’est d’être tout ensemble et quel que soit le métier, un praticien et un philosophe.",["REFLECTIVE"]),
GA("Il faut ne nous laisser détourner du droit chemin ni par les calomnies ni par les injures",["DEFIANT"]),
GL("essendo la natura inesorabile ed immutabile","la nature étant inexorable et immuable",["REFLECTIVE"]),
]
