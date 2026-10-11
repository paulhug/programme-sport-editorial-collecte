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
P="série télévisée"
C=("SERIE","HUMOUR"); POL=("SERIE","POLICIER"); TH=("SERIE","THRILLER"); SF=("SERIE","SCIENCE-FICTION"); HI=("SERIE","HISTOIRE")
ITEMS=[
B("happy-valley-s1-ep3","I want my daughter.","Nevison Gallagher","Happy Valley (série 1, épisode 3)",2014,"Je veux ma fille.",["DESPERATE"],"Sally Wainwright",cats=POL),
B("luther-s1-ep2","This really isn’t the day.","John Luther","Luther (série 1, épisode 2)",2010,"Ce n’est vraiment pas le jour.",["WEARY"],"Neil Cross",cats=POL),
B("luther-s1-ep3","What I’m saying is, do I smell like I’ve been smoking marijuana?","Benny Silver","Luther (série 1, épisode 3)",2010,"Ce que je veux dire, c’est : est-ce que je sens comme si j’avais fumé de la marijuana ?",["FUNNY"],"Neil Cross",cats=POL),
B("line-of-duty-s1-ep2-uk","Cause if you want out son, there's plenty in line.","Tony Gates","Line of Duty (série 1, épisode 2)",2012,"Parce que si tu veux partir, fiston, il y a du monde qui attend.",["MENACING"],"Jed Mercurio",cats=POL),
B("line-of-duty-s1-ep3-uk","I was acting on apparently reliable information.","Steve Arnott","Line of Duty (série 1, épisode 3)",2012,"J’agissais sur la foi d’informations apparemment fiables.",["DRY"],"Jed Mercurio",cats=POL),
B("the-night-manager-ep3","Life’s good. Love was never my specialty.","Steadman","The Night Manager (épisode 3)",2016,"La vie est belle. L’amour n’a jamais été ma spécialité.",["WRY"],"David Farr",cats=TH),
B("the-night-manager-ep3","Welcome to the family Andrew.","Richard Roper","The Night Manager (épisode 3)",2016,"Bienvenue dans la famille, Andrew.",["MENACING"],"David Farr",cats=TH),
B("years-and-years-ep2","The online bank’s gone down. Must be everyone.","Stephen Lyons","Years and Years (épisode 2)",2019,"La banque en ligne est tombée. Ça doit être pour tout le monde.",["OMINOUS"],"Russell T Davies",cats=SF),
B("years-and-years-ep2","I think that alcohol needs a bit of work.","Bethany Bisme-Lyons","Years and Years (épisode 2)",2019,"Je crois que l’alcool demande encore un peu de travail.",["FUNNY"],"Russell T Davies",cats=SF),
B("years-and-years-ep3","We’re okay, aren’t we? It’s gonna work, isn’t it?","Daniel Lyons","Years and Years (épisode 3)",2019,"On va bien, hein ? Ça va marcher, n’est-ce pas ?",["ANXIOUS"],"Russell T Davies",cats=SF),
B("outnumbered-s2-ep1","Is it like a very big naughty step?","Karen","Outnumbered (série 2, épisode 1)",2008,"C’est comme une très grande marche de punition ?",["FUNNY"],"Guy Jenkin, Andy Hamilton"),
B("outnumbered-s3-ep3","Erm… why does an astronaut need to know how to throw?","Dad (Pete)","Outnumbered (série 3, épisode 3)",2010,"Euh… pourquoi un astronaute aurait-il besoin de savoir lancer ?",["FUNNY"],"Guy Jenkin, Andy Hamilton"),
B("outnumbered-s3-ep3","Sorry to inconvenience you… I’ll just leave home shall I?","Jake","Outnumbered (série 3, épisode 3)",2010,"Désolé de vous déranger… Je n’ai qu’à quitter la maison, c’est ça ?",["SARCASTIC"],"Guy Jenkin, Andy Hamilton"),
B("outnumbered-s4-ep4","No fire assembly point, can you believe that?","Karen","Outnumbered (série 4, épisode 4)",2011,"Pas de point de rassemblement incendie, tu te rends compte ?",["FUNNY"],"Guy Jenkin, Andy Hamilton"),
B("outnumbered-s4-ep4","Right…look, why do you want to be a Catholic Karen?","Mum (Sue)","Outnumbered (série 4, épisode 4)",2011,"Bon… écoute, pourquoi veux-tu devenir catholique, Karen ?",["FUNNY"],"Guy Jenkin, Andy Hamilton"),
B("rev-s2-ep1","Dear boy. I’ve just arrived. I’m staying in the kennel next door.","Roland Wise","Rev. (série 2, épisode 1)",2011,"Cher ami. Je viens d’arriver. Je loge dans la niche d’à côté.",["FUNNY","ABSURD"],"James Wood"),
B("rev-s3-ep5","Can’t make an omelette without breaking some eggs.","Un vagabond","Rev. (série 3, épisode 5)",2014,"On ne fait pas d’omelette sans casser des œufs.",["WRY"],"James Wood",unc_extra="Proverbe courant placé dans la bouche d’un personnage."),
B("rev-s3-ep5","There may have been tongues.","Ellie Pattman","Rev. (série 3, épisode 5)",2014,"Il y a peut-être eu la langue.",["FUNNY"],"James Wood"),
B("detectorists-s1-ep3","Why did I think this was a good idea?","Lance","Detectorists (série 1, épisode 3)",2014,"Pourquoi ai-je cru que c’était une bonne idée ?",["WRY"],"Mackenzie Crook"),
B("detectorists-s1-ep3","This is our pub.","Art","Detectorists (série 1, épisode 3)",2014,"C’est notre pub.",["DRY","FUNNY"],"Mackenzie Crook"),
B("detectorists-s1-ep4","Doctors are refusing to believe me, reckon I’m making a fuss.","Terry","Detectorists (série 1, épisode 4)",2014,"Les médecins refusent de me croire, ils pensent que j’en fais trop.",["WRY"],"Mackenzie Crook"),
B("inside-no9-s2","Career! Measuring feet in Clarks’s is hardly a career Christine.","Marion","Inside No. 9 — The 12 Days of Christine",2015,"Une carrière ! Mesurer des pieds chez Clarks, ce n’est guère une carrière, Christine.",["MEAN","FUNNY"],"Steve Pemberton, Reece Shearsmith"),
B("the-mirror-and-the-light-episode-2","You need not reply in verse.","Thomas Cromwell","Wolf Hall: The Mirror and the Light (épisode 2)",2024,"Inutile de répondre en vers.",["DRY","WITTY"],"Peter Straughan",cats=HI),
B("the-mirror-and-the-light-episode-3","You could knock the city walls down with a dirty look.","Thomas Cromwell","Wolf Hall: The Mirror and the Light (épisode 3)",2024,"Vous pourriez abattre les murailles de la ville d’un regard noir.",["WITTY"],"Peter Straughan",cats=HI),
B("peaky-blinders-s3-ep1","Rides with his knees like Dad.","Arthur Shelby","Peaky Blinders (série 3, épisode 1)",2016,"Il monte avec les genoux comme papa.",["TENDER"],"Steven Knight",cats=HI),
B("sherlock-s1-ep2","I thought bankers were all supposed to be heartless bastards.","John Watson","Sherlock — The Blind Banker",2010,"Je croyais que les banquiers étaient tous censés être des salauds sans cœur.",["WRY"],"Steve Thompson",cats=POL),
B("sherlock-s1-ep2","It’s not a trick.","Sherlock Holmes","Sherlock — The Blind Banker",2010,"Ce n’est pas un tour.",["DRY"],"Steve Thompson",cats=POL),
B("people-just-do-nothing-s1-ep1","What am I? Jesus?","Beats","People Just Do Nothing (série 1, épisode 1)",2014,"Je suis quoi ? Jésus ?",["FUNNY"],"Steve Stamp, Allan Mustafa"),
B("people-just-do-nothing-s1-ep1","We used to say “Kurupt FM. Like it or Lump it” aswell...","Beats","People Just Do Nothing (série 1, épisode 1)",2014,"On disait aussi « Kurupt FM. C’est à prendre ou à laisser »…",["FUNNY"],"Steve Stamp, Allan Mustafa"),
B("normal-people-ep2","Alright. I’ll put down English at Trinity then.","Connell","Normal People (épisode 2)",2020,"D’accord. Je mettrai lettres anglaises à Trinity, alors.",["DRY"],"Sally Rooney, Alice Birch",cats=("SERIE","DRAME")),
]
for i in ITEMS:
    x=i.pop("unc_extra",None)
    if x: i["unc"].append(x)
