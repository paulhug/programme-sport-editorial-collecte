import json
def S(work,year,quotes,cats=["SERIE"],ol="en",**k): return dict(work=work,year=year,medium="série télévisée",olang=ol,kind="fiction_quote",cats=cats,protected=True,quotes=quotes,**k)
def q(t,w,fr,tones,ctx=None,**k):
    d=dict(q=t,who=w,fr=fr,tones=tones,**k)
    if ctx: d["ctx"]=ctx
    return d
P={}
P["en__Breaking Bad (season 1)"]=S("Breaking Bad",2008,[q("This is all the money I have in the world. You're a drug dealer. Negotiate.","Walter White","C’est tout l’argent que j’ai au monde. Tu es dealer. Négocie.",["DRY","DARK"]),
 q("Skyler, I just... haven't quite been myself lately.","Walter White","Skyler, c’est juste que… je ne suis pas tout à fait moi-même ces temps-ci.",["IRONIC"])],cats=["SERIE","DRAME"],ctx="Saison 1 (2008).")
P["en__Breaking Bad (season 4)"]=S("Breaking Bad",2011,[q("Zombies are dead, man! What difference does it make what their job was when they was living?","Skinny Pete","Les zombies sont morts, mec ! Qu’est-ce que ça change, le boulot qu’ils avaient de leur vivant ?",["ABSURD","FUNNY"]),
 q("Big talk from a Volvo.","Martin Crane","Belle parole, venant d’une Volvo.",["DRY"]) ] if False else [q("Zombies are dead, man! What difference does it make what their job was when they was living?","Skinny Pete","Les zombies sont morts, mec ! Qu’est-ce que ça change, le boulot qu’ils avaient de leur vivant ?",["ABSURD","FUNNY"]),
 q("There's a load off my mind.","Mike Ehrmantraut","Me voilà bien soulagé.",["IRONIC","DRY"],"Réplique sarcastique à Walter.")],cats=["SERIE","DRAME"],ctx="Saison 4 (2011).")
P["en__The X-Files (season 1)"]=S("The X-Files",1993,[q("Sorry, nobody down here but the FBI's most unwanted.","Fox Mulder","Désolé, il n’y a personne ici à part l’agent le moins désiré du FBI.",["WRY"],"Première rencontre avec Scully, saison 1."),
 q("A certain... paranormal bouquet.","Fox Mulder","Un certain… bouquet paranormal.",["WITTY"])],cats=["SERIE","SCIENCE-FICTION"])
P["en__Star Trek: The Original Series"]=S("Star Trek",1966,[q("It is illogical for a communications officer to resent the word \"frequency.\"","Spock","Il est illogique pour une officière des communications de détester le mot « fréquence ».",["DRY","FUNNY"]),
 q("Irritating? [smiling] Ah, yes. One of your Earth emotions.","Spock","Irritant ? [souriant] Ah oui. Une de vos émotions terriennes.",["DRY","WITTY"])],cats=["SERIE","SCIENCE-FICTION"])
P["en__The Twilight Zone (1959 TV series)"]=S("The Twilight Zone",1959,[q("They usually float.","Policier","D’habitude, ils flottent.",["DARK","DEADPAN"]),
 q("Mr. Henry Bemis on an eight-hour tour of a graveyard.","Rod Serling (narrateur)","M. Henry Bemis, pour une visite de huit heures dans un cimetière.",["DARK","IRONIC"])],cats=["SERIE","SCIENCE-FICTION","FANTASTIQUE"])
P["en__Mad Men (season 1)"]=S("Mad Men",2007,[q("It wasn't a lie. It was ineptitude with insufficient cover.","Don Draper","Ce n’était pas un mensonge. C’était de l’incompétence insuffisamment couverte.",["CYNICAL","WITTY"]),
 q("Psychiatry is just this year's candy pink stove.","Roger Sterling","La psychiatrie, c’est juste la cuisinière rose bonbon de cette année.",["CYNICAL"])],cats=["SERIE","DRAME"])
P["en__Frasier (season 1)"]=S("Frasier",1993,[q("Big talk from a Volvo.","Martin Crane","Belle bravade, venant d’une Volvo.",["DRY","FUNNY"],"Frasier reproche les gestes grossiers aux autres conducteurs."),
 q("She's seen everyone. Why do you think she was calling directory assistance?","Niles Crane","Elle a vu tout le monde. Pourquoi crois-tu qu’elle appelait les renseignements ?",["DRY","FUNNY"],"À propos de Maris, à qui Frasier suggère de « voir quelqu’un ».")],cats=["SERIE","COMEDIE"])
