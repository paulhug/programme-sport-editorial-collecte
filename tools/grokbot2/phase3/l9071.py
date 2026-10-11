exec(open("l9024.py").read().split("\nAN=")[0])
SP=lambda s:f"https://www.sonyclassics.com/assets/screenplays/{s}/{s}-screenplay.pdf"
S_="Sony Pictures Classics"
TF=SP("thefather"); TC=SP("theclimb")
WF="Florian Zeller et Christopher Hampton (d’après la pièce « Le Père » de Florian Zeller)"; WC="Michael Covino et Kyle Marvin"
ITEMS=[
F(TF,S_,"The Father",2020,"Anthony","You live in my flat? That’s the best yet.","en","Vous habitez dans mon appartement ? Ça, c’est la meilleure.",["IRONIC","DARK"],writers=WF,ctx="Face à un inconnu installé chez lui."),
F(TF,S_,"The Father",2020,"Anthony","Paris, they don’t even speak English.","en","Paris, ils ne parlent même pas anglais.",["FUNNY","CYNICAL"],writers=WF,ctx="Devant la médecin, à propos du départ de sa fille."),
F(TF,S_,"The Father",2020,"Anthony","How could I forget? You never stop talking about it.","en","Comment pourrais-je oublier ? Tu n’arrêtes pas d’en parler.",["WRY","DARK"],writers=WF),
F(TC,S_,"The Climb",2019,"Kyle","You’re like a real life Judas.","en","Tu es comme un Judas en vrai.",["FUNNY"],writers=WC,ctx="Son meilleur ami vient d’avouer avoir couché avec sa fiancée."),
F(TC,S_,"The Climb",2019,"Mike","I think it's the french word for fancy water bottle.","en","Je crois que c’est le mot français pour « gourde de luxe ».",["ABSURD","FUNNY"],writers=WC),
F(TC,S_,"The Climb",2019,"Mike","I'm repairing a bike Gary. This isn't McDonalds.","en","Je répare un vélo, Gary. On n’est pas chez McDonald’s.",["FUNNY","CYNICAL"],writers=WC),
]
