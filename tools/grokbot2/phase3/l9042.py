exec(open("wsh.py").read())
DA=lambda c,q,fr,t:WS("en",f"On the Origin of Species (1859)/Chapter {c}",q,fr,t,"Charles Darwin",f"On the Origin of Species, 1re éd. (Murray, Londres, 1859), chapitre {c}",1859,"livre",["SCIENCES","HISTOIRE"],
  "Darwin mort en 1882, édition 1859 : domaine public.","transcription en.wikisource de la 1re édition (1859), liée au fac-similé ; fac-similé non contrôlé")
def SX(v,q,t,author="Madame de Sévigné",letter="",ctx="",unc=None):
    return WS("fr",f"Lettres de Madame de Sévigné/Édition Monmerqué/Volume {v}/Texte entier",q,None,t,author,f"Lettres de Madame de Sévigné (éd. Monmerqué, Hachette, Les Grands Écrivains de la France), volume {v}, {letter}",1680,"lettre",["CORRESPONDANCE","LITTERATURE","HISTOIRE"],
      "Auteurs du XVIIe siècle, édition XIXe s. : domaine public.","transcription Wikisource de l’édition Monmerqué (Hachette, 1862-1866) ; fac-similé non contrôlé",ctx=ctx,
      unc=["Auteur vérifié par l’en-tête de lettre de l’édition (« "+letter+" »)."]+(unc or []))
ITEMS=[
DA("IV","nature follows what may be called a simultaneous rotation.","la nature pratique ce qu’on peut appeler une rotation simultanée.",["REFLECTIVE"]),
DA("IV","at last choose the most attractive partner.","finissent par choisir le partenaire le plus séduisant.",["WRY","FUNNY"]),
DA("V","there is no greater anomaly in nature than a bird that cannot fly","il n’y a pas de plus grande anomalie dans la nature qu’un oiseau qui ne peut pas voler",["WRY","ABSURD"]),
DA("VI","a crowd of difficulties will have occurred to the reader.","une foule de difficultés se seront présentées au lecteur.",["WRY","IRONIC"]),
DA("VI","The crust of the earth is a vast museum","La croûte terrestre est un vaste musée",["REFLECTIVE"]),
DA("VII","no animal is more difficult to tame than the young of the wild rabbit","aucun animal n’est plus difficile à apprivoiser que le petit du lapin sauvage",["WRY","FUNNY"]),
DA("IX","a history of the world imperfectly kept, and written in a changing dialect","une histoire du monde imparfaitement tenue, et écrite dans un dialecte changeant",["REFLECTIVE"]),
DA("XI","I believe, as was remarked in the last chapter, in no law of necessary development.","Je ne crois, comme je l’ai remarqué au chapitre précédent, à aucune loi de développement nécessaire.",["REFLECTIVE"]),
SX(4,"Sottes gens, sotte besogne : il faut en revenir là.",["CYNICAL","FUNNY"],letter="432. — De Madame de Sévigné à Madame de Grignan"),
SX(4,"Un poltron et un sot, comme vous dites, vous donneroient bien moins d’affaires.",["CYNICAL","IRONIC"],letter="438. — De Madame de Sévigné à Madame de Grignan"),
SX(5,"Il ne faut qu’un moment pour penser, et il faut du temps pour écrire.",["WRY"],author="Roger de Bussy-Rabutin",letter="694. — Du comte de Bussy Rabutin à Madame de Sévigné"),
SX(5,"les chiens de visages que j’y vois.",["FUNNY","CYNICAL"],letter="651. — De Madame de Sévigné à Madame de Grignan",ctx="À propos des curistes de Vichy."),
SX(6,"J’admire comme il passe, ce temps, quoique avec bien des inquiétudes et bien de l’ennui.",["REFLECTIVE"],letter="796. — De Madame de Sévigné à Madame de Grignan"),
SX(7,"Enfin je suis contente, et je vous assure qu’il faut peu pour me contenter.",["WRY"],letter="868. — De Madame de Sévigné à Madame de Grignan"),
SX(7,"N’êtes-vous pas toujours belle et grasse ?",["FUNNY"],letter="977. — De Madame de Sévigné à Madame de Grignan"),
SX(8,"Il faudroit n’avoir jamais été à la campagne, pour ignorer la signification du mot de glaner.",["WRY"],letter="1687. De Madame de Sévigné"),
SX(10,"C’est ainsi qu’est fait le monde, ce monde que nous voulons toujours aimer.",["REFLECTIVE","CYNICAL"],author="Madame de Coulanges",letter="1400. — De Madame de Coulanges à Madame de Sévigné"),
SX(10,"L’abbé Têtu est toujours fort extraordinaire",["FUNNY","IRONIC"],author="Philippe-Emmanuel de Coulanges",letter="1379. — De Coulanges à Madame de Sévigné"),
]
