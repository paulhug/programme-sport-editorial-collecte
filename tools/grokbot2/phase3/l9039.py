exec(open("wsh.py").read())
def F(who,**k): d=WS(**k); d.update(kind="fiction_quote",who=who,who_v=True); return d
GO=lambda a,q,fr,t,who,ctx="":F(who,lang="ru",title=f"Ревизор (Гоголь)/Действие {a}",q=q,fr=fr,tones=t,author="Николай Гоголь (Nicolas Gogol)",work=f"Ревизор (Le Révizor), acte {a}",year=1836,medium="théâtre",cats=["THEATRE","HUMOUR","RUSSIE"],
  rights="Gogol mort en 1852 : domaine public.",level="transcription ru.wikisource d’après l’édition académique (Полное собрание сочинений, АН СССР, t. 4, 1951), fac-similé non contrôlé",ctx=ctx,edition=" (ПСС АН СССР, t. 4, 1951)")
GB=lambda q,fr,t,who,ctx="":F(who,lang="ru",title="Горе от ума (Грибоедов)/Версия 2",q=q,fr=fr,tones=t,author="Александр Грибоедов (Alexandre Griboïedov)",work="Горе от ума (Le Malheur d’avoir trop d’esprit)",year=1825,medium="théâtre",cats=["THEATRE","HUMOUR","RUSSIE"],
  rights="Griboïedov mort en 1829 : domaine public.",level="transcription ru.wikisource reprise de az.lib.ru (éd. « Детская литература », Moscou, 2000), fac-similé non disponible",ctx=ctx,
  unc=["Texte ru.wikisource repris de az.lib.ru (éd. Detskaïa literatoura, 2000) ; non confronté à une édition critique."])
AV=lambda a,q,t,who,ctx="":F(who,lang="fr",title=f"L’Avare (Molière)/Édition Louandre, 1910/Acte {a}",q=q,fr=None,tones=t,author="Molière",work=f"L’Avare, acte {a}",year=1668,medium="théâtre",cats=["THEATRE","HUMOUR"],
  rights="Molière mort en 1673, édition 1910 : domaine public.",level="transcription Wikisource de l’édition Louandre (Charpentier, 1910) ; fac-similé non contrôlé",ctx=ctx,edition=" (éd. Louandre 1910)")
MI=lambda a,q,t,who,ctx="":F(who,lang="fr",title=f"Le Misanthrope/Édition Louandre, 1910/Acte {a}",q=q,fr=None,tones=t,author="Molière",work=f"Le Misanthrope, acte {a}",year=1666,medium="théâtre",cats=["THEATRE","HUMOUR"],
  rights="Molière mort en 1673, édition 1910 : domaine public.",level="transcription Wikisource de l’édition Louandre (Charpentier, 1910) ; fac-similé non contrôlé",ctx=ctx,edition=" (éd. Louandre 1910)")
LI=lambda q,fr,t:WS("en","Gettysburg Address (Bliss copy)",q,fr,t,"Abraham Lincoln","Discours de Gettysburg (copie Bliss, manuscrit signé)",1863,"discours",["DISCOURS","HISTOIRE","ETATS_UNIS"],
  "Texte de 1863 : domaine public.","transcription en.wikisource de la copie Bliss, marquée « validated » (relue deux fois contre le fac-similé du manuscrit par la communauté), non recontrôlée par Grok Bot 2",
  unc=["Il existe cinq copies manuscrites du discours, aux formulations légèrement différentes ; le texte cité est celui de la copie Bliss."])
DA=lambda c,q,fr,t:WS("en",f"On the Origin of Species (1859)/Chapter {c}",q,fr,t,"Charles Darwin",f"On the Origin of Species, 1re éd. (Murray, Londres, 1859), chapitre {c}",1859,"livre",["SCIENCES","HISTOIRE"],
  "Darwin mort en 1882, édition 1859 : domaine public.","transcription en.wikisource de la 1re édition (1859), liée au fac-similé ; fac-similé non contrôlé")
ITEMS=[
GO("I","сообщить вам пренеприятное известие: к нам едет ревизор.","vous communiquer une nouvelle des plus désagréables : un révizor vient chez nous.",["FUNNY","IRONIC"],"Le Gouverneur (Городничий)"),
GO("III","С Пушкиным на дружеской ноге.","Avec Pouchkine, je suis sur un pied d’amitié.",["FUNNY","IRONIC"],"Khlestakov (Хлестаков)",ctx="Khlestakov, pris pour un inspecteur, multiplie les vantardises."),
GO("III","У меня легкость необыкновенная в мыслях.","J’ai une légèreté extraordinaire dans les idées.",["FUNNY","ABSURD"],"Khlestakov (Хлестаков)"),
GO("V","Чему смеетесь? над собою смеетесь!","De quoi riez-vous ? C’est de vous-mêmes que vous riez !",["CYNICAL","DARK"],"Le Gouverneur (Городничий)",ctx="Le Gouverneur s’adresse au public après la révélation de la méprise."),
GB("Ах! злые языки страшнее пистолета.","Ah ! les mauvaises langues sont plus redoutables qu’un pistolet.",["WRY","FUNNY"],"Moltchaline (Молчалин)"),
GB("Карету мне, карету!","Ma voiture, ma voiture !",["DARK","FUNNY"],"Tchatski (Чацкий)",ctx="Dernière réplique de Tchatski, qui quitte Moscou."),
AV("III","il faut manger pour vivre, et non pas vivre pour manger.",["FUNNY","WRY"],"Valère",ctx="Valère reprend « le dire d’un ancien » pour flatter l’avarice d’Harpagon."),
AV("IV","Au voleur ! au voleur ! à l’assassin ! au meurtrier !",["FUNNY","ABSURD"],"Harpagon",ctx="Harpagon découvre la disparition de sa cassette."),
MI("I","le temps ne fait rien à l’affaire",["IRONIC","CYNICAL"],"Alceste",ctx="Alceste à Oronte, qui précise n’avoir mis qu’un quart d’heure à écrire son sonnet."),
LI("The world will little note, nor long remember what we say here","Le monde ne remarquera guère, ni ne se souviendra longtemps de ce que nous disons ici",["REFLECTIVE"]),
LI("government of the people, by the people, for the people","le gouvernement du peuple, par le peuple, pour le peuple",["REFLECTIVE"]),
DA("XIV","There is grandeur in this view of life","Il y a de la grandeur dans cette conception de la vie",["REFLECTIVE"]),
DA("XIV","endless forms most beautiful and most wonderful have been, and are being, evolved.","des formes sans nombre, les plus belles et les plus merveilleuses, ont évolué et évoluent encore.",["REFLECTIVE","TENDER"]),
DA("III","A plant on the edge of a desert is said to struggle for life against the drought","On dit d’une plante, au bord d’un désert, qu’elle lutte pour la vie contre la sécheresse",["REFLECTIVE"]),
]
