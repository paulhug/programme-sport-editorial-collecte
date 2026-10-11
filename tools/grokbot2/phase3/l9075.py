exec(open("l9055.py").read().split("ITEMS=")[0])
def OS(q,fr,t,who,ctx=""):
    d=WS("ro","O scrisoare pierdută",q,fr,t,"Ion Luca Caragiale","O scrisoare pierdută (comédie, créée en 1884)",1884,"théâtre",["LITTERATURE","ROUMANIE","HUMOUR","SATIRE","POLITIQUE"],
      "Caragiale mort en 1912 : domaine public.","transcription ro.wikisource sans édition source identifiée ni fac-similé lié",grade="B",ctx=ctx,
      unc=[f"Réplique d’un personnage ({who}), pas une opinion de l’auteur.","Classée B : la page Wikisource n’indique pas l’édition transcrite ; formulation conforme à la tradition du texte mais non contrôlée sur une édition identifiée."])
    d["kind"]="fiction_quote"; d["who"]=who; return d
ITEMS=[
BC("VIII","esta amavel peregrina é o terror dos proprietarios.","cette aimable pèlerine est la terreur des propriétaires.",["FUNNY","IRONIC"],ctx="La Folie, qui occupe d’innombrables cerveaux et refuse d’en déménager."),
BC("XXXV","que a constituição... que a minha noiva... que o meu cavalo...","que la constitution... que ma fiancée... que mon cheval...",["ABSURD","IRONIC"],ctx="Les raisons que se donne Brás pour obéir à son père et entrer en politique."),
BC("CXXVIII","não continha nada, a não ser a ambição de ser ministro.","il ne contenait rien, sinon l’ambition d’être ministre.",["CYNICAL"],ctx="Lobo Neves et Brás, « comme deux bouteilles de naufragés »."),
BC("XXX","tive umas cócegas de ser pai.","j’eus comme une démangeaison d’être père.",["WRY","FUNNY"]),
BC("LIII","Há umas plantas que nascem e crescem depressa; outras são tardias e pecas.","Il y a des plantes qui naissent et croissent vite ; d’autres sont tardives et chétives.",["PHILOSOPHICAL"]),
BC("II","um emplasto anti-hypocondriaco, destinado a alliviar a nossa melancholica humanidade.","un emplâtre anti-hypocondriaque, destiné à soulager notre mélancolique humanité.",["ABSURD","IRONIC"]),
OS("Industria română e admirabilă, e sublimă, putem zice, dar lipsește cu desăvârșire.","L’industrie roumaine est admirable, sublime, pouvons-nous dire, mais elle fait totalement défaut.",["ABSURD","POLITICAL"],"Nae Cațavencu",ctx="Discours électoral."),
OS("eu pentru cine votez?","moi, pour qui je vote ?",["ABSURD","FUNNY"],"le Citoyen éméché (Cetățeanul turmentat)"),
OS("famelie mare, renumerație mică, după buget","famille nombreuse, rémunération petite, selon le budget",["FUNNY","CYNICAL"],"le policier Ghiță Pristanda",ctx="Leitmotiv de Pristanda (graphie fautive voulue : « famelie », « renumerație »)."),
]
