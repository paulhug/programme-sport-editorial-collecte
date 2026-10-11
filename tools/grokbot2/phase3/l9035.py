exec(open("wsh.py").read())
MR=lambda b,q,fr,t,ctx="":WS("la",f"Epigrammata (Martialis)/Liber {b}",q,fr,t,"Martial (Marcus Valerius Martialis)",f"Epigrammata, livre {b}",86,"poésie",["LITTERATURE","HUMOUR","ANTIQUITE"],
  "Texte latin antique : domaine public.","transcription la.wikisource (texte latin, édition imprimée source non indiquée sur la page) ; édition critique non contrôlée",ctx=ctx,unc=["Édition imprimée sous-jacente non identifiée ; à confronter avec une édition critique (Shackleton Bailey, Teubner)."])
VI=lambda q,fr,t:WS("pt","Sermão de Santo António (1654)",q,fr,t,"António Vieira","Sermão de Santo António aos peixes (São Luís do Maranhão, 1654)",1654,"discours",["DISCOURS","LITTERATURE","HUMOUR"],
  "Vieira mort en 1697 : domaine public.","transcription pt.wikisource d’un extrait (« secção ») du sermon, édition source non indiquée",unc=["Page pt.wikisource : extrait du sermon, édition imprimée non identifiée."])
DQ=lambda c,q,fr,t,ctx="":WS("es",f"El ingenioso hidalgo Don Quijote de la Mancha (1608)/Capitulo {c}",q,fr,t,"Miguel de Cervantes",f"El ingenioso hidalgo Don Quixote de la Mancha (éd. Juan de la Cuesta, Madrid, 1608), cap. {c}",1605,"livre",["LITTERATURE","HUMOUR"],
  "Cervantes mort en 1616 : domaine public.","transcription es.wikisource de l’édition de 1608, orthographe d’origine, pages marquées « no corregido » (non relues)",ctx=ctx,kind="fiction_quote",unc=["Transcription non relue (« no corregido ») ; orthographe de 1608 conservée."])
SV=lambda v,q,t,ctx="":WS("fr",f"Lettres de Madame de Sévigné/Édition Monmerqué/Volume {v}/Texte entier",q,None,t,"Madame de Sévigné",f"Lettres (éd. Monmerqué, Hachette, Les Grands Écrivains de la France), volume {v}",1670,"lettre",["CORRESPONDANCE","LITTERATURE","HISTOIRE"],
  "Mme de Sévigné morte en 1696, édition XIXe s. : domaine public.","transcription Wikisource de l’édition Monmerqué (Hachette, 1862-1866), orthographe de l’édition ; fac-similé non contrôlé",ctx=ctx)
ITEMS=[
MR("I","Nolito fronti credere: nupsit heri.","Ne te fie pas à son air : elle s’est mariée hier.",["FUNNY","CYNICAL"]),
MR("I","Boletum qualem Claudius edit, edas.","Puisses-tu manger un champignon comme celui qu’a mangé Claude.",["DARK","FUNNY"],ctx="Vœu adressé à un glouton ; allusion à l’empereur Claude, réputé empoisonné par un champignon."),
MR("I","Ille dolet vere, qui sine teste dolet.","Celui-là souffre vraiment, qui souffre sans témoin.",["REFLECTIVE"],ctx="À Gellia, qui ne pleure son père qu’en public."),
MR("II","Si semper fallis, iam rogo, Galla, nega.","Si tu me trompes toujours, Galla, alors je t’en prie, dis non.",["FUNNY","IRONIC"]),
MR("II","Erras: blanditur Naevia, non moritur.","Tu te trompes : Naevia fait la cajoleuse, elle ne meurt pas.",["FUNNY"]),
MR("II","Ex istis nihil es, fateor, Sextille: quid ergo es?","Tu n’es rien de tout cela, je l’avoue, Sextillus : qu’es-tu donc ?",["CYNICAL","FUNNY"]),
MR("V","Ego esse miserum credo, cui placet nemo.","Moi, je crois malheureux celui à qui personne ne plaît.",["REFLECTIVE","WRY"]),
MR("V","Ducentiens accepit, et tamen vivit.","Il a reçu vingt millions, et pourtant il vit encore.",["DARK","IRONIC"],ctx="Sur un héritier pressé (le texte joue sur les fortunes reçues)."),
MR("V","Dic mihi, cras istud, Postume, quando venit?","Dis-moi, Postumus, ce fameux demain, quand vient-il ?",["IRONIC"],ctx="À Postumus, qui remet toujours à demain le moment de vivre."),
VI("Ao menos têm os peixes duas boas qualidades de ouvintes: ouvem e não falam.","Les poissons ont au moins deux bonnes qualités d’auditeurs : ils écoutent et ne parlent pas.",["FUNNY","IRONIC"]),
VI("O mar está tão perto que bem me ouvirão.","La mer est si proche qu’ils m’entendront bien.",["WRY"],),
DQ("I","Frisaua la edad de nuestro hidalgo con los cincuenta años.","Notre hidalgo frisait la cinquantaine.",["WRY"]),
DQ("VIII","La ventura va guiando nuestras cosas mejor de lo que acertaramos a dessear.","La fortune mène nos affaires mieux que nous n’aurions su le souhaiter.",["IRONIC"],ctx="Don Quichotte à Sancho, en apercevant les moulins à vent."),
DQ("VIII","Que Gigantes, dixo Sancho Pança.","Quels géants ? dit Sancho Panza.",["FUNNY","ABSURD"]),
SV(2,"la chose la plus étonnante, la plus surprenante, la plus merveilleuse",["FUNNY","WRY"],ctx="Lettre à M. de Coulanges (décembre 1670) annonçant le mariage de Lauzun et de la Grande Mademoiselle."),
SV(2,"Songez que la marée est peut-être ensuite arrivée comme il expiroit.",["DARK","IRONIC"],ctx="Récit de la mort de Vatel à Chantilly (avril 1671)."),
]
for it in ITEMS:
    if it["author"]=="Miguel de Cervantes": it["who"]="Don Quijote" if "ventura" in it["q"] else "Sancho Panza"; it["who_v"]=True
