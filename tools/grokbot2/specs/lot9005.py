import json
def F(work,year,ol,quotes,cats=["CINEMA"]): return dict(work=work,year=year,medium="film",olang=ol,kind="fiction_quote",cats=cats,protected=True,quotes=quotes)
def R(work,year,author,ol,quotes,cats,prot=False,medium="écrit"): return dict(work=work,year=year,author=author,medium=medium,olang=ol,kind="real_quote",cats=cats,protected=prot,quotes=quotes)
def q(t,w,fr,tones,ctx=None,**k):
    d=dict(q=t,who=w,fr=fr,tones=tones,**k)
    if ctx: d["ctx"]=ctx
    return d
P={}
P["en__Simón Bolívar"]=R("Lettre au général Juan José Flores (Barranquilla, 9 novembre 1830)",1830,"Simón Bolívar","es",[
 q("He who serves a revolution plows in the sea.",None,"Celui qui sert une révolution laboure la mer.",["MELANCHOLIC"],"Lettre de la fin de sa vie.",ref="Gutiérrez Escudero (2005), « 6. Carta al general Juan José Flores »"),
 q("The only thing one can do in America is emigrate.",None,"La seule chose à faire en Amérique, c’est émigrer.",["CYNICAL"],"Même lettre.",ref="Gutiérrez Escudero (2005)")],["HISTOIRE"],medium="lettre")
P["en__Toussaint Louverture"]=R("Lettre à l’Assemblée générale",1792,"Toussaint Louverture","fr",[
 q("what is the law that says that the black man must belong to and be the property of the white man?",None,"quelle est la loi qui dit que l’homme noir doit appartenir à l’homme blanc et être sa propriété ?",["DEFIANT"],"Lettre de 1792 ; fragment final d’une phrase plus longue.",ref="Letter to the General Assembly (1792)",unc=["Extrait tronqué au début ; original français non consulté, l’attribution de la lettre à Toussaint seul est discutée par certains historiens."])],["HISTOIRE","DISCOURS"],medium="lettre")
P["en__Ibn Battuta"]=R("Rihla (Voyages)",1355,"Ibn Battuta","ar",[
 q("I arrived at length at Cairo, mother of cities and seat of Pharaoh the tyrant",None,"J’arrivai enfin au Caire, mère des cités et siège de Pharaon le tyran",["GRANDILOQUENT"],"Itinéraire 1325–1332, chapitre I.",ref="Chapter I (tr. H. A. R. Gibb, 1929, p. 50)",unc=["Récit dicté à Ibn Juzayy ; extrait tronqué ; traduction anglaise de Gibb protégée."])],["HISTOIRE","EXPLORATION"],prot=True,medium="récit de voyage")
P["en__Ada Lovelace"]=R("Lettre à Andrew Crosse",None,"Ada Lovelace","en",[
 q("Our family are an alternate stratification of poetry and mathematics.",None,"Notre famille est une stratification alternée de poésie et de mathématiques.",["WITTY","REFLECTIVE"],ref="Letter to Andrew Crosse, as quoted in Englische Studien vol. 19 (1894), « Byron’s Daughter », p. 156",unc=["Date de la lettre non donnée par la page."])],["SCIENCE","HISTOIRE"],medium="lettre")
P["en__Richard Feynman"]=R("Texte de présentation de The Quantum Universe",1987,"Richard Feynman","en",[
 q("The Quantum Universe has a quotation from me in every chapter — but it's a damn good book anyway.",None,"The Quantum Universe a une citation de moi dans chaque chapitre — mais c’est quand même un sacré bon livre.",["FUNNY","SELF_DEPRECATING"],ref="Review blurb for the first edition of The Quantum Universe (1987)")],["SCIENCE","HUMOUR"],prot=True,medium="écrit")
P["en__Metropolis (1927 film)"]=F("Metropolis",1927,"de",[q("There can be no understanding between the hand and the head unless the heart acts as mediator.","Maria","Il ne peut y avoir d’entente entre la main et la tête si le cœur n’agit pas en médiateur.",["REFLECTIVE"],"Film muet : intertitre, version anglaise.",unc=["Film muet : le témoin est une traduction anglaise d’intertitre allemand."])],cats=["CINEMA","SCIENCE-FICTION"])
P["en__M (1931 film)"]=F("M – Eine Stadt sucht einen Mörder",1931,"de",[q("Stop snoring! You'll wake the lice.","Mendiant","Arrête de ronfler ! Tu vas réveiller les poux.",["FUNNY","DARK"]),
 q("There are more police on the street tonight than whores.","Pickpocket aux sept montres","Il y a plus de flics dans la rue ce soir que de putains.",["CYNICAL"])],cats=["CINEMA","POLAR"])
P["en__La Dolce Vita"]=F("La dolce vita",1960,"it",[q("Le tre grandi evasioni -- fume, bere, letto.","Iris Tree","Les trois grandes évasions : fumer, boire, le lit.",["WRY"],wl="it",unc=["Graphie de la page (« fume » plutôt que « fumare »), non contrôlée sur le film."]),
 q("The great thing is to burn, and not to freeze.","Iris Tree","L’essentiel est de brûler, et non de geler.",["REFLECTIVE"])],cats=["CINEMA","DRAME"])
