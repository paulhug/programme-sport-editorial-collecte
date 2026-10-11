exec(open("l9022.py").read().split("ITEMS=[")[0])
def F(url,host,film,year,who,q,lang,fr,tones,olang=None,writers="",unc=None,ctx=""):
    nat="primary" if host.startswith("Sony") else "secondary"
    lvl=("scénario publié par le distributeur (Sony Pictures Classics) pour la campagne des prix ; version écrite, film non contrôlé" if nat=="primary"
         else "scénario publié par Deadline (« Read the Screenplay », fourni par le distributeur) ; version écrite, film non contrôlé")
    d=dict(url=url,stitle=f"« {film} » — scénario ({host})",nature=nat,rights=f"Œuvre protégée ({writers}) ; extrait très court, revue juridique obligatoire.",prot=True,
      lang=lang,q=q,author=writers,kind="fiction_quote",who=who,who_v=True,work=film,year=year,medium="film",cats=["CINEMA","CONTEMPORAIN"],tones=tones,fr=fr,
      level=lvl,grade="A" if nat=="primary" else "B",ctx=ctx,unc=list(unc or []))
    if olang: d["olang"]=olang; d["unc"].append(f"Le film est majoritairement tourné en {olang} ; le scénario publié est une version anglaise. Réplique doublée/sous-titrée en français non contrôlée.")
    if fr and lang!="fr": d["unc"].append("Traduction française de travail Grok Bot 2 : ne pas présenter comme sous-titrage ou doublage officiels.")
    return d
