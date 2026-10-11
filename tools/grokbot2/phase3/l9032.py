exec(open("wsh.py").read())
CH=lambda n,q,t,ctx="":WS("fr",f"Maximes et Pensées (Chamfort)/Édition Auguis/{n}",q,None,t,"Nicolas de Chamfort","Maximes et Pensées (éd. Auguis, Œuvres complètes, t. I, 1824)",1795,"livre",["LITTERATURE","HUMOUR","PHILOSOPHIE"],
  "Chamfort mort en 1794, édition 1824 : domaine public.","transcription Wikisource de l’édition Auguis (1824), liée au fac-similé DjVu sur la page ; fac-similé non contrôlé ligne à ligne",ctx=ctx,edition=" (éd. Auguis 1824)")
SE=lambda b,q,fr,t,ctx="":WS("la",f"Epistulae morales ad Lucilium/Liber {b}",q,fr,t,"Sénèque (Lucius Annaeus Seneca)","Epistulae morales ad Lucilium, livre "+b,64,"lettre",["PHILOSOPHIE","CORRESPONDANCE","ANTIQUITE"],
  "Texte latin antique : domaine public.","transcription la.wikisource (texte latin courant, édition source non indiquée sur la page) ; édition critique non contrôlée",ctx=ctx,unc=["Édition imprimée sous-jacente non identifiée sur la page la.wikisource ; à confronter avec une édition critique (Reynolds, OCT)."])
LY=lambda c,q,fr,t,ctx="":WS("zh",f"論語/{c}",q,fr,t,"孔子 (Confucius)",f"論語 (Entretiens), {c}",-480,"livre",["PHILOSOPHIE","CHINE","ANTIQUITE"],
  "Texte chinois antique : domaine public.","transcription zh.wikisource (texte reçu, caractères traditionnels), édition imprimée non identifiée",ctx=ctx,unc=["Attribution : parole attribuée à Confucius par la tradition des Entretiens, compilés par ses disciples.","Édition imprimée sous-jacente non identifiée sur la page zh.wikisource."])
LP=lambda n,q,t,ctx="":WS("fr",f"Lettres persanes/Lettre {n}",q,None,t,"Montesquieu",f"Lettres persanes, lettre {n} (éd. André Lefèvre, Lemerre, 1873)",1721,"livre",["LITTERATURE","HUMOUR","CORRESPONDANCE"],
  "Montesquieu mort en 1755, édition 1873 : domaine public.","transcription Wikisource de l’édition Lefèvre (Lemerre, 1873), liée au fac-similé DjVu ; fac-similé non contrôlé ligne à ligne",ctx=ctx,kind="fiction_quote",edition=" (éd. Lefèvre 1873)")
ITEMS=[
CH(1,"La plus perdue de toutes les journées est celle où l’on n’a pas ri.",["FUNNY","REFLECTIVE"]),
CH(2,"Vivre est une maladie, dont le sommeil nous soulage toutes les seize heures",["DARK","FUNNY"]),
CH(2,"Amour, folie aimable ; ambition, sottise sérieuse.",["IRONIC"]),
CH(3,"On n’aime pas à voir plus heureux que soi.",["CYNICAL"]),
CH(3,"si les singes avaient le talent des perroquets, on en ferait volontiers des ministres.",["FUNNY","CYNICAL"]),
CH(4,"Quand on a la lanterne de Diogène, il faut avoir son bâton.",["WRY"]),
CH(5,"La célébrité est le châtiment du mérite et la punition du talent.",["CYNICAL"]),
CH(6,"Il y a telle fille qui trouve à se vendre, et ne trouverait pas à se donner.",["CYNICAL"]),
CH(8,"Ils auraient bien voulu qu’on nettoyât l’étable d’Augias avec un plumeau.",["FUNNY","IRONIC"],ctx="À propos de ceux qui jugeaient qu’on pouvait réformer les abus sans rien détruire."),
CH(8,"Le public est gouverné comme il raisonne.",["CYNICAL"]),
SE("I","Omnia, Lucili, aliena sunt, tempus tantum nostrum est","Tout, Lucilius, nous est étranger ; seul le temps est à nous.",["REFLECTIVE"]),
SE("I","Nusquam est qui ubique est.","Il n’est nulle part, celui qui est partout.",["REFLECTIVE"]),
SE("I","non qui parum habet, sed qui plus cupit, pauper est.","Le pauvre n’est pas celui qui a peu, mais celui qui désire davantage.",["REFLECTIVE","WRY"]),
SE("III","Animum debes mutare, non caelum.","C’est d’âme qu’il faut changer, non de ciel.",["REFLECTIVE"],ctx="Réponse à Lucilius, qui croit guérir sa tristesse en voyageant."),
SE("IV","Turpis et ridicula res est elementarius senex","C’est une chose honteuse et ridicule qu’un vieillard à l’abécédaire",["FUNNY","CYNICAL"]),
LY("爲政第二","學而不思則罔，思而不學則殆。","Apprendre sans réfléchir est vain ; réfléchir sans apprendre est périlleux.",["REFLECTIVE"]),
LY("爲政第二","君子不器。","L’homme de bien n’est pas un ustensile.",["REFLECTIVE"]),
LY("里仁第四","朝聞道，夕死可矣！","Avoir entendu la Voie le matin, on peut mourir le soir !",["SOLEMN"]),
LY("里仁第四","君子喻於義，小人喻於利。","L’homme de bien comprend ce qui est juste, l’homme de peu ce qui rapporte.",["CYNICAL"]),
LY("子罕第九","吾未見好德如好色者也。","Je n’ai jamais vu personne aimer la vertu autant qu’on aime la beauté physique.",["WRY","IRONIC"]),
LY("子罕第九","三軍可奪帥也，匹夫不可奪志也。","On peut enlever son général à une armée, on ne peut enlever sa volonté à un simple homme.",["SOLEMN"]),
LY("衞靈公第十五","人無遠慮，必有近憂。","Qui ne pense pas au loin aura des soucis tout près.",["REFLECTIVE"]),
LY("衞靈公第十五","君子求諸己，小人求諸人。","L’homme de bien exige de lui-même, l’homme de peu exige des autres.",["REFLECTIVE"]),
LY("陽貨第十七","性相近也，習相遠也。","Par nature, les hommes sont proches ; par l’habitude, ils s’éloignent.",["REFLECTIVE"]),
LY("陽貨第十七","道聽而塗說，德之棄也。","Répéter en chemin ce qu’on a entendu sur la route, c’est abandonner la vertu.",["WRY"]),
LP(30,"Comment peut-on être Persan ?",["FUNNY","IRONIC"],ctx="Exclamation des Parisiens devant Rica, rapportée par lui."),
LP(24,"ce roi est un grand magicien : il exerce son empire sur l’esprit même de ses sujets",["IRONIC"],ctx="Rica à propos de Louis XIV."),
LP(72,"Il connoîtra tout à l’heure les rues d’Ispahan mieux que moi !",["FUNNY"],ctx="Rica face à un Parisien qui sait tout et le contredit sur la Perse."),
LP(99,"Le nouveau riche admire la sagesse de la Providence ; le pauvre, l’aveugle fatalité du destin.",["CYNICAL"]),
]
for it in ITEMS:
    if it["author"]=="Montesquieu": it["who"]="Rica" if "99" not in it["work"] else "Usbek"; it["who_v"]=True