P["en__Bicycle Thieves"]=F("Ladri di biciclette",1948,"it",[q("Why should I kill myself worrying when I'll end up just as dead?","Antonio Ricci","Pourquoi me tuer à m’inquiéter si je finirai mort de toute façon ?",["DARK","WRY"]),
 q("I haven't understood a word.","Jeune homme","Je n’ai pas compris un mot.",["FUNNY"],"Après l’explication sibylline de la voyante La Santona.")],cats=["CINEMA","DRAME"])
P["en__The Seventh Seal"]=F("Det sjunde inseglet (Le Septième Sceau)",1957,"sv",[q("You all say that. But I give no respite.","La Mort","Vous dites tous ça. Mais je n’accorde aucun répit.",["DARK"],"Block vient de dire que son corps a peur, mais pas lui."),
 q("I really am a rather skilful chess player.","La Mort","Je suis vraiment un assez habile joueur d’échecs.",["DRY","DARK"])],cats=["CINEMA","DRAME"])
P["en__Wings of Desire"]=F("Der Himmel über Berlin (Les Ailes du désir)",1987,"de",[q("You need to figure that out for yourself. That's the fun of it.","Peter Falk (dans son propre rôle)","Il faut que tu le découvres par toi-même. C’est ça qui est amusant.",["TENDER"]),
 q("What is wrong with peace that its inspiration doesn't endure?","Homer, le vieux poète","Qu’a donc la paix pour que son inspiration ne dure pas ?",["REFLECTIVE"])],cats=["CINEMA","DRAME"])
P["en__Pan's Labyrinth"]=F("El laberinto del fauno",2006,"es",[q("Hello. I am Princess Moanna, and I am not afraid of you.","Ofelia","Bonjour. Je suis la princesse Moanna, et je n’ai pas peur de toi.",["DEFIANT","TENDER"],"Au crapaud géant."),
 q("Hello. Are you a fairy?","Ofelia","Bonjour. Tu es une fée ?",["TENDER"],"À la libellule.")],cats=["CINEMA","FANTASTIQUE"])
json.dump({"pages":P},open("lot9005.json","w"),ensure_ascii=False)
P=json.load(open("lot9005.json"))["pages"]
def L(work,year,author,ol,quotes,cats,prot,medium="livre"): return dict(work=work,year=year,author=author,medium=medium,olang=ol,kind="fiction_quote",cats=cats,protected=prot,quotes=quotes)
P["en__One Hundred Years of Solitude"]=L("Cien años de soledad",1967,"Gabriel García Márquez","es",[
 q("Uno no se muere cuando debe, sino cuando puede.","Colonel Aureliano Buendía",None,["DARK","REFLECTIVE"],"Chapitre XII, p. 292 (éd. Vintage Español 2009).",wl="es")],["LITTERATURE"],True)
P["en__Nikolai Gogol"]=L("Записки сумасшедшего (Le Journal d’un fou)",1835,"Nikolaï Gogol","ru",[
 q("Marchember 86. Between day and night.","Poprichtchine (diariste)","Marsembre 86. Entre le jour et la nuit.",["ABSURD"],"Dates délirantes du journal.",unc=["Traduction anglaise de Claud Field (1916) ; « Marchember » est un mot-valise du traducteur, rendu par un mot-valise de travail."]),
 q("No date. The day had no date.","Poprichtchine (diariste)","Pas de date. Le jour n’avait pas de date.",["ABSURD"],unc=["Traduction anglaise de Claud Field (1916)."])],["LITTERATURE","HUMOUR"],False)
P["en__Murasaki Shikibu"]=dict(work="Murasaki Shikibu nikki (Journal)",year=1010,author="Murasaki Shikibu",medium="journal",olang="ja",kind="real_quote",cats=["LITTERATURE","HISTOIRE","JAPON"],protected=True,quotes=[
 q("Do they really look upon me as such a dull thing, I wonder? But I am what I am.",None,"Me voient-elles vraiment comme une chose si terne, je me le demande ? Mais je suis ce que je suis.",["WRY","CANDID"],ref="trans. Richard Bowring (Penguin Books, 1996)",unc=["Japonais classique non consulté ; date approximative (vers 1008-1010)."])])
def S(work,year,quotes,cats): return dict(work=work,year=year,medium="série télévisée",olang="en",kind="fiction_quote",cats=cats,protected=True,quotes=quotes)
P["en__Avatar: The Last Airbender (season 2)"]=S("Avatar: The Last Airbender",2006,[q("Earth Kingdom it is.","Zuko","Va pour le Royaume de la Terre.",["DRY","FUNNY"],"Après qu’Iroh rappelle que la Nation du Feu les livrerait à Azula."),
 q("I'm saying I'd rather kiss you than die! That's a compliment!","Aang","Je dis que je préfère t’embrasser plutôt que mourir ! C’est un compliment !",["FUNNY"])],["SERIE","ANIMATION"])
P["en__Gravity Falls"]=S("Gravity Falls",2012,[q("Sweet. Beaver with a chainsaw.","Soos","Cool. Un castor avec une tronçonneuse.",["ABSURD","FUNNY"]),
 q("He did use the word \"scrabdoodle\".","Mabel","Il a quand même employé le mot « scrabdoodle ».",["FUNNY"])],["SERIE","ANIMATION"])
json.dump({"pages":P},open("lot9005.json","w"),ensure_ascii=False)
