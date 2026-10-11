import json
def F(work,year,ol="en",cats=["CINEMA"],prot=True,**k): return dict(work=work,year=year,medium="film",olang=ol,kind="fiction_quote",cats=cats,protected=prot,**k)
P={}
P["en__Amadeus"]=F("Amadeus",1984,cats=["CINEMA","HISTOIRE","MUSIQUE"],quotes=[
 dict(q="I speak for all mediocrities in the world. I am their champion.",who="Antonio Salieri",fr="Je parle au nom de tous les médiocres du monde. Je suis leur champion.",tones=["IRONIC","DARK"],ctx="Le vieux Salieri au père Vogler, au début du film."),
 dict(q="No. But I'm the best!",who="Wolfgang Amadeus Mozart",fr="Non. Mais je suis le meilleur !",tones=["FUNNY","ARROGANT"],ctx="Réponse au comte von Strack qui lui rappelle qu’il n’est pas le seul compositeur à Vienne.")])
P["en__Blade Runner"]=F("Blade Runner",1982,cats=["CINEMA","SCIENCE-FICTION"],quotes=[
 dict(q="I was quit when I came in here. I'm twice as quit now.",who="Rick Deckard",fr="J’avais démissionné en entrant ici. Je suis deux fois plus démissionnaire maintenant.",tones=["DRY","FUNNY"]),
 dict(q="It's too bad she won't live. But then again, who does?",who="Gaff",fr="Dommage qu’elle ne doive pas vivre. Mais au fond, qui vit vraiment ?",tones=["DARK","REFLECTIVE"],unc=["Traduction de travail interprétative de « who does? »."])])
P["en__Chinatown (1974 film)"]=F("Chinatown",1974,cats=["CINEMA","POLAR"],quotes=[
 dict(q="You're dumber than you think I think you are.",who="J. J. Gittes",fr="Tu es plus bête que tu ne crois que je te crois.",tones=["WITTY","WORDPLAY"],ctx="Gittes au lieutenant Lou Escobar."),
 dict(q="I don't get tough with anyone, Mr. Gittes. My lawyer does.",who="Evelyn Mulwray",fr="Je ne suis dure avec personne, monsieur Gittes. C’est mon avocat qui l’est.",tones=["DRY","WITTY"])])
P["en__Some Like It Hot"]=F("Some Like It Hot",1959,cats=["CINEMA","COMEDIE"],quotes=[
 dict(q="Real diamonds! They must be worth their weight in gold!",who="Sugar Kane Kowalczyk",fr="Des vrais diamants ! Ils doivent valoir leur poids en or !",tones=["FUNNY","ABSURD"]),
 dict(q="That's just like Jell-O on springs.",who="Jerry",fr="On dirait de la gelée montée sur ressorts.",tones=["FUNNY"],ctx="Jerry, déguisé, voit marcher Sugar Kane sur le quai de la gare.")])
P["en__The Terminator"]=F("The Terminator",1984,cats=["CINEMA","SCIENCE-FICTION","ACTION"],quotes=[
 dict(q="Cyborgs don't feel pain. I do. Don't do that again.",who="Kyle Reese",fr="Les cyborgs ne ressentent pas la douleur. Moi, si. Ne refais pas ça.",tones=["DRY"],ctx="Sarah Connor vient de le mordre à la main."),
 dict(q="I may close early today.",who="Employé de l’armurerie",fr="Je vais peut-être fermer plus tôt aujourd’hui.",tones=["DEADPAN","DARK"])])
P["en__The Third Man"]=F("The Third Man",1949,cats=["CINEMA","POLAR"],quotes=[
 dict(q="Oh, Holly, you and I aren't heroes. The world doesn't make any heroes outside of your stories.",who="Harry Lime",fr="Oh, Holly, toi et moi, on n’est pas des héros. Le monde ne fabrique pas de héros en dehors de tes histoires.",tones=["CYNICAL"]),
 dict(q="That what you say to people after death?",who="Holly Martins",fr="C’est ce qu’on dit aux gens après une mort ?",tones=["DRY","IRONIC"],ctx="Martins reprend le « Goodness, that’s awkward » de Crabbin.")])
P["en__Jaws (film)"]=F("Jaws",1975,cats=["CINEMA","THRILLER"],quotes=[
 dict(q="I'm not going to waste my time arguing with a man who's lining up to be a hot lunch.",who="Martin Brody",fr="Je ne vais pas perdre mon temps à discuter avec un homme qui fait la queue pour devenir un déjeuner chaud.",tones=["DARK","FUNNY"],ctx="À propos du maire Vaughn."),
 dict(q="It ate the light.",who="Martin Brody",fr="Il a mangé la lumière.",tones=["DEADPAN"],ctx="Le requin vient de percuter le bateau et de couper le courant.")])