P["en__Better Call Saul (season 1)"]=S("Better Call Saul",2015,[q("Well, I see five stickers. You’re one shy. It’s three dollars.","Mike Ehrmantraut","Je vois cinq autocollants. Il en manque un. C’est trois dollars.",["DEADPAN","FUNNY"],"Mike au guichet du parking."),
 q("You can have all the danishes you want, Jimmy.","Howard Hamlin","Tu peux prendre toutes les viennoiseries que tu veux, Jimmy.",["DRY"])],cats=["SERIE","DRAME"])
P["en__Lost (season 1)"]=S("Lost",2004,[q("If you didn't see it, how do you know it wasn't a dinosaur?","Hugo « Hurley » Reyes","Si tu ne l’as pas vu, comment tu sais que ce n’était pas un dinosaure ?",["FUNNY","ABSURD"]),
 q("I know. How modern of me.","Claire Littleton","Je sais. Très moderne de ma part.",["WRY"],"Claire, enceinte, précise qu’elle n’est pas mariée.")],cats=["SERIE","AVENTURE"])
P["en__The Prisoner"]=S("The Prisoner",1967,[q("Questions are a burden to others; answers a prison for oneself.","Panneau du Village","Les questions sont un fardeau pour autrui ; les réponses, une prison pour soi.",["IRONIC","DARK"]),
 q("We're all pawns, m'dear.","Numéro 66 (l’Amiral)","Nous sommes tous des pions, ma chère.",["CYNICAL"])],cats=["SERIE","SCIENCE-FICTION"])
P["en__M*A*S*H (season 1)"]=S("M*A*S*H",1972,[q("I'm engaged too, think of me as a dress rehearsal.","Hawkeye Pierce","Moi aussi je suis fiancé, considère-moi comme une répétition générale.",["FUNNY","CHEEKY"]),
 q("Whatever it is, even if the answer is \"yes,\" it's \"no.\"","Henry Blake","Quoi que ce soit, même si la réponse est « oui », c’est « non ».",["ABSURD","FUNNY"])],cats=["SERIE","COMEDIE","GUERRE"])
P["en__Avatar: The Last Airbender (season 1)"]=S("Avatar: The Last Airbender",2005,[q("A bunch of girls, huh? The unagi's gonna eat well tonight.","Suki","Une bande de filles, hein ? L’unagi va bien manger ce soir.",["DEFIANT"]),
 q("The newly refurbished chamber.","Roi Bumi","La chambre nouvellement rénovée.",["ABSURD","FUNNY"],"Le garde demande s’il s’agit de la bonne ou de la mauvaise chambre.")],cats=["SERIE","ANIMATION"])
P["en__Twin Peaks"]=S("Twin Peaks",1990,[q("Nothing beats the taste sensation when maple syrup","Dale Cooper","Rien ne vaut la sensation gustative quand le sirop d’érable…",["ABSURD"],"La page insère un geste puis « collides with ham » ; seul le début est retenu.",unc=["Fragment partiel : la phrase continue après une didascalie."]) ,
 q("Two men apiece and we don't know what to do with any of the four of them.","Norma Jennings","Deux hommes chacune et on ne sait quoi faire d’aucun des quatre.",["WRY"])],cats=["SERIE","POLAR","FANTASTIQUE"])
P["en__Columbo"]=S("Columbo",1968,[q("Oh, that's understandable. And bills are distracting.","Lt. Columbo","Oh, c’est compréhensible. Et les factures, ça change les idées.",["IRONIC","DRY"],"Le suspect dit avoir ouvert son courrier pour se distraire."),
 q("That close! Isn't that a coincidence! I'll tell ya, this case is just full of 'em.","Lt. Columbo","Si près ! Quelle coïncidence ! Je vous le dis, cette affaire en est pleine.",["IRONIC"])],cats=["SERIE","POLAR"])
P["en__The Wire"]=S("The Wire",2002,[q("Got to. This America, man.","Homme sur le perron","Obligé. C’est l’Amérique, mec.",["CYNICAL"],"Pourquoi laisser jouer Snot Boogie, qui volait toujours la mise."),
 q("The game is rigged, but you cannot lose if you do not play.","Marla Daniels","Le jeu est truqué, mais on ne peut pas perdre si on ne joue pas.",["CYNICAL"])],cats=["SERIE","POLAR"])
json.dump({"pages":P},open("lot9002.json","w"),ensure_ascii=False)
