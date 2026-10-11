import glob,os
U={}
for f in glob.glob("bbc/l_*.txt"):
    for u in open(f).read().split(): U[os.path.basename(u)[:-4]]=u
def B(pref,q,who,title,year,fr,tones,writers,medium="série télévisée",cats=("SERIE","HUMOUR"),**k):
    key=pref if pref in U else [b for b in U if b.startswith(pref)][0]; u=U[key]
    return dict(url=u,stitle=f"{title} — scénario publié par BBC Writersroom ({key})",rights="Œuvre protégée ; scénario mis à disposition par la BBC (Writersroom) pour lecture. Extrait très court ; revue juridique requise avant toute diffusion.",
      prot=True,lang="en",q=q,author=writers,who=who,who_v=True,kind="fiction_quote",work=title,year=year,medium=medium,cats=list(cats),tones=tones,fr=fr,
      level="scénario publié (BBC Writersroom) ; version diffusée non contrôlée",grade="A",
      unc=["Texte du scénario de tournage/diffusion publié ; la réplique peut différer légèrement à l’écran.","Traduction française de travail, non issue du doublage ou du sous-titrage officiel."],ref=u,**k)
F="film"
ITEMS=[
B("sherlock-s1-ep1","I’m not a psychopath, Anderson - I’m a high-functioning sociopath. Do your research!","Sherlock Holmes","Sherlock — A Study in Pink",2010,"Je ne suis pas un psychopathe, Anderson, je suis un sociopathe de haut niveau. Renseignez-vous !",["ARROGANT","WITTY"],"Steven Moffat",cats=("SERIE","POLICIER")),
B("sherlock-s1-ep1","Afghanistan or Iraq?","Sherlock Holmes","Sherlock — A Study in Pink",2010,"Afghanistan ou Irak ?",["DRY"],"Steven Moffat",cats=("SERIE","POLICIER")),
B("ashes-to-ashes-s1-ep1","Fire up the Quattro.","Gene Hunt","Ashes to Ashes (série 1, épisode 1)",2008,"Démarre la Quattro.",["SWAGGER","FUNNY"],"Matthew Graham",cats=("SERIE","POLICIER")),
B("life-on-mars-s1-ep1","I had an accident and then I woke up 32 years in the past.","Sam Tyler","Life on Mars (série 1, épisode 1)",2006,"J’ai eu un accident et je me suis réveillé trente-deux ans dans le passé.",["ABSURD"],"Matthew Graham",cats=("SERIE","SCIENCE-FICTION")),
B("happy-valley-s1-ep1","I’m Catherine, by the way. I’m forty-seven, I’m divorced,","Catherine Cawood","Happy Valley (série 1, épisode 1)",2014,"Je m’appelle Catherine, au fait. J’ai quarante-sept ans, je suis divorcée,",["DRY","WRY"],"Sally Wainwright",cats=("SERIE","POLICIER")),
B("peaky-blinders-s1-ep1","Keep your eyes open and your mouth shut.","Thomas Shelby","Peaky Blinders (série 1, épisode 1)",2013,"Garde les yeux ouverts et la bouche fermée.",["MENACING"],"Steven Knight",cats=("SERIE","HISTOIRE")),
B("killing-eve-s1-ep1","Did you think I was dead?","Villanelle","Killing Eve (série 1, épisode 1)",2018,"Tu me croyais morte ?",["MENACING","PLAYFUL"],"Phoebe Waller-Bridge",cats=("SERIE","THRILLER")),
B("motherland-pilot","I’d love to eat a walnut.","Julia","Motherland (pilote)",2016,"J’adorerais manger une noix.",["ABSURD","FUNNY"],"Graham Linehan, Sharon Horgan, Helen Linehan, Holly Walsh"),
B("outnumbered-s1-ep2","Vegetarians eat up all their vegetables…the clue’s in the word.","Mum (Sue)","Outnumbered (série 1, épisode 2)",2007,"Les végétariens mangent tous leurs légumes… c’est dans le mot.",["FUNNY"],"Guy Jenkin, Andy Hamilton"),
B("rev-s1-ep6","It’s just a bit of fun Alex. It’s digital religion.","L’archidiacre Robert","Rev. (série 1, épisode 6)",2010,"C’est juste pour rire, Alex. C’est de la religion numérique.",["IRONIC","FUNNY"],"James Wood"),
B("detectorists-s1-ep2","These are modern. Look brand new. They’re a pain in the arse.","Lance","Detectorists (série 1, épisode 2)",2014,"Ils sont modernes. Tout neufs. C’est une plaie.",["DRY","FUNNY"],"Mackenzie Crook"),
B("detectorists-s1-ep2","I might lay down a harmony.","Andy","Detectorists (série 1, épisode 2)",2014,"Je pourrais ajouter une harmonie.",["DRY","FUNNY"],"Mackenzie Crook"),
B("pride","This is a first, this - having men on the dance floor.","Gail","Pride",2014,"Ça, c’est une première : des hommes sur la piste de danse.",["FUNNY","TENDER"],"Stephen Beresford",medium=F,cats=("CINEMA","HISTOIRE")),
B("brooklyn","She’s not laughing, Tony. I think it’s too late. She’s a Yanks fan.","Frankie","Brooklyn",2015,"Elle ne rit pas, Tony. Je crois qu’il est trop tard. Elle supporte les Yankees.",["FUNNY"],"Nick Hornby",medium=F,cats=("CINEMA","SPORT")),
B("years-and-years-ep1","He did it. Donald Trump did it. His final days of office.","Edith","Years and Years (épisode 1)",2019,"Il l’a fait. Donald Trump l’a fait. Ses derniers jours au pouvoir.",["DARK"],"Russell T Davies",cats=("SERIE","SCIENCE-FICTION")),
B("the-night-manager-ep1","Well I adore it and I’m bloody sophisticated!","Corkoran","The Night Manager (épisode 1)",2016,"Eh bien moi je l’adore, et je suis sacrément raffiné !",["FUNNY","ARROGANT"],"David Farr",cats=("SERIE","THRILLER")),
B("the-mirror-and-the-light-episode-1","I’m not going to go before the bridegroom in mourning.","Thomas Cromwell","Wolf Hall: The Mirror and the Light (épisode 1)",2024,"Je ne vais pas me présenter devant le marié en deuil.",["DRY"],"Peter Straughan",cats=("SERIE","HISTOIRE")),
B("normal-people-ep1","Nope. I know what I don’t want to study and that’s about it.","Connell","Normal People (épisode 1)",2020,"Non. Je sais ce que je ne veux pas étudier, et c’est à peu près tout.",["WRY"],"Sally Rooney, Alice Birch",cats=("SERIE","DRAME")),
B("inside-no9-s1-ep1","Dressed up? She looks like ‘Feed the Birds’.","Stu","Inside No. 9 — Sardines",2014,"Habillée ? On dirait « Feed the Birds ».",["FUNNY","MEAN"],"Steve Pemberton, Reece Shearsmith"),
B("what-we-did","We can’t bloody turn right, ‘cos there is no bloody right turn.","Doug","What We Did on Our Holiday",2014,"On ne peut pas tourner à droite, bon sang, parce qu’il n’y a pas de virage à droite, bon sang.",["FUNNY"],"Guy Jenkin, Andy Hamilton",medium=F,cats=("CINEMA","HUMOUR")),
B("what-we-did","We won't eat Grandad's… just in case.","Mickey","What We Did on Our Holiday",2014,"On ne mangera pas celles de papi… au cas où.",["FUNNY","DARK"],"Guy Jenkin, Andy Hamilton",medium=F,cats=("CINEMA","HUMOUR")),
B("an-education-nick","Is that why you suddenly speak French for no reason?","Helen","An Education",2009,"C’est pour ça que tu parles soudain français sans raison ?",["FUNNY"],"Nick Hornby",medium=F,cats=("CINEMA","DRAME")),
B("rye-lane","I could actually murder a Ceviche.","Tabby","Rye Lane",2023,"Je tuerais pour un ceviche.",["FUNNY"],"Nathan Bryon, Tom Melia",medium=F,cats=("CINEMA","HUMOUR")),
B("in-the-loop","Well, personally, I think that war is unforeseeable.","Simon Foster","In the Loop",2009,"Eh bien, personnellement, je pense que la guerre est imprévisible.",["IRONIC","FUNNY"],"Armando Iannucci, Jesse Armstrong, Simon Blackwell, Tony Roche",medium=F,cats=("CINEMA","POLITIQUE")),
B("line-of-duty-s1-ep1","DCI Gates, Superintendant Hastings. Like the Battle.","Ted Hastings","Line of Duty (série 1, épisode 1)",2012,"Inspecteur principal Gates, commissaire Hastings. Comme la bataille.",["DRY"],"Jed Mercurio",cats=("SERIE","POLICIER")),
B("the-power-of-the-dog","x","x","x",2021,"x",[],"x",medium=F),
]
ITEMS=[i for i in ITEMS if i["q"]!="x"]
ITEMS+=[
B("sherlock-s1-ep3","I will burn the heart out of you.","Jim Moriarty","Sherlock — The Great Game",2010,"Je te brûlerai le cœur.",["MENACING"],"Mark Gatiss",cats=("SERIE","POLICIER")),
B("sherlock-s1-ep3","I am reliably informed I don’t have one.","Sherlock Holmes","Sherlock — The Great Game",2010,"On m’a assuré de source sûre que je n’en ai pas.",["DRY","WITTY"],"Mark Gatiss",cats=("SERIE","POLICIER"),ctx="Réponse à Moriarty, qui menace de lui « brûler le cœur »."),
B("sherlock-christmas","Which is it today - morphine or cocaine?","John Watson","Sherlock — The Abominable Bride",2016,"C’est quoi aujourd’hui : morphine ou cocaïne ?",["WRY"],"Mark Gatiss, Steven Moffat",cats=("SERIE","POLICIER")),
B("luther-s1-ep1","Well. That must get monotonous. For someone as brilliant as you.","Alice Morgan","Luther (série 1, épisode 1)",2010,"Eh bien. Ça doit devenir monotone. Pour quelqu’un d’aussi brillant que vous.",["MENACING","IRONIC"],"Neil Cross",cats=("SERIE","POLICIER")),
B("bodyguard-s1-ep2","How do you know the name of my kids’ school?","David Budd","Bodyguard (série 1, épisode 2)",2018,"Comment connaissez-vous le nom de l’école de mes enfants ?",["TENSE"],"Jed Mercurio",cats=("SERIE","THRILLER")),
]