P["en__Sunset Boulevard (film)"]=F("Sunset Boulevard",1950,cats=["CINEMA","DRAME"],quotes=[
 dict(q="We didn't need dialogue. We had faces!",who="Norma Desmond",fr="On n’avait pas besoin de dialogues. On avait des visages !",tones=["GRANDILOQUENT"]),
 dict(q="Thirty million fans have given her the brush. Isn't that enough?",who="Cecil B. DeMille",fr="Trente millions d’admirateurs l’ont déjà éconduite. Ça ne suffit pas ?",tones=["MELANCHOLIC"],ctx="DeMille joue son propre rôle.")])
P["en__All About Eve"]=F("All About Eve",1950,cats=["CINEMA","THEATRE"],quotes=[
 dict(q="This is my house, not a theater. In my house, you're a guest, not a director.",who="Margo Channing",fr="C’est ma maison, pas un théâtre. Chez moi, tu es un invité, pas un metteur en scène.",tones=["DRY"]),
 dict(q="Eve would ask Abbott to give her Costello.",who="Karen Richards",fr="Eve demanderait à Abbott de lui donner Costello.",tones=["WITTY","CYNICAL"])])
P["en__Taxi Driver"]=F("Taxi Driver",1976,cats=["CINEMA","DRAME"],quotes=[
 dict(q="Twelve hours of work and I still can't sleep.",who="Travis Bickle",fr="Douze heures de travail et je n’arrive toujours pas à dormir.",tones=["MELANCHOLIC"]),
 dict(q="We meet at a crossroads in history. No longer will the wrong roads be taken.",who="Charles Palantine",fr="Nous nous rencontrons à un carrefour de l’histoire. Nous ne prendrons plus les mauvaises routes.",tones=["IRONIC","GRANDILOQUENT"],ctx="Slogan du sénateur candidat.")])
P["en__Apocalypse Now"]=F("Apocalypse Now",1979,cats=["CINEMA","GUERRE"],quotes=[
 dict(q="The bullshit piled up so fast in Vietnam you needed wings to stay above it.",who="Benjamin L. Willard",fr="Les conneries s’empilaient si vite au Vietnam qu’il fallait des ailes pour rester au-dessus.",tones=["CYNICAL"],ctx="Voix off de Willard."),
 dict(q="this mission does not exist, nor will it ever exist.",who="Lucas",fr="cette mission n’existe pas et n’existera jamais.",tones=["DRY","ABSURD"])])
P["en__Lawrence of Arabia (film)"]=F("Lawrence of Arabia",1962,cats=["CINEMA","HISTOIRE"],quotes=[
 dict(q="The trick, William Potter, is not minding that it hurts.",who="T. E. Lawrence",fr="Le truc, William Potter, c’est de ne pas se soucier que ça fasse mal.",tones=["REFLECTIVE"],ctx="Après avoir éteint une allumette entre ses doigts."),
 dict(q="Big things have small beginnings.",who="Dryden",fr="Les grandes choses ont de petits commencements.",tones=["REFLECTIVE"])])
P["en__Citizen Kane"]=F("Citizen Kane",1941,cats=["CINEMA","PRESSE"],quotes=[
 dict(q="If the headline is big enough, it makes the news big enough.",who="Charles Foster Kane",fr="Si le titre est assez gros, l’information devient assez grosse.",tones=["CYNICAL"]),
 dict(q="I always gagged on that silver spoon.",who="Charles Foster Kane",fr="Cette cuillère en argent m’est toujours restée en travers de la gorge.",tones=["WRY"],unc=["Traduction de travail adaptée de l’idiome « silver spoon »."])])
P["en__Seven Samurai"]=F("Shichinin no samurai (Les Sept Samouraïs)",1954,ol="ja",cats=["CINEMA","JAPON"],quotes=[
 dict(q="So. Again we are defeated. The farmers have won. Not us.",who="Kambei Shimada",fr="Ainsi, nous sommes encore vaincus. Ce sont les paysans qui ont gagné. Pas nous.",tones=["MELANCHOLIC"],ctx="Fin du film."),
 dict(q="Why worry about the beard, when the head is about to fall?",who="Le grand-père (doyen du village)",fr="Pourquoi s’inquiéter de la barbe quand la tête va tomber ?",tones=["DARK","FUNNY"])])
P["en__Rashomon"]=F("Rashōmon",1950,ol="ja",cats=["CINEMA","JAPON"],quotes=[
 dict(q="No one tells a lie after he's said he's going to tell one.",who="Le roturier",fr="Personne ne ment après avoir annoncé qu’il allait mentir.",tones=["CYNICAL","WITTY"])])
P["en__Gladiator (2000 film)"]=F("Gladiator",2000,cats=["CINEMA","HISTOIRE","ACTION"],quotes=[
 dict(q="Two years, 264 days, and this morning.",who="Maximus",fr="Deux ans, 264 jours, et ce matin.",tones=["TENDER"],ctx="Réponse à Marc Aurèle qui lui demande quand il est rentré chez lui la dernière fois."),
 dict(q="Take my hand. I only offer it once.",who="Commode",fr="Prends ma main. Je ne l’offre qu’une fois.",tones=["MENACING"])])
json.dump({"pages":P},open("lot9001.json","w"),ensure_ascii=False)
