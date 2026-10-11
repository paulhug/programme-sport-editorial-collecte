exec(open("wsh.py").read())
HM=lambda q,fr,t,ctx="":WS("fr","Détruire la misère, Discours à l'Assemblée nationale législative 9 juillet 1849 (extrait)",q,None,t,"Victor Hugo","Discours sur la misère, Assemblée nationale législative, 9 juillet 1849",1849,"discours",["HISTOIRE","DISCOURS","POLITIQUE"],
  "Hugo mort en 1885 : domaine public.","transcription fr.wikisource (extrait, catégorie « 100 % ») ; édition imprimée source non indiquée sur la page, non contrôlée",ctx=ctx,
  unc=["Page Wikisource d’extraits sans édition source indiquée ; le compte rendu officiel (Moniteur universel) et Actes et paroles n’ont pas été comparés."])
HE=lambda q,fr,t,ctx="":WS("fr","Discours à l’Assemblée législative 1849-1851 LA LIBERTÉ DE L'ENSEIGNEMENT",q,None,t,"Victor Hugo","Discours sur la liberté de l’enseignement, Assemblée législative, 15 janvier 1850, dans Actes et paroles, vol. 2 (Hetzel)",1850,"discours",["HISTOIRE","DISCOURS","POLITIQUE","RELIGION"],
  "Hugo mort en 1885 : domaine public.","transcription fr.wikisource d’Actes et paroles, vol. 2 (Hetzel) ; fac-similé non contrôlé",ctx=ctx,unc=["Version revue par Hugo pour Actes et paroles ; peut différer du compte rendu de séance."])
ITEMS=[
HM("c’est l’anarchie qui ouvre les abîmes, mais c’est la misère qui les creuse.","",["SOLEMN"]),
HM("Vous n’avez rien fait tant que le peuple souffre !","",["SOLEMN"]),
HE("Quand vous forgez une chaîne, vous dites : Voici une liberté !","",["IRONIC","CYNICAL"],ctx="Apostrophe au « parti clérical »."),
HE("C’est une confiscation intitulée donation.","",["IRONIC","CYNICAL"],ctx="À propos du projet de loi Falloux."),
HE("Vous êtes les metteurs en scène de la sainteté.","",["IRONIC","CYNICAL"],ctx="Apostrophe au « parti clérical »."),
]
