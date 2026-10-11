exec(open("l9023.py").read().split("\nITEMS=[")[0])
import json as _j
T=_j.load(open("dcp/titles.json"))
def DW(i,q,fr,tones,ctx="",unc=None):
    u=f"https://www.darwinproject.ac.uk/letter/DCP-LETT-{i}.xml"; t=T[i]; y=int(re.findall(r"1[89]\d\d",t)[-1])
    return dict(url=u,stitle=f"Charles Darwin, lettre « {t} » (DCP-LETT-{i}) — Darwin Correspondence Project, université de Cambridge",
      rights="Lettre de Charles Darwin (mort en 1882) : texte dans le domaine public ; transcription éditoriale du Darwin Correspondence Project.",prot=False,
      lang="en",q=q,author="Charles Darwin",work=f"Lettre de Darwin, {t}",year=y,medium="lettre",cats=["SCIENCE","CORRESPONDANCE"],tones=tones,fr=fr,ctx=ctx,
      level="édition critique en ligne du Darwin Correspondence Project (transcription d’après manuscrit) ; manuscrit non contrôlé par Grok Bot 2",grade="A",unc=list(unc or []),
      ref=f"Darwin Correspondence Project, DCP-LETT-{i}")
import re
ITEMS=[
DW("1174","But I don't care what you say, my species theory is all gospel.","Mais je me moque de ce que vous dites : ma théorie des espèces est parole d’évangile.",["FUNNY"]),
DW("1215","the greatest curse to natural History","la pire malédiction de l’histoire naturelle",["WRY"],ctx="À propos de la nomenclature zoologique et des priorités de noms."),
DW("1678","all nature is perverse & will not do as I wish it","toute la nature est perverse et ne veut pas faire ce que je souhaite",["FUNNY"]),
DW("2466","a mere rag of an hypothesis with as many flaws & holes as sound parts.","un simple chiffon d’hypothèse, avec autant de défauts et de trous que de parties saines.",["WRY"],ctx="Il parle de sa propre théorie, avant la parution de l’Origine."),
DW("2704","It seems to me that an hypothesis is developed into a theory solely by explaining an ample lot of facts.","Il me semble qu’une hypothèse ne devient théorie qu’en expliquant une ample quantité de faits.",["REFLECTIVE"]),
DW("2886","The leaves are first rate chemists","Les feuilles sont des chimistes de premier ordre",["FUNNY"],ctx="À propos de la drosera (plante carnivore)."),
DW("3541","I will swear that the mundane glacial period is as true as gospel","Je jurerais que la période glaciaire mondiale est aussi vraie que l’Évangile",["FUNNY"]),
DW("3805","Botany is a new subject to me","La botanique est un sujet nouveau pour moi",["WRY"]),
DW("4065","It is mere rubbish thinking, at present, of origin of life; one might as well think of origin of matter.","Il est absurde, pour l’instant, de réfléchir à l’origine de la vie ; autant réfléchir à l’origine de la matière.",["REFLECTIVE"]),
DW("4148","a scientific man had better be trampled in dirt than squabble","un homme de science ferait mieux de se laisser piétiner dans la boue que de se chamailler",["WRY"]),
DW("4517","I want it fearfully for it is a leaf climber & therefore sacred","J’en ai terriblement besoin, car c’est une plante grimpante à feuilles, donc sacrée",["FUNNY"]),
DW("4748","I loathe the whole subject like tartar emetic","j’ai tout le sujet en horreur, comme l’émétique",["FUNNY"],ctx="En corrigeant ses épreuves."),
DW("5384","I suppose abuse is as good as praise for selling a Book","je suppose que l’injure vaut l’éloge pour faire vendre un livre",["CYNICAL"],ctx="À son éditeur John Murray, à propos du chapitre sur l’homme."),
DW("6985","I am weary of everlasting males & females, cocks & hens.","Je suis las des éternels mâles et femelles, coqs et poules.",["FUNNY"],ctx="Pendant la rédaction de « La Filiation de l’homme »."),
DW("6706","you are the only man I ever heard of who persistently does himself an injustice & never demands justice","vous êtes le seul homme dont j’aie entendu parler qui se fasse constamment injustice sans jamais réclamer justice",["TENDER"],ctx="À Alfred Russel Wallace."),
DW("9613","The negative work takes five times more time than the positive","Le travail négatif prend cinq fois plus de temps que le positif",["WRY"]),
DW("10561","Oh Lord what a set of sons I have, all doing wonders.","Seigneur, quelle bande de fils j’ai, qui font tous merveille.",["TENDER","FUNNY"]),
DW("11265","it is dogged as does it","c’est l’obstination qui paie",["WRY"],ctx="Darwin reprend une formule d’un roman d’Anthony Trollope et en fait la devise du travail scientifique."),
DW("12602","As far as I can see political men care only about their party quarrels","Autant que je puisse voir, les hommes politiques ne se soucient que de leurs querelles de parti",["CYNICAL"]),
DW("13251","controversy does no good at all.","la controverse ne fait aucun bien.",["REFLECTIVE"]),
DW("13682","I feel a very old man, & my course is nearly run","Je me sens très vieux, et ma course est presque achevée",["DARK","TENDER"]),
DW("13754","I find stooping over the microscope affects my heart","Je trouve que me pencher sur le microscope affecte mon cœur",["DARK"]),
PL(*KR("Czerwiec"),"Od świętego Medarda, Czterdzieści dni szarga.","Depuis la Saint-Médard, quarante jours de gâchis.","Proverbe météorologique polonais (juin), recueilli par J. I. Kraszewski",1870,["WRY"],unc=["Équivalent du dicton français de la Saint-Médard."]),
PL(*KR("Czerwiec"),"Deszcz na Wita, Złe jęczmiona i złe żyta.","Pluie à la Saint-Guy, mauvaises orges et mauvais seigles.","Proverbe agricole polonais (juin), recueilli par J. I. Kraszewski",1870,["WRY"]),
PL(*KR("Sierpień"),"Do świętego Palikopy, Nie twoje są w polu snopy.","Jusqu’à la Saint-Palikopa, les gerbes aux champs ne sont pas à toi.","Proverbe agricole polonais (août), recueilli par J. I. Kraszewski",1870,["WRY"]),
PL(*KR("Grudzień"),"W święto Barbarki, Zdejm sanie z górki.","À la Sainte-Barbe, descends le traîneau du grenier.","Proverbe polonais (décembre), recueilli par J. I. Kraszewski",1870,["TENDER"]),
PL(*KR("Grudzień"),"Po trawie w gody, Na Wielkanoc lody.","Herbe à Noël, glace à Pâques.","Proverbe météorologique polonais (décembre), recueilli par J. I. Kraszewski",1870,["WRY"]),
]
for it in ITEMS:
    if it.get("author")=="Charles Darwin": it["unc"].append("Traduction française de travail Grok Bot 2, non officielle.")
