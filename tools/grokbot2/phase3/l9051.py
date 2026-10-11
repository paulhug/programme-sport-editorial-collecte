exec(open("wsh.py").read())
PI=lambda c,q,fr,t,ctx="":WS("it",f"Le avventure di Pinocchio/Capitolo {c}",q,fr,t,"Carlo Collodi",f"Le avventure di Pinocchio (Paggi, Florence, 1883), chapitre {c}",1883,"livre",["LITTERATURE","JEUNESSE","ITALIE"],
  "Collodi mort en 1890, édition 1883 : domaine public.","transcription it.wikisource « riletto e controllato » sur le fac-similé de l’édition 1883 (contrôle effectué par les contributeurs Wikisource, non par Grok Bot 2)",ctx=ctx)
def CH(p,y,q,fr,t,ctx="",who=""):
    return WS("ru",p,q,fr,t,"Антон Чехов (Anton Tchekhov)",f"« {p.split(' (')[0]} » ({y}), texte de l’édition académique (Nauka)",y,"nouvelle",["LITTERATURE","RUSSIE","HUMOUR"],
      "Tchekhov mort en 1904 : texte du domaine public.","transcription ru.wikisource référencée sur les Œuvres complètes en 30 vol. (Nauka) ; édition imprimée non contrôlée",ctx=ctx,
      unc=(["Réplique d’un personnage ("+who+"), pas une opinion de l’auteur."] if who else []))
Z="Злоумышленник (Чехов)"; L="Лошадиная фамилия (Чехов)"; J="Жалобная книга (Чехов)"; U="Унтер Пришибеев (Чехов)"
ITEMS=[
PI(1,"C’era una volta un pezzo di legno.","Il était une fois un morceau de bois.",["PLAYFUL"]),
PI(1,"Se c’è nascosto qualcuno, tanto peggio per lui.","S’il y a quelqu’un de caché, tant pis pour lui.",["DARK","FUNNY"],ctx="Maître Cerise, avant de frapper la bûche qui parle."),
PI(5,"che brutta malattia che è la fame!","quelle vilaine maladie que la faim !",["WRY"]),
PI(5,"La gioia del burattino è impossibile descriverla: bisogna sapersela figurare.","La joie de la marionnette est impossible à décrire : il faut savoir se la figurer.",["PLAYFUL"]),
PI(17,"Abbiamo più paura delle medicine che del male.","Nous avons plus peur des médicaments que de la maladie.",["WRY","FUNNY"],ctx="Pinocchio à la Fée."),
PI(17,"— Per questa volta abbiamo fatto il viaggio a ufo.","Pour cette fois, nous avons fait le voyage pour rien.",["DARK","FUNNY"],ctx="Les lapins noirs croque-morts, repartant avec leur cercueil vide."),
PI(18,"— Se tutti i gatti ti somigliassero, fortunati i topi!","Si tous les chats te ressemblaient, heureuses les souris !",["IRONIC","FUNNY"],ctx="Pinocchio au Chat, qui vient de manger un merle."),
PI(18,"— In che mondo siamo condannati a vivere?","Dans quel monde sommes-nous condamnés à vivre ?",["IRONIC","CYNICAL"],ctx="Indignation hypocrite du Renard, lui-même voleur."),
CH(Z,1885,"— Отродясь не врал, а тут вру…","De ma vie je n’ai menti, et là je mentirais…",["FUNNY","IRONIC"],who="le paysan Denis Grigoriev"),
CH(Z,1885,"Отвинти две-три гайки, вот тебе и крушение!","Dévisse deux ou trois écrous, et te voilà avec un déraillement !",["DARK"],who="le juge d’instruction"),
CH(Z,1885,"Мы ведь не всё отвинчиваем…","C’est qu’on ne dévisse pas tout…",["ABSURD","FUNNY"],who="le paysan Denis Grigoriev"),
CH(L,1885,"Помню, фамилия лошадиная, а какая — из головы вышибло…","Je me souviens que c’est un nom de cheval, mais lequel, ça m’est sorti de la tête…",["ABSURD","FUNNY"],who="l’intendant Ivan Evseïtch"),
CH(L,1885,"— Это уж собачья, а не лошадиная.","Ça, c’est un nom de chien, pas de cheval.",["ABSURD","FUNNY"],who="le général Bouldeïev"),
CH(J,1884,"«Кто писал не знаю, а я дурак читаю».","« Qui a écrit, je ne sais pas, et moi, imbécile, je lis. »",["FUNNY","SELF_DEPRECATING"],ctx="Inscription dans le registre des réclamations d’une gare."),
CH(J,1884,"«Хоть ты и седьмой, а дурак».","« Tout septième que tu sois, tu es un imbécile. »",["FUNNY","CYNICAL"],ctx="Réponse à la mise en garde signée « Ivanov 7e »."),
CH(U,1885,"Виновен не я, а все прочие.","Le coupable, ce n’est pas moi, ce sont tous les autres.",["IRONIC","CYNICAL"],who="le sous-officier Prichibéïev"),
CH(U,1885,"Закона, говорит, такого нет, чтоб песни петь.","Il n’y a pas de loi, qu’il dit, qui autorise à chanter des chansons.",["ABSURD","IRONIC"],ctx="Un villageois rapporte les interdictions de Prichibéïev."),
]