AN="https://deadline.com/wp-content/uploads/2023/12/Anatomy-Of-A-Fall-Read-The-Screenplay.pdf"
ZI="https://deadline.com/wp-content/uploads/2024/01/The-Zone-Of-Interest-Read-The-Screenplay.pdf"
PL_="https://deadline.com/wp-content/uploads/2024/02/Past-Lives-Read-The-Screenplay.pdf"
PA="https://deadline.com/wp-content/uploads/2020/01/parasite-script.pdf"
TS="https://deadline.com/wp-content/uploads/2023/01/Triangle-Of-Sadness-Read-The-Screenplay.pdf"
SP=lambda s:f"https://www.sonyclassics.com/assets/screenplays/{s}/{s}-screenplay.pdf"
D_="Deadline"; S_="Sony Pictures Classics"
ITEMS=[
F(AN,D_,"Anatomie d’une chute",2023,"Marge","la seule chose qu’on peut faire c’est décider.","fr",None,["REFLECTIVE"],writers="Justine Triet et Arthur Harari"),
F(AN,D_,"Anatomie d’une chute",2023,"L’expert Bogaert","Ce n’est pas absolument impossible mais fortement improbable.","fr",None,["WRY"],writers="Justine Triet et Arthur Harari"),
F(AN,D_,"Anatomie d’une chute",2023,"L’avocat général","Je vous remercie, je connais la définition d’une possibilité.","fr",None,["IRONIC"],writers="Justine Triet et Arthur Harari"),
F(ZI,D_,"The Zone of Interest",2023,"Hedwig Höss","The Jews are over the other side of the wall.","en","Les Juifs, c’est de l’autre côté du mur.",["DARK"],olang="de",writers="Jonathan Glazer"),
F(ZI,D_,"The Zone of Interest",2023,"Bracht (voix)","His particular strength is turning theory into practice.","en","Sa grande force est de transformer la théorie en pratique.",["DARK","IRONIC"],olang="de",writers="Jonathan Glazer",ctx="Éloge officiel de Rudolf Höss."),
F(PL_,D_,"Past Lives",2023,"Nora","Maybe you and I were somebody to each other in another lifetime.","en","Peut-être que toi et moi, nous étions quelqu’un l’un pour l’autre dans une autre vie.",["TENDER"],writers="Celine Song"),
F(PL_,D_,"Past Lives",2023,"Arthur","You only dream in Korean.","en","Tu ne rêves qu’en coréen.",["TENDER"],writers="Celine Song"),
F(PL_,D_,"Past Lives",2023,"Arthur","Wouldn't that make this an In‑Yun?","en","Ça ne ferait pas de ce moment un In-Yun ?",["TENDER","WRY"],writers="Celine Song",ctx="In-Yun : notion coréenne de lien du destin entre deux personnes."),
F(PA,D_,"Parasite",2019,"Ki-taek","If you plan, something will always go wrong.","en","Si tu fais un plan, il y aura toujours quelque chose qui ira de travers.",["CYNICAL"],olang="ko",writers="Bong Joon-ho et Han Jin-won"),
F(PA,D_,"Parasite",2019,"Chung-sook","She’s kindhearted because she’s rich.","en","Elle est gentille parce qu’elle est riche.",["CYNICAL"],olang="ko",writers="Bong Joon-ho et Han Jin-won"),
F(PA,D_,"Parasite",2019,"Da-song","They smell exactly the same!","en","Ils sentent exactement pareil !",["DARK","FUNNY"],olang="ko",writers="Bong Joon-ho et Han Jin-won"),
F(TS,D_,"Sans filtre (Triangle of Sadness)",2022,"Dimitry","A Russian capitalist and an American communist.","en","Un capitaliste russe et un communiste américain.",["IRONIC","FUNNY"],writers="Ruben Östlund"),
F(TS,D_,"Sans filtre (Triangle of Sadness)",2022,"Le capitaine","On a $250-million luxury yacht.","en","Sur un yacht de luxe à 250 millions de dollars.",["IRONIC"],writers="Ruben Östlund"),
F(SP("theteacherslounge"),S_,"La Salle des profs (Das Lehrerzimmer)",2023,"Dr Bettina Böhm","But if you've got nothing to hide, you've got nothing to fear.","en","Mais si vous n’avez rien à cacher, vous n’avez rien à craindre.",["IRONIC","OMINOUS"],olang="de",writers="İlker Çatak et Johannes Duncker"),
F(SP("theteacherslounge"),S_,"La Salle des profs (Das Lehrerzimmer)",2023,"Carla Nowak","The rules apply to everyone.","en","Les règles valent pour tout le monde.",["SOLEMN"],olang="de",writers="İlker Çatak et Johannes Duncker"),
F(SP("theteacherslounge"),S_,"La Salle des profs (Das Lehrerzimmer)",2023,"Carla Nowak","I'm sorry the wrong people were suspected.","en","Je regrette qu’on ait soupçonné les mauvaises personnes.",["REFLECTIVE"],olang="de",writers="İlker Çatak et Johannes Duncker"),
F(SP("imstillhere"),S_,"Je suis toujours là (Ainda Estou Aqui)",2024,"Rubens Paiva","What happened to peace and love, Vera?","en","Qu’est-il arrivé à « peace and love », Vera ?",["FUNNY","TENDER"],olang="pt",writers="Murilo Hauser et Heitor Lorega"),
F(SP("imstillhere"),S_,"Je suis toujours là (Ainda Estou Aqui)",2024,"Rubens Paiva","Your mother, the most beautiful woman in the world.","en","Ta mère, la plus belle femme du monde.",["TENDER"],olang="pt",writers="Murilo Hauser et Heitor Lorega"),
F(SP("imstillhere"),S_,"Je suis toujours là (Ainda Estou Aqui)",2024,"Eunice Paiva","He's got nothing to do with terrorists.","en","Il n’a rien à voir avec des terroristes.",["SOLEMN","OMINOUS"],olang="pt",writers="Murilo Hauser et Heitor Lorega"),
F(SP("parallelmothers"),S_,"Madres paralelas",2021,"Teresa","Artists shouldn’t promote any ideology, your job is to please everyone.","en","Les artistes ne devraient promouvoir aucune idéologie, ton métier est de plaire à tout le monde.",["IRONIC"],olang="es",writers="Pedro Almodóvar"),
F(SP("parallelmothers"),S_,"Madres paralelas",2021,"Ana","To live my life and be free.","en","Vivre ma vie et être libre.",["TENDER"],olang="es",writers="Pedro Almodóvar"),
F(SP("theroomnextdoor"),S_,"La Chambre d’à côté (The Room Next Door)",2024,"Ingrid","I’ve never known anyone more alive than you.","en","Je n’ai jamais connu personne de plus vivant que toi.",["TENDER"],writers="Pedro Almodóvar"),
F(SP("theroomnextdoor"),S_,"La Chambre d’à côté (The Room Next Door)",2024,"Martha","It wasn’t all tragedy, life went on.","en","Tout n’était pas tragédie, la vie continuait.",["REFLECTIVE"],writers="Pedro Almodóvar"),
]
ITEMS+=[
B("Esperienza","Al val piò la pràtica che la gramàtica","La pratica vai più della grammatica","La pratique vaut plus que la grammaire.",["WRY"]),
B("Esperienza","Chi è stać a ca del diaol sa com’ as’ ghe stà","Chi è stato a casa del diavolo sa come ci si sta","Qui a été chez le diable sait comment on y vit.",["DARK","WRY"]),
B("Esperienza","Nissù nas maest","Nessuno nasce maestro","Personne ne naît maître.",["REFLECTIVE"]),
B("Casa","In ca sò la aca la fa stà ’l bò","In casa sua la vacca fa stare il bue","Chez elle, la vache fait obéir le bœuf.",["FUNNY"]),
B("Casa","Öna ca sensa èć l’è compàgn d’öna ca sensa tèć","Una casa senza vecchi è come una casa senza tetto","Une maison sans vieux est comme une maison sans toit.",["TENDER"]),
B("Avarizia","L’avaro l’è ’l piö poarèt de sto mond","Il più povero è l’avaro","L’avare est le plus pauvre de ce monde.",["IRONIC"]),
B("Avarizia","Nó s’ se porta dré negót","Di là non si porta nulla","On n’emporte rien avec soi.",["DARK"]),
]
