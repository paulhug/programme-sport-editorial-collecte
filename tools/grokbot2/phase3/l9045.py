exec(open("l9016.py").read().split("\nITEMS=[")[0])
_B=B
def B(*a,xunc=None,**k):
    d=_B(*a,**k)
    if xunc: d["unc"]=d["unc"]+xunc
    return d
POL=("SERIE","POLICIER"); COM=("SERIE","HUMOUR"); NW="Scénariste non indiqué dans le PDF publié (BBC Writersroom)"
NWU0=["Nom du scénariste absent du document publié : champ auteur non vérifié."]
ITEMS=[
B("bodyguard-s1-ep1","Let’s not get divorced yet.","David Budd","Bodyguard (série 1, épisode 1)",2018,"Ne divorçons pas tout de suite.",["WRY","TENDER"],"Jed Mercurio",cats=POL),
B("bodyguard-s1-ep1","Can’t you call your monkey off? Throw him some nuts.","Roger Penhaligon","Bodyguard (série 1, épisode 1)",2018,"Vous ne pouvez pas rappeler votre singe ? Jetez-lui des cacahuètes.",["CYNICAL","FUNNY"],"Jed Mercurio",cats=POL),
B("bodyguard-s1-ep1","Is there a point to this conversation?","Julia Montague","Bodyguard (série 1, épisode 1)",2018,"Cette conversation a-t-elle un but ?",["DRY"],"Jed Mercurio",cats=POL),
B("bodyguard-s1-ep3","We’re not handling this very well, are we?","Julia Montague","Bodyguard (série 1, épisode 3)",2018,"Nous ne gérons pas très bien la situation, n’est-ce pas ?",["WRY"],"Jed Mercurio",cats=POL),
B("bodyguard-s1-ep3","The final decision comes from well above my pay grade.","David Budd","Bodyguard (série 1, épisode 3)",2018,"La décision finale se prend bien au-dessus de mon échelon.",["DRY","IRONIC"],"Jed Mercurio",cats=POL),
B("detectorists-s1-ep1","You can’t nearly get an answer right.","Andy","Detectorists (série 1, épisode 1)",2014,"On ne peut pas presque avoir la bonne réponse.",["DEADPAN","FUNNY"],"Mackenzie Crook",cats=COM),
B("detectorists-s1-ep1","I knew that before it was on QI.","Lance","Detectorists (série 1, épisode 1)",2014,"Je le savais avant que ce soit dans QI.",["FUNNY","DEADPAN"],"Mackenzie Crook",cats=COM),
B("detectorists-s1-ep1","She left you for the manager of Pizza Hut.","Andy","Detectorists (série 1, épisode 1)",2014,"Elle t’a quitté pour le gérant du Pizza Hut.",["FUNNY","CYNICAL"],"Mackenzie Crook",cats=COM),
B("happy-valley-s1-ep2","You’re getting too bloody old for this Catherine, love.","Catherine Cawood","Happy Valley (série 1, épisode 2)",2014,"Tu deviens bien trop vieille pour ça, Catherine, ma belle.",["WRY","SELF_DEPRECATING"],"Sally Wainwright",cats=POL),
B("happy-valley-s1-ep2","It takes all sorts, doesn’t it?","Clare","Happy Valley (série 1, épisode 2)",2014,"Il faut de tout pour faire un monde, hein ?",["WRY"],"Sally Wainwright",cats=POL),
B("happy-valley-s1-ep2","Good Lord, what’ve you done to your eye?","Ros","Happy Valley (série 1, épisode 2)",2014,"Grand Dieu, qu’est-ce que tu as fait à ton œil ?",["FUNNY"],"Sally Wainwright",cats=POL),
B("life-on-mars-s1-ep4","At least it would have been a warm death.","Gene Hunt","Life on Mars (série 1, épisode 4)",2006,"Au moins, ça aurait été une mort au chaud.",["DARK","FUNNY"],NW,cats=POL,xunc=NWU0),
B("life-on-mars-s1-ep4","It’s not all badminton and golf in Hyde, eh?","Gene Hunt","Life on Mars (série 1, épisode 4)",2006,"Ce n’est pas que badminton et golf à Hyde, hein ?",["IRONIC"],NW,cats=POL,xunc=NWU0),
B("life-on-mars-s1-ep4","That “thing” is a Halapeno chilli.","Sam Tyler","Life on Mars (série 1, épisode 4)",2006,"Ce « truc », c’est un piment jalapeño.",["FUNNY","DEADPAN"],NW,cats=POL,xunc=NWU0),
B("luther-s1-ep4","That’s a lot of anger you’ve got stored up, there.","John Luther","Luther (série 1, épisode 4)",2010,"Ça fait beaucoup de colère accumulée, tout ça.",["DRY"],"Neil Cross",cats=POL),
B("luther-s1-ep4","I was young and stupid - but not that young and not that stupid.","Linda","Luther (série 1, épisode 4)",2010,"J’étais jeune et bête, mais pas si jeune et pas si bête.",["WRY"],"Neil Cross",cats=POL),
B("made-in-dagenham","Everyone’s got a weak spot. You just gotta find it.","Tooley","Made in Dagenham",2010,"Tout le monde a un point faible. Il suffit de le trouver.",["CYNICAL"],"William Ivory",medium="film",cats=("CINEMA","HISTOIRE")),
B("made-in-dagenham","I thought Boris Karloff was scary.","Brenda","Made in Dagenham",2010,"Je trouvais Boris Karloff effrayant.",["FUNNY"],"William Ivory",medium="film",cats=("CINEMA","HUMOUR")),
B("peaky-blinders-s2-ep1","Then be careful of hate. It is not a good master.","Winston Churchill (personnage)","Peaky Blinders (série 2, épisode 1)",2014,"Alors méfiez-vous de la haine. Ce n’est pas un bon maître.",["REFLECTIVE"],"Steven Knight",cats=("SERIE","HISTOIRE")),
B("peaky-blinders-s2-ep1","Vengeance is not your lord.","Grace","Peaky Blinders (série 2, épisode 1)",2014,"La vengeance n’est pas ton seigneur.",["SOLEMN"],"Steven Knight",cats=("SERIE","HISTOIRE")),
B("peaky-blinders-s2-ep1","I am horrible at faces...","Winston Churchill (personnage)","Peaky Blinders (série 2, épisode 1)",2014,"Je suis nul pour les visages…",["WRY","FUNNY"],"Steven Knight",cats=("SERIE","HISTOIRE")),
B("people-just-do-nothing-s1-ep3","Sometimes it’s mixed with desperation. Those ones are even better.","Chabuddy G","People Just Do Nothing (série 1, épisode 3)",2014,"Parfois c’est mélangé à du désespoir. Ceux-là sont encore meilleurs.",["ABSURD","FUNNY"],"Steve Stamp, Allan Mustafa",cats=COM),
B("people-just-do-nothing-s1-ep3","You could crack walnuts with them!","Carol","People Just Do Nothing (série 1, épisode 3)",2014,"On pourrait casser des noix avec !",["FUNNY"],"Steve Stamp, Allan Mustafa",cats=COM),
B("people-just-do-nothing-s1-ep3","There’s good news and there’s bad news.","Beats","People Just Do Nothing (série 1, épisode 3)",2014,"Il y a une bonne et une mauvaise nouvelle.",["DEADPAN"],"Steve Stamp, Allan Mustafa",cats=COM),
B("rev-s2-ep6","I couldn’t work out whether she’s a person or a pet.","L’archidiacre (Robert)","Rev. (série 2, épisode 6)",2011,"Je n’arrivais pas à savoir si c’était une personne ou un animal de compagnie.",["FUNNY","DRY"],"James Wood",cats=COM),
B("rev-s2-ep6","I’ve been resisting this Call, and resisting. I’m like Moses that way.","Nigel","Rev. (série 2, épisode 6)",2011,"Je résiste à cet Appel, et je résiste. Je suis comme Moïse, de ce point de vue.",["FUNNY","ABSURD"],"James Wood",cats=COM),
B("spooks-s6-ep1","Ah, Madame Bovary. It’s all boredom and adultery, isn’t it?","Adam Carter","Spooks (série 6, épisode 1)",2007,"Ah, Madame Bovary. Ce n’est qu’ennui et adultère, non ?",["WRY","CYNICAL"],NW,cats=("SERIE","ESPIONNAGE"),xunc=NWU0),
B("spooks-s6-ep1","Nobody’s getting close. It’s like Area 51 round there.","Adam Carter","Spooks (série 6, épisode 1)",2007,"Personne ne s’approche. C’est comme la zone 51 là-bas.",["WRY"],NW,cats=("SERIE","ESPIONNAGE"),xunc=NWU0),
]
