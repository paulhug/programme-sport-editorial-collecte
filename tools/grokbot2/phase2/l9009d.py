def I(q,author,work,year,cats,tones,page,kind="fiction_quote",**k): return dict(lang="fr",page=page,q=q,author=author,work=work,year=year,cats=cats,tones=tones,kind=kind,**k)
L=["LITTERATURE"]; P=L+["POESIE"]; T=L+["THEATRE"]
ITEMS=[

I("Vous vous êtes donné la peine de naître, et rien de plus","Beaumarchais","Le Mariage de Figaro, V, 3",1784,T,["DEFIANT","IRONIC"],"?",must="Mariage de Figaro",who="Figaro",medium="théâtre"),
I("science sans conscience n’est que ruine de l’âme","François Rabelais","Pantagruel, VIII",1532,L+["SCIENCE"],["SOLEMN"],"?",must="Pantagruel",who="Gargantua"),
I("L’homme est né libre, et partout il est dans les fers","Jean-Jacques Rousseau","Du contrat social, I, 1",1762,L+["PHILOSOPHIE","POLITIQUE"],["SOLEMN"],"?",must="contrat social",kind="real_quote",medium="traité"),
I("Le bon sens est la chose du monde la mieux partagée","René Descartes","Discours de la méthode, I",1637,L+["PHILOSOPHIE"],["IRONIC"],"?",must="Discours de la méthode",kind="real_quote",medium="traité"),

I("Il pleure dans mon cœur Comme il pleut sur la ville","Paul Verlaine","Romances sans paroles, « Ariettes oubliées », III",1874,P,["MELANCHOLIC"],"?",must="Romances sans paroles",kind="real_quote",medium="poème"),
I("Le seul bien qui me reste au monde Est d’avoir quelquefois pleuré","Alfred de Musset","Tristesse",1840,P,["MELANCHOLIC"],"Tristesse (Musset)",kind="real_quote",medium="poème"),
I("Les sanglots longs Des violons De l’automne","Paul Verlaine","Chanson d’automne (Poèmes saturniens)",1866,P+["HISTOIRE"],["MELANCHOLIC"],"?",must="Poèmes saturniens",kind="real_quote",medium="poème"),
I("Rien ne pèse tant qu’un secret","Jean de La Fontaine","Les Femmes et le Secret (Fables, VIII, 6)",1678,L+["FABLE"],["WRY"],"?",must="Fables",kind="real_quote",medium="fable"),
I("On a souvent besoin d’un plus petit que soi","Jean de La Fontaine","Le Lion et le Rat (Fables, II, 11)",1668,L+["FABLE"],["REFLECTIVE"],"?",must="Fables",kind="real_quote",medium="fable"),
I("Patience et longueur de temps Font plus que force ni que rage","Jean de La Fontaine","Le Lion et le Rat (Fables, II, 11)",1668,L+["FABLE"],["REFLECTIVE"],"?",must="Fables",kind="real_quote",medium="fable"),
]
