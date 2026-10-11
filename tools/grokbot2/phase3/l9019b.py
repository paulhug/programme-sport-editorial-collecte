def N(slug,q,author,fr,tones,**k):
    y=int(slug.split("/")[0]); u=f"https://www.nobelprize.org/prizes/economic-sciences/{slug}/speech/"
    return dict(url=u,stitle=f"{author} — Banquet speech, Sveriges Riksbank Prize in Economic Sciences {y} (NobelPrize.org)",
      rights="Discours du lauréat ; © The Nobel Foundation. Extrait court ; revue juridique requise avant toute diffusion.",prot=True,
      lang="en",q=q,author=author,work=f"Discours au banquet Nobel (sciences économiques) {y}",year=y,medium="discours",cats=["SCIENCE","ECONOMIE","DISCOURS"],tones=tones,fr=fr,
      level="transcription officielle en ligne (Fondation Nobel)",grade="A",ref=u,**k)
FI="https://www.franceinfo.fr/culture/cinema/40-plus-tard-les-dialogues-eternels-de-michel-audiard_7404184.html"
def A(q,film,year,tones):
    return dict(url=FI,stitle="franceinfo, « 40 ans plus tard, les dialogues éternels de Michel Audiard » (franceinfo.fr)",nature="secondary",
      rights="Dialogue de film protégé (Michel Audiard, mort en 1985) cité par la presse ; extrait très court, revue juridique requise.",prot=True,
      lang="fr",q=q,author="Michel Audiard (dialoguiste)",kind="fiction_quote",who=None,work=film,year=year,medium="film",cats=["CINEMA","HUMOUR"],tones=tones,fr=None,
      level="presse de référence (franceinfo) citant la réplique ; scénario ou film non contrôlé",grade="B",
      unc=["Personnage locuteur non vérifié dans le film ; attribution au dialoguiste et au film d’après franceinfo."])
ITEMS=[
N("1970/samuelson","You are the posterity we work for.","Paul A. Samuelson","Vous êtes la postérité pour laquelle nous travaillons.",["TENDER"],ctx="S’adressant aux étudiants présents au banquet."),
N("1972/hicks","Economics, at our end, if it is the more scientific end, is also the more uncomfortable end.","John R. Hicks","L’économie, à notre bout, si c’est le bout le plus scientifique, est aussi le bout le plus inconfortable.",["WRY"]),
N("1977/meade","Political Economy thus lies somewhere between the visions of Literature and the precisions of Natural Science.","James E. Meade","L’économie politique se situe ainsi quelque part entre les visions de la littérature et les précisions des sciences de la nature.",["REFLECTIVE"]),
N("1979/lewis","Pure science we can take as it comes, but much of applied science we have to make for ourselves.","W. Arthur Lewis","La science pure, nous pouvons la prendre comme elle vient, mais une grande part de la science appliquée, nous devons la faire nous-mêmes.",["SOLEMN"],ctx="À propos du tiers-monde."),
N("1976/friedman","Needless to say, the attention is flattering, but also corrupting.","Milton Friedman","Inutile de dire que cette attention est flatteuse, mais aussi corruptrice.",["WRY"]),
N("1987/solow","His confusions were worth more than other people’s certainties.","Robert M. Solow","Ses confusions valaient plus que les certitudes des autres.",["WRY","TENDER"],ctx="À propos de l’économiste Erik Lundberg."),
N("1989/haavelmo","If we warn against an economic set-back and get heard, the set-back may not materialize and we are called pessimists.","Trygve Haavelmo","Si nous mettons en garde contre un recul économique et que nous sommes entendus, le recul peut ne pas se produire et l’on nous traite de pessimistes.",["IRONIC"],native=False),
N("1991/coase","The task of economists is a humble one but nonetheless essential.","Ronald H. Coase","La tâche des économistes est modeste, mais néanmoins essentielle.",["REFLECTIVE"]),
N("1992/becker","Economics surely does not provide a romantic vision of life.","Gary S. Becker","L’économie n’offre assurément pas une vision romantique de la vie.",["WRY"]),
N("2009/williamson","Myopia, denial, and obfuscation are the enemy.","Oliver E. Williamson","La myopie, le déni et l’obscurcissement sont l’ennemi.",["SOLEMN"]),
N("2011/sargent","Many things that are desirable are not feasible.","Thomas J. Sargent","Bien des choses souhaitables ne sont pas réalisables.",["WRY"]),
N("2012/roth","Perhaps we not only stand on the shoulders of giants, but we are like acrobats in a giant human pyramid.","Alvin E. Roth","Peut-être ne sommes-nous pas seulement juchés sur des épaules de géants, mais sommes-nous comme des acrobates dans une gigantesque pyramide humaine.",["FUNNY","REFLECTIVE"]),
N("2017/thaler","Crucially, once we acknowledge that humans are fallible creatures, we can ask how to help them make better decisions.","Richard H. Thaler","Surtout, une fois admis que les humains sont des créatures faillibles, on peut se demander comment les aider à prendre de meilleures décisions.",["REFLECTIVE"]),
A("Deux intellectuels assis vont moins loin qu'une brute qui marche","Un taxi pour Tobrouk",1961,["FUNNY","IRONIC"]),
A("Un barbu, c'est un barbu, trois barbus, c'est des barbouzes","Les Barbouzes",1964,["FUNNY"]),
]
for it in ITEMS:
    if it.pop("native",True) is False: it.setdefault("unc",[]).append("Langue réellement prononcée non contrôlée : le texte en ligne peut être une traduction publiée par la Fondation Nobel.")
