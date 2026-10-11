import json
UR={l.split("|")[0]:l.strip().split("|")[1] for l in open("ely/urls.txt")}
def E(k,q,author,title,year,tones,ctx="",**kw):
    u=UR[k]
    return dict(url=u,stitle=f"{title} — site officiel de la présidence de la République (elysee.fr)",rights="Discours présidentiel ; texte publié par la présidence de la République. Auteur mort depuis moins de 70 ans ou vivant : extrait court, revue juridique requise.",prot=True,
      lang="fr",q=q,author=author,work=title,year=year,medium="discours",cats=["HISTOIRE","DISCOURS","POLITIQUE"],tones=tones,fr=None,ctx=ctx,
      level="transcription officielle en ligne (présidence de la République, « seul le prononcé fait foi »)",grade="A",**kw)
G="https://www.gutenberg.org/cache/epub/44866/pg44866.txt"
def H(q,fr,lang,dial,tones,n):
    return dict(url=G,stitle="Lafcadio Hearn, « Gombo Zhèbes ». Little Dictionary of Creole Proverbs (New York, Coleman, 1885) — Project Gutenberg n° 44866",
      rights="Ouvrage de 1885, domaine public.",prot=False,lang=lang,q=q,author=None,kind="proverb",work=f"Proverbe créole ({dial}), recueilli par Lafcadio Hearn, n° {n}",year=1885,medium="proverbe",
      cats=["PROVERBE","CREOLE"],tones=tones,fr=fr,trby="Lafcadio Hearn — glose française publiée dans Gombo Zhèbes (1885)",trnote="Traduction française attestée : glose de Hearn imprimée dans l’ouvrage (pas une traduction de Grok Bot 2).",
      level="transcription Project Gutenberg d’une édition imprimée de 1885 ; fac-similé non contrôlé",grade="A",ctx=f"Indication de dialecte donnée par Hearn : {dial}.",
      unc=["Hearn précise que l’indication de dialecte ne signifie pas l’origine du proverbe."])
ITEMS=[
E("chirac1995","la folie criminelle de l'occupant a été secondée par des Français, par l'Etat français","Jacques Chirac","Allocution sur la responsabilité de l’État français dans la déportation des Juifs (Vel d’Hiv), 16 juillet 1995",1995,["SOLEMN"]),
E("chirac1995","Cette France n'a jamais été à Vichy.","Jacques Chirac","Allocution sur la responsabilité de l’État français dans la déportation des Juifs (Vel d’Hiv), 16 juillet 1995",1995,["SOLEMN"],ctx="À propos de la France des Justes et de la France libre."),
E("chirac2002","Notre maison brûle et nous regardons ailleurs.","Jacques Chirac","Déclaration au Sommet mondial du développement durable, Johannesburg, 2 septembre 2002",2002,["SOLEMN","OMINOUS"]),
E("chirac2002","Elle souffre de mal-développement, au Nord comme au Sud, et nous sommes indifférents.","Jacques Chirac","Déclaration au Sommet mondial du développement durable, Johannesburg, 2 septembre 2002",2002,["SOLEMN"],ctx="« Elle » : l’humanité."),
E("chirac2007","ne composez jamais avec l'extrémisme, le racisme, l'antisémitisme ou le rejet de l'autre","Jacques Chirac","Déclaration télévisée du 11 mars 2007",2007,["SOLEMN"]),
E("chirac2007","C'est un poison.","Jacques Chirac","Déclaration télévisée du 11 mars 2007",2007,["SOLEMN"],ctx="À propos de l’extrémisme."),
E("mitt1995","le nationalisme, c'est la guerre !","François Mitterrand","Discours devant le Parlement européen, Strasbourg, 17 janvier 1995",1995,["SOLEMN","OMINOUS"]),
E("mitt1995","La guerre ce n'est pas seulement le passé, cela peut être notre avenir","François Mitterrand","Discours devant le Parlement européen, Strasbourg, 17 janvier 1995",1995,["OMINOUS"]),
E("mitt1995b","Je suis plus agnostique qu'autre chose, mais je crois aux forces de l'esprit","François Mitterrand","Entretien du 19 janvier 1995 (PDF, elysee.fr)",1995,["REFLECTIVE"],ctx="Il commente la formule finale de ses vœux du 31 décembre 1994."),
E("macron2020","Nous sommes en guerre, en guerre sanitaire, certes","Emmanuel Macron","Adresse aux Français, 16 mars 2020",2020,["SOLEMN"]),
E("macron2018","Car la France aime Simone VEIL.","Emmanuel Macron","Hommage solennel de la Nation à Simone Veil au Panthéon, 1er juillet 2018",2018,["TENDER"]),
E("macron2018","Votre œuvre Madame fut grande","Emmanuel Macron","Hommage solennel de la Nation à Simone Veil au Panthéon, 1er juillet 2018",2018,["SOLEMN"]),
E("macron2024","Robert Badinter, la République faite homme.","Emmanuel Macron","Hommage national à Robert Badinter, 14 février 2024",2024,["SOLEMN"]),
E("macron2024","Une vie tombée parce que la justice, alors, tuait.","Emmanuel Macron","Hommage national à Robert Badinter, 14 février 2024",2024,["DARK"]),
E("hollande2015","Parce qu'ils n'ont jamais peur, jamais peur de défendre la liberté.","François Hollande","Hommage à Brossolette, Geneviève de Gaulle-Anthonioz, Tillion et Zay au Panthéon, 27 mai 2015",2015,["HEROIC"]),
E("hollande2015","La France vient de loin.","François Hollande","Hommage à Brossolette, Geneviève de Gaulle-Anthonioz, Tillion et Zay au Panthéon, 27 mai 2015",2015,["SOLEMN"]),
H("Joué épis chien ou trappé pice.","Jouez avec les chiens, vous aurez des puces.","gcf","Martinique",["WRY"],152),
H("Tig mò, chien ka prend pays.","Quand le tigre est mort, le chien prend le pays.","gcf","Martinique",["IRONIC"],314),

H("Bon bagout çappe la vie.","Bon bagou sauve la vie.","mfe","Maurice",["FUNNY"],25),
H("Chien jappé li pas mordé.","Le chien qui jappe ne mord pas.","lou","Louisiane",["WRY"],89),
]
