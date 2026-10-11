def I(lang,page,q,author,work,year,cats,tones,fr=None,kind="real_quote",must=None,**k):
    d=dict(lang=lang,page=page,q=q,author=author,work=work,year=year,cats=cats,tones=tones,fr=fr,kind=kind,**k)
    if must: d["must"]=must
    return d
L=["LITTERATURE"]; P=L+["POESIE"]
ITEMS=[
I("es","El Criticón (Tercera parte)/Crisi VI","No hay maestro que no pueda ser discípulo.","Baltasar Gracián","El Criticón, III",1657,L+["PHILOSOPHIE"],["REFLECTIVE"],"Il n’est pas de maître qui ne puisse être disciple.",kind="fiction_quote"),
I("es","El Discreto/Realce XIX","Sentir con los menos y hablar con los más.","Baltasar Gracián","El Discreto",1646,L+["PHILOSOPHIE"],["WRY"],"Penser avec le petit nombre et parler avec le grand.",medium="traité"),
I("es","Oráculo manual y arte de prudencia/Aforismos (226-250)","Cree mucho el que nunca miente y confía mucho el que nunca engaña.","Baltasar Gracián","Oráculo manual y arte de prudencia",1647,L+["PHILOSOPHIE"],["DRY"],"Croit beaucoup celui qui ne ment jamais, et se fie beaucoup celui qui ne trompe jamais.",medium="aphorismes"),
I("es","El Criticón (Tercera parte)/Crisi IX","Todos los mortales andan en busca de la felicidad, señal de que ninguno la tiene.","Baltasar Gracián","El Criticón, III",1657,L+["PHILOSOPHIE"],["CYNICAL"],"Tous les mortels courent après le bonheur, signe qu’aucun ne le possède.",kind="fiction_quote"),
I("en","?","one enemy can do more hurt, than ten friends can do good","Jonathan Swift","Journal to Stella",1712,L,["CYNICAL"],"un seul ennemi peut faire plus de mal que dix amis ne peuvent faire de bien",medium="lettres",must="Journal to Stella"),
I("en","?","when a great genius appears in the world the dunces are all in confederacy against him","Jonathan Swift","Thoughts on Various Subjects",1706,L,["IRONIC"],"quand un grand génie paraît dans le monde, les sots se liguent tous contre lui",medium="essai",must="Swift"),
I("en","?","mistake the echo of a London coffee-house for the voice of the kingdom","Jonathan Swift","The Conduct of the Allies",1711,L+["POLITIQUE"],["IRONIC"],"prendre l’écho d’un café londonien pour la voix du royaume",medium="pamphlet",must="Swift"),
I("en","?","Sunlight is the life-blood of Nature.","Jerome K. Jerome","Three Men in a Boat",1889,L,["TENDER"],"La lumière du soleil est le sang de la Nature.",kind="fiction_quote",must="Three Men in a Boat"),
I("en","?","It is in our faults and failings, not in our virtues, that we touch each other","Jerome K. Jerome","Idle Thoughts of an Idle Fellow",1886,L,["TENDER","REFLECTIVE"],"C’est par nos défauts et nos faiblesses, non par nos vertus, que nous nous touchons les uns les autres",medium="essai",must="Idle Thoughts"),
I("en","?","No definition of poetry is adequate unless it be poetry itself.","Henry David Thoreau","A Week on the Concord and Merrimack Rivers",1849,P,["REFLECTIVE"],"Aucune définition de la poésie n’est adéquate, à moins d’être elle-même poésie.",must="Thoreau"),
I("it","?","gli uomini nelle cose generali s'ingannono assai, nelle particulari non tanto","Niccolò Machiavelli","Discorsi sopra la prima Deca di Tito Livio, I, 47",1531,L+["POLITIQUE"],["DRY"],"les hommes se trompent beaucoup sur les choses générales, pas autant sur les particulières",medium="traité",must="Discorsi"),
I("it","Canti (Leopardi - Donati)/IX. Ultimo canto di Saffo","Vivi felice, se felice in terra visse nato mortal.","Giacomo Leopardi","Ultimo canto di Saffo (Canti)",1822,P,["MELANCHOLIC"],"Vis heureux, si jamais mortel né vécut heureux sur terre.",medium="poème"),
I("it","?","Dolce e chiara è la notte e senza vento","Giacomo Leopardi","La sera del dì di festa (Canti)",1820,P,["TENDER"],"Douce et claire est la nuit, et sans vent",medium="poème",must="Canti"),
I("it","?","Che fai tu, luna, in ciel? dimmi, che fai, silenziosa luna?","Giacomo Leopardi","Canto notturno di un pastore errante dell’Asia (Canti)",1831,P,["MELANCHOLIC"],"Que fais-tu, lune, dans le ciel ? dis-moi, que fais-tu, lune silencieuse ?",medium="poème",must="Canti"),
I("de","?","Es ist eine alte Geschichte, Doch bleibt sie immer neu","Heinrich Heine","Ein Jüngling liebt ein Mädchen (Buch der Lieder)",1827,P,["WRY","MELANCHOLIC"],"C’est une vieille histoire, mais elle reste toujours neuve",medium="poème",must="Heine"),
I("fr","?","Le crime a ses héros, l’erreur a ses martyrs","Voltaire","La Henriade, chant V",1728,P+["HISTOIRE"],["DARK"],medium="épopée",must="Henriade"),
I("fr","?","Le fanatisme est à la superstition ce que le transport est à la fièvre","Voltaire","Dictionnaire philosophique, « Fanatisme »",1764,L+["PHILOSOPHIE"],["WITTY"],medium="dictionnaire",must="Dictionnaire philosophique"),
I("fr","Une vie/VI","Le cœur a des mystères qu’aucun raisonnement ne pénètre.","Guy de Maupassant","Une vie",1883,L,["TENDER"],kind="fiction_quote"),
I("fr","Bel-Ami/Édition Ollendorff, 1901/Deuxième Partie/V","les paroles d’amour, qui sont toujours les mêmes, prennent le goût des lèvres dont elles sortent","Guy de Maupassant","Bel-Ami",1885,L,["TENDER","WRY"],kind="fiction_quote"),
I("fr","Le Horla (recueil, Ollendorff 1895)/Le Horla","Est-ce que nous voyons la cent millième partie de ce qui existe","Guy de Maupassant","Le Horla",1887,L+["FANTASTIQUE"],["DARK"],kind="fiction_quote"),
I("fr","La Maison Nucingen","Les lois sont des toiles d’araignées à travers lesquelles passent les grosses mouches et où restent les petites.","Honoré de Balzac","La Maison Nucingen",1838,L+["POLITIQUE"],["CYNICAL"],kind="fiction_quote"),
I("fr","La Peau de chagrin/Le Talisman","La pensée est la clef de tous les trésors","Honoré de Balzac","La Peau de chagrin",1831,L,["REFLECTIVE"],kind="fiction_quote"),
I("fr","Le Rouge et le Noir/Chapitre XXXV","Les hommes riches qui ont le cœur haut cherchent dans les affaires de l'amusement et non des résultats.","Stendhal","Le Rouge et le Noir",1830,L,["IRONIC"],kind="fiction_quote"),
I("fr","Le Château des Carpathes/3","La civilisation est comme l'air ou l'eau.","Jules Verne","Le Château des Carpathes",1892,L,["REFLECTIVE"],kind="fiction_quote"),
I("fr","Les Tribulations d’un Chinois en Chine/Chapitre 3","Quand les médecins vont à pied et les boulangers à cheval","Jules Verne","Les Tribulations d’un Chinois en Chine",1879,L+["PROVERBE"],["FUNNY"],kind="fiction_quote",unc=["Vers d’une série de maximes présentées dans le roman comme chinoises ; origine réelle non vérifiée."]),
]
