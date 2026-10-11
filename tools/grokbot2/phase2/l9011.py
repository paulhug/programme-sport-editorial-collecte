def I(lang,q,author,work,year,cats,tones,fr,must,kind="real_quote",**k):
    return dict(lang=lang,page="?",q=q,author=author,work=work,year=year,cats=cats,tones=tones,fr=fr if lang!="fr" else None,kind=kind,must=must,**k)
L=["LITTERATURE"]; P=L+["POESIE"]; T=L+["THEATRE"]
ITEMS=[
I("ru","Никто не обнимет необъятного","Kozma Proutkov (collectif)","Плоды раздумья (Fruits de la méditation)",1854,L+["HUMOUR"],["ABSURD","WITTY"],"Nul n’embrassera l’inembrassable.","Плоды раздумья",unc=["Kozma Proutkov est un auteur fictif créé par A. K. Tolstoï et les frères Jemtchoujnikov."]),
I("ru","Если хочешь быть счастливым, будь им","Kozma Proutkov (collectif)","Плоды раздумья (Fruits de la méditation)",1854,L+["HUMOUR"],["ABSURD","FUNNY"],"Si tu veux être heureux, sois-le.","Плоды раздумья",unc=["Auteur fictif collectif (A. K. Tolstoï, frères Jemtchoujnikov)."]),
I("ru","Служить бы рад, прислуживаться тошно","Alexandre Griboïedov","Горе от ума (Le Malheur d’avoir trop d’esprit)",1825,T,["DEFIANT"],"Servir, je le ferais volontiers ; servilement, cela me lève le cœur.","Горе от ума",kind="fiction_quote",who="Tchatski",medium="théâtre"),
I("ru","А судьи кто?","Alexandre Griboïedov","Горе от ума (Le Malheur d’avoir trop d’esprit)",1825,T,["DEFIANT"],"Et les juges, qui sont-ils ?","Горе от ума",kind="fiction_quote",who="Tchatski",medium="théâtre"),
I("ru","И какой же русский не любит быстрой езды?","Nicolas Gogol","Мёртвые души (Les Âmes mortes)",1842,L,["HEROIC","WRY"],"Et quel Russe n’aime pas aller vite ?","Мёртвые души",kind="fiction_quote"),
I("ru","Это траур по моей жизни. Я несчастна.","Anton Tchekhov","Чайка (La Mouette)",1896,T,["DARK","MELANCHOLIC"],"C’est le deuil de ma vie. Je suis malheureuse.","Чайка",kind="fiction_quote",who="Macha",medium="théâtre"),
I("la","O tempora, o mores!","Cicéron","In Catilinam, I",-63,["HISTOIRE","POLITIQUE"],["SOLEMN","DARK"],"Ô temps, ô mœurs !","Catilinam",medium="discours"),
I("la","gutta cavat lapidem","Ovide","Epistulae ex Ponto, IV, 10",13,P,["REFLECTIVE"],"la goutte creuse la pierre","Ponto",medium="poème"),
I("la","Homo sum, humani nihil a me alienum puto","Térence","Heautontimoroumenos, I, 1",-163,T+["PHILOSOPHIE"],["SOLEMN"],"Je suis homme, et rien de ce qui est humain ne m’est étranger.","Heauton",kind="fiction_quote",who="Chrémès",medium="théâtre"),
I("la","Gallia est omnis divisa in partes tres","Jules César","De bello Gallico, I, 1",-50,["HISTOIRE"],["DRY"],"La Gaule, dans son ensemble, est divisée en trois parties","Gallico",medium="commentaires"),
I("el","Ἄνδρα μοι ἔννεπε, Μοῦσα, πολύτροπον","Homère","Odyssée, I",-700,P+["MYTHOLOGIE"],["SOLEMN"],"Chante-moi, Muse, l’homme aux mille tours","Ὀδύσσεια",medium="épopée"),
I("de","Die Axt im Haus erspart den Zimmermann","Friedrich Schiller","Wilhelm Tell, III, 1",1804,T,["DRY","FUNNY"],"La hache à la maison épargne le charpentier.","Wilhelm Tell",kind="fiction_quote",who="Guillaume Tell",medium="théâtre"),
I("de","Der kluge Mann baut vor","Friedrich Schiller","Wilhelm Tell, I, 2",1804,T,["DRY"],"L’homme avisé prend ses précautions.","Wilhelm Tell",kind="fiction_quote",who="Gertrud",medium="théâtre"),
I("de","Durch diese hohle Gasse muß er kommen","Friedrich Schiller","Wilhelm Tell, IV, 3",1804,T,["DARK"],"Il doit passer par ce chemin creux","Wilhelm Tell",kind="fiction_quote",who="Guillaume Tell",medium="théâtre"),
I("en","To be great is to be misunderstood.","Ralph Waldo Emerson","Self-Reliance (Essays)",1841,L+["PHILOSOPHIE"],["DEFIANT"],"Être grand, c’est être incompris.","Essays",medium="essai"),
I("en","government even in its best state is but a necessary evil","Thomas Paine","Common Sense",1776,["HISTOIRE","POLITIQUE"],["CYNICAL"],"le gouvernement, même dans son meilleur état, n’est qu’un mal nécessaire","Common Sense",medium="pamphlet"),
I("en","All that we see or seem Is but a dream within a dream.","Edgar Allan Poe","A Dream Within a Dream",1849,P,["MELANCHOLIC"],"Tout ce que nous voyons ou paraissons n’est qu’un rêve dans un rêve.","Dream Within a Dream",medium="poème"),
I("en","Barkis is willin'","Charles Dickens","David Copperfield",1850,L+["HUMOUR"],["FUNNY","TENDER"],"Barkis est d’accord.","David Copperfield",kind="fiction_quote",who="Barkis"),
I("en","The truth is rarely pure and never simple.","Oscar Wilde","The Importance of Being Earnest, I",1895,T+["HUMOUR"],["WITTY"],"La vérité est rarement pure et jamais simple.","Importance of Being Earnest",kind="fiction_quote",who="Algernon",medium="théâtre"),
I("pl","Litwo! Ojczyzno moja! ty jesteś jak zdrowie","Adam Mickiewicz","Pan Tadeusz, I",1834,P,["TENDER","SOLEMN"],"Lituanie ! ma patrie ! tu es comme la santé","Pan Tadeusz",medium="épopée"),
I("ar","الخيل والليل والبيداء تعرفني","المتنبي (al-Mutanabbi)","Qasida « واحر قلباه »",950,P,["HEROIC","ARROGANT"],"Les chevaux, la nuit et le désert me connaissent","المتنبي",medium="poème"),
I("fr","La plus perdue de toutes les journées est celle où l’on n’a pas ri","Chamfort","Maximes et pensées",1795,L+["HUMOUR"],["WRY"],None,"Chamfort",medium="maximes"),
I("fr","Il faut être juste avant d’être généreux","Chamfort","Maximes et pensées",1795,L,["DRY"],None,"Chamfort",medium="maximes"),
I("fr","Ce qui n’est pas clair n’est pas français","Antoine de Rivarol","Discours sur l’universalité de la langue française",1784,L,["ARROGANT"],None,"universalité",medium="discours"),
I("fr","Les grandes pensées viennent du cœur","Vauvenargues","Réflexions et maximes",1746,L,["TENDER"],None,"Vauvenargues",medium="maximes"),
I("fr","La clarté est la bonne foi des philosophes","Vauvenargues","Réflexions et maximes",1746,L+["PHILOSOPHIE"],["DRY"],None,"Vauvenargues",medium="maximes"),
I("fr","Enfants, ne jouez pas avec les allumettes","?","?",None,L,["DRY"],None,"zzzz"),
]
ITEMS=ITEMS[:-1]
