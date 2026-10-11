exec(open("wsh.py").read())
PO=lambda p,q,t,ctx="":WS("fr",p,q,None,t,"Henri Poincaré",f"La Science et l’Hypothèse (Flammarion, 1917), {p.split('/')[1]}",1902,"essai",["SCIENCES","PHILOSOPHIE","FRANCE"],
  "Poincaré mort en 1912 : domaine public.","transcription fr.wikisource liée au fac-similé de l’édition Flammarion 1917 ; fac-similé non contrôlé par Grok Bot 2",ctx=ctx,unc=["Première édition 1902 ; texte suivant le tirage Flammarion 1917."])
CB=lambda p,q,t,ctx="":WS("fr",p,q,None,t,"Claude Bernard",f"Introduction à l’étude de la médecine expérimentale (J.-B. Baillière, Paris, 1865), {p.split('/',1)[1]}",1865,"essai",["SCIENCES","MEDECINE","FRANCE","PHILOSOPHIE"],
  "Claude Bernard mort en 1878 : domaine public.","transcription fr.wikisource liée au fac-similé de l’édition originale Baillière 1865 ; fac-similé non contrôlé par Grok Bot 2",ctx=ctx)
ITEMS=[
PO("La Science et l’Hypothèse/Introduction","Douter de tout ou tout croire, ce sont deux solutions également commodes, qui l’une et l’autre nous dispensent de réfléchir.",["PHILOSOPHICAL","WRY"]),
PO("La Science et l’Hypothèse/Chapitre 9","une accumulation de faits n’est pas plus une science qu’un tas de pierres n’est une maison.",["PHILOSOPHICAL"]),
CB("Introduction à l’étude de la médecine expérimentale/Première partie/Chapitre II","à chaque instant, l’expérience lui donne la conscience de son ignorance relative et absolue.",["PHILOSOPHICAL","WRY"],ctx="À propos de l’expérimentateur, opposé au scolastique."),
WS("fr","Traité élémentaire de chimie/Partie 1/Chapitre 13","car rien ne se crée, ni dans les opérations de l’art, ni dans celles de la nature",None,["PHILOSOPHICAL"],"Antoine Laurent de Lavoisier","Traité élémentaire de chimie (Paris, Cuchet, 1789), t. I, chap. XIII",1789,"traité",["SCIENCES","CHIMIE","FRANCE","HISTOIRE"],
  "Lavoisier mort en 1794 : domaine public.","transcription fr.wikisource du Traité de 1789 (graphie d’époque) ; fac-similé non contrôlé",
  unc=["Source de la maxime populaire « Rien ne se perd, rien ne se crée, tout se transforme », qui n’est pas la formulation de Lavoisier."]),
WS("fr","Défense de Louise Michel","On nous parle de liberté : il y a la liberté de la tribune avec cinq ans de bagne au bout.",None,["CYNICAL","DARK"],"Louise Michel","Défense de Louise Michel, discours devant la cour d’assises de la Seine, 22 juin 1883 (Bordeaux, Imprimerie du Progrès, 1883)",1883,"discours",["HISTOIRE","DISCOURS","FRANCE","POLITIQUE"],
  "Louise Michel morte en 1905 ; brochure de 1883 : domaine public.","transcription fr.wikisource liée au fac-similé de la brochure de 1883 ; fac-similé non contrôlé",
  unc=["Texte du discours tel que publié dans une brochure militante de 1883, non un compte rendu sténographique officiel du procès."]),
WS("it","Il Saggiatore (Favaro)/6","La filosofia è scritta in questo grandissimo libro che continuamente ci sta aperto innanzi a gli occhi (io dico l'universo)","La philosophie est écrite dans ce très grand livre qui se tient constamment ouvert devant nos yeux (je veux dire l’univers)",["PHILOSOPHICAL"],"Galileo Galilei","Il Saggiatore (Rome, 1623), § 6 — texte de l’Édition nationale (A. Favaro, Le Opere di Galileo Galilei, vol. VI, 1896)",1623,"traité",["SCIENCES","PHILOSOPHIE","ITALIE","HISTOIRE"],
  "Galilée mort en 1642 : domaine public.","transcription it.wikisource marquée « incompleto » (ensemble de l’œuvre), passage présent ; édition Favaro indiquée par le titre de la page, fac-similé non contrôlé",
  unc=["Phrase tronquée avant « ma non si può intendere… » pour le budget de mots ; le sens complet exige la suite (langue mathématique)."]),
]
