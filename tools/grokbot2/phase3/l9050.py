exec(open("wsh.py").read())
DA=lambda c,q,fr,t:WS("en",f"On the Origin of Species (1859)/Chapter {c}",q,fr,t,"Charles Darwin",f"On the Origin of Species, 1re éd. (Murray, Londres, 1859), chapitre {c}",1859,"livre",["SCIENCES","HISTOIRE"],
  "Darwin mort en 1882, édition 1859 : domaine public.","transcription en.wikisource de la 1re édition (1859), liée au fac-similé ; fac-similé non contrôlé")
BF=lambda s,q,fr,t:WS("en",f"The Autobiography of Benjamin Franklin/Section {s}",q,fr,t,"Benjamin Franklin",f"Autobiographie (rédigée à partir de 1771), section {s}",1771,"mémoires",["HISTOIRE","SCIENCES","MEMOIRES"],
  "Franklin mort en 1790 : domaine public.","transcription en.wikisource du texte du manuscrit (graphie d’origine conservée) ; fac-similé non contrôlé")
ITEMS=[
DA("XII","I have taken pains to verify this assertion, and I have found it strictly true.","Je me suis donné la peine de vérifier cette assertion, et je l’ai trouvée rigoureusement exacte.",["WRY"]),
DA("XIII","but I am bound to confess that I only hope to see the law hereafter proved true.","mais je suis tenu d’avouer que j’espère seulement voir cette loi prouvée un jour.",["WRY","SELF_DEPRECATING"]),
BF("Seventeen","I knew he was a good Swimmer, and so was under little Concern about him;","Je savais qu’il était bon nageur, et je ne m’inquiétais donc guère pour lui ;",["DARK","FUNNY"]),
BF("Eighteen","I think I never knew a prettier Talker.","Je crois n’avoir jamais connu plus beau parleur.",["WRY"]),
BF("Eighteen","He continued scribbling Verses, till Pope cur’d him.","Il continua à griffonner des vers, jusqu’à ce que Pope l’en guérisse.",["FUNNY","CYNICAL"]),
]
PI=lambda c,q,fr,t,ctx="":WS("it",f"Le avventure di Pinocchio/Capitolo {c}",q,fr,t,"Carlo Collodi",f"Le avventure di Pinocchio (Paggi, Florence, 1883), chapitre {c}",1883,"livre",["LITTERATURE","JEUNESSE","ITALIE"],
  "Collodi mort en 1890, édition 1883 : domaine public.","transcription it.wikisource « riletto e controllato » sur le fac-similé de l’édition 1883 (contrôle effectué par les contributeurs Wikisource, non par Grok Bot 2)",ctx=ctx)
CH=lambda p,q,fr,t,ctx="":WS("ru",p,q,fr,t,"Антон Чехов (Anton Tchekhov)",f"« {p.split(' (')[0]} » (1883), texte de l’édition académique (Nauka, 1975)",1883,"nouvelle",["LITTERATURE","RUSSIE","HUMOUR"],
  "Tchekhov mort en 1904 : texte du domaine public.","transcription ru.wikisource référencée sur les Œuvres complètes (Nauka, 1975) ; édition imprimée non contrôlée",ctx=ctx)
ITEMS+=[
PI(4,"Perchè sei un burattino e, quel che è peggio, perchè hai la testa di legno.","Parce que tu es une marionnette et, pire encore, parce que tu as une tête de bois.",["FUNNY","CYNICAL"],ctx="Le Grillon-qui-parle à Pinocchio."),
PI(4,"Mi fai proprio compassione!","Tu me fais vraiment pitié !",["IRONIC"],ctx="Le Grillon-qui-parle à Pinocchio."),
PI(16,"ma se per disgrazia non fosse vivo, allora sarebbe segno che è morto davvero.","mais si par malheur il n’était pas vivant, ce serait signe qu’il est vraiment mort.",["ABSURD","FUNNY"],ctx="Consultation médicale grotesque au chevet de Pinocchio."),
CH("Смерть чиновника (Чехов)","Авторы правы: жизнь так полна внезапностей!","Les auteurs ont raison : la vie est si pleine d’imprévus !",["IRONIC","WRY"]),
CH("Смерть чиновника (Чехов)","Чихать никому и нигде не возбраняется.","Éternuer n’est interdit à personne, nulle part.",["ABSURD","FUNNY"]),
CH("Смерть чиновника (Чехов)","В животе у Червякова что-то оторвалось.","Dans le ventre de Tcherviakov, quelque chose se décrocha.",["DARK","ABSURD"]),
]
