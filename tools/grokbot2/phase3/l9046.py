exec(open("l9016.py").read().split("\nITEMS=[")[0])
_B=B
def B(*a,xunc=None,**k):
    d=_B(*a,**k)
    if xunc: d["unc"]=d["unc"]+xunc
    return d
POL=("SERIE","POLICIER"); COM=("SERIE","HUMOUR"); NW="Scénariste non indiqué dans le PDF publié (BBC Writersroom)"
NWU0=["Nom du scénariste absent du document publié : champ auteur non vérifié."]
ITEMS=[
B("ashes-to-ashes-s1-ep2","Thank you, Miss Jean bloody Brodie.","Gene Hunt","Ashes to Ashes (série 1, épisode 2)",2008,"Merci, Miss Jean Brodie de mes deux.",["SARCASTIC","FUNNY"],"Ashley Pharoah",cats=POL),
B("ashes-to-ashes-s1-ep2","The correct answer to that question is “no, I didn’t”.","Gene Hunt","Ashes to Ashes (série 1, épisode 2)",2008,"La bonne réponse à cette question est « non, je ne l’ai pas fait ».",["DRY","FUNNY"],"Ashley Pharoah",cats=POL),
B("ashes-to-ashes-s1-ep2","I’ll buy a Jane Fonda video. Some pink leg-warmers.","Alex Drake","Ashes to Ashes (série 1, épisode 2)",2008,"Je vais acheter une cassette de Jane Fonda. Des jambières roses.",["FUNNY","IRONIC"],"Ashley Pharoah",cats=POL),
B("bodyguard-s1-ep4","You don’t normally wear a hat indoors.","Ella","Bodyguard (série 1, épisode 4)",2018,"D’habitude, tu ne portes pas de chapeau à l’intérieur.",["TENDER"],"Jed Mercurio",cats=POL),
B("bodyguard-s1-ep4","It keeps my head warm.","David Budd","Bodyguard (série 1, épisode 4)",2018,"Ça me tient la tête au chaud.",["DRY"],"Jed Mercurio",cats=POL),
B("bodyguard-s1-ep4","You’re their dad, Dave. You’ll always be their dad.","Vicky","Bodyguard (série 1, épisode 4)",2018,"Tu es leur père, Dave. Tu seras toujours leur père.",["TENDER"],"Jed Mercurio",cats=POL),
B("happy-valley-s1-ep4","I’ve got two left feet.","Richard","Happy Valley (série 1, épisode 4)",2014,"J’ai deux pieds gauches.",["SELF_DEPRECATING"],"Sally Wainwright",cats=POL),
B("happy-valley-s1-ep4","They do. The boys in blue.","Clare","Happy Valley (série 1, épisode 4)",2014,"Si, ils le font. Les gars en bleu.",["WRY"],"Sally Wainwright",cats=POL),
B("line-of-duty-s1-ep1-uk-tx-pp-script","Well, welcome to the Alamo.","Kate Fleming","Line of Duty (série 1, épisode 1)",2012,"Eh bien, bienvenue à Fort Alamo.",["WRY"],"Jed Mercurio",cats=POL),
B("line-of-duty-s1-ep1-uk-tx-pp-script","Nobody plays me.","Tony Gates","Line of Duty (série 1, épisode 1)",2012,"Personne ne se joue de moi.",["DEFIANT"],"Jed Mercurio",cats=POL),
B("line-of-duty-s1-ep1-uk-tx-pp-script","Looks like you've found your level Arnott.","Tony Gates","Line of Duty (série 1, épisode 1)",2012,"On dirait que tu as trouvé ton niveau, Arnott.",["SARCASTIC"],"Jed Mercurio",cats=POL),
B("the-night-manager-ep2","Drinking my wine, stealing my woman. Whatever next?","Richard Roper","The Night Manager (épisode 2)",2016,"Il boit mon vin, il me vole ma femme. Et quoi encore ?",["IRONIC","MENACING"],"David Farr (d’après John le Carré)",cats=("SERIE","ESPIONNAGE")),
B("the-night-manager-ep2","It’s marriage Jonathan. It’s not a state of bliss.","Angela Burr","The Night Manager (épisode 2)",2016,"C’est le mariage, Jonathan. Ce n’est pas un état de félicité.",["WRY","CYNICAL"],"David Farr (d’après John le Carré)",cats=("SERIE","ESPIONNAGE")),
B("the-night-manager-ep4","And I’d like a lobster salad.","Jed Marshall","The Night Manager (épisode 4)",2016,"Et je voudrais une salade de homard.",["DRY"],"David Farr (d’après John le Carré)",cats=("SERIE","ESPIONNAGE")),
B("the-night-manager-ep4","My god I think the boy’s got talent.","Richard Roper","The Night Manager (épisode 4)",2016,"Mon Dieu, je crois que le garçon a du talent.",["IRONIC"],"David Farr (d’après John le Carré)",cats=("SERIE","ESPIONNAGE")),
B("the-night-manager-ep4","I’d like to make a toast. To the lovers.","Corkoran","The Night Manager (épisode 4)",2016,"J’aimerais porter un toast. Aux amoureux.",["MENACING","IRONIC"],"David Farr (d’après John le Carré)",cats=("SERIE","ESPIONNAGE")),
B("years-and-years-ep4","I’ll have a crocodile sandwich and make it snappy.","Muriel Deacon","Years and Years (épisode 4)",2019,"Je prendrai un sandwich au crocodile, et que ça saute.",["FUNNY","WORDPLAY"],"Russell T Davies",cats=("SERIE","ANTICIPATION"),xunc=["Jeu de mots (snappy/crocodile) intraduisible littéralement."]),
B("years-and-years-ep4","The whole world is on fire.","Viv Rook","Years and Years (épisode 4)",2019,"Le monde entier est en feu.",["DARK"],"Russell T Davies",cats=("SERIE","ANTICIPATION")),
B("years-and-years-ep4","I love it. She’s a nightmare.","Edith Lyons","Years and Years (épisode 4)",2019,"J’adore. C’est un cauchemar.",["IRONIC"],"Russell T Davies",cats=("SERIE","ANTICIPATION")),
B("normal-people-ep3","You’ve got a look on you.","Lorraine","Normal People (épisode 3)",2020,"Tu en fais une tête.",["DRY","TENDER"],"Sally Rooney, Alice Birch",cats=("SERIE","DRAME")),
B("normal-people-ep3","Good for you. He doesn’t deserve you.","Lorraine","Normal People (épisode 3)",2020,"Tant mieux pour toi. Il ne te mérite pas.",["TENDER"],"Sally Rooney, Alice Birch",cats=("SERIE","DRAME")),
B("normal-people-ep3","She seems like a really good parent.","Marianne","Normal People (épisode 3)",2020,"Elle a l’air d’être une très bonne mère.",["TENDER"],"Sally Rooney, Alice Birch",cats=("SERIE","DRAME")),
B("the-mirror-and-the-light-episode-4","He’s frightened of me. I don't know why.","Thomas Cromwell","The Mirror and the Light (Wolf Hall, épisode 4)",2024,"Il a peur de moi. Je ne sais pas pourquoi.",["IRONIC","MENACING"],"Peter Straughan (d’après Hilary Mantel)",cats=("SERIE","HISTOIRE")),
B("the-mirror-and-the-light-episode-4","And of course, Gardiner’s right, God rot him.","Thomas Cromwell","The Mirror and the Light (Wolf Hall, épisode 4)",2024,"Et bien sûr, Gardiner a raison, que Dieu le pourrisse.",["CYNICAL","FUNNY"],"Peter Straughan (d’après Hilary Mantel)",cats=("SERIE","HISTOIRE")),
B("the-mirror-and-the-light-episode-4","There can be copies, majesty.","Hans Holbein","The Mirror and the Light (Wolf Hall, épisode 4)",2024,"On peut en faire des copies, Majesté.",["DRY"],"Peter Straughan (d’après Hilary Mantel)",cats=("SERIE","HISTOIRE")),
]
