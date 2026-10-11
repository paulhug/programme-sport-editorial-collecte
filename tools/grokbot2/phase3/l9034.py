exec(open("wsh.py").read())
GR=lambda pg,q,fr,t:WS("es",f"Oráculo manual y arte de prudencia/Aforismos ({pg})",q,fr,t,"Baltasar Gracián","Oráculo manual y arte de prudencia",1647,"livre",["PHILOSOPHIE","LITTERATURE","HUMOUR"],
  "Gracián mort en 1658 : domaine public.","transcription es.wikisource (texte de 1647, édition imprimée source non indiquée sur la page) ; fac-similé non contrôlé",unc=["Édition imprimée sous-jacente non identifiée sur la page es.wikisource."])
MA=lambda c,q,fr,t:WS("it",f"Il Principe/Capitolo {c}",q,fr,t,"Niccolò Machiavelli",f"Il Principe, capitolo {c}",1532,"livre",["PHILOSOPHIE","POLITIQUE","HISTOIRE"],
  "Machiavel mort en 1527 : domaine public.","transcription it.wikisource marquée « riletto e controllato » (relue contre le fac-similé par la communauté Wikisource), non recontrôlée par Grok Bot 2")
KD=lambda b,q,fr,t,ctx="":WS("ar",f"كليلة ودمنة (الأميرية، 1937)/{b}",q,fr,t,"عبد الله بن المقفع (Ibn al-Muqaffaʿ)","كليلة ودمنة (Kalîla wa Dimna), éd. al-Amiriyya, Bûlâq, 1937",750,"livre",["LITTERATURE","PHILOSOPHIE","MONDE_ARABE"],
  "Texte du VIIIe siècle ; édition Bûlâq 1937 : texte ancien du domaine public.","transcription ar.wikisource de l’édition al-Amiriyya (Bûlâq, 1937), non relue : erreurs d’OCR visibles ailleurs sur la page ; passage retenu vérifié lisible",ctx=ctx,
  unc=["Transcription ar.wikisource non relue (OCR) ; voyelles du témoin reproduites telles quelles.","Attribution : Ibn al-Muqaffaʿ est le traducteur-adaptateur arabe (d’après le Pañcatantra via le pehlevi)."])
MH=lambda h,q,fr,t,ctx="":WS("nl",f"Max Havelaar/{h}",q,fr,t,"Multatuli (Eduard Douwes Dekker)","Max Havelaar (5e éd., Elsevier, Rotterdam, 1881)",1860,"livre",["LITTERATURE","HUMOUR"],
  "Multatuli mort en 1887 : domaine public.","transcription nl.wikisource de la 5e édition (Elsevier, 1881), orthographe d’origine ; fac-similé non contrôlé",ctx=ctx or "Propos du narrateur Batavus Droogstoppel, courtier en café.",kind="fiction_quote")
ITEMS=[
GR("1-25","Hombre sin noticias, mundo a oscuras.","Homme sans connaissances, monde dans l’obscurité.",["REFLECTIVE"]),
GR("1-25","Todo lo gasta un mal modo, hasta la justicia y razón.","Une mauvaise manière gâte tout, même la justice et la raison.",["WRY"]),
GR("26-50","Aun entre los hombres, los gigantes suelen ser los verdaderos enanos.","Même parmi les hommes, les géants sont souvent les vrais nains.",["IRONIC"]),
GR("51-75","Al león muerto, hasta las liebres le repelan.","Au lion mort, même les lièvres arrachent les poils.",["CYNICAL"]),
GR("51-75","Obró mucho el que nada dejó para mañana.","Il a beaucoup fait, celui qui n’a rien laissé pour demain.",["REFLECTIVE"]),
GR("76-100","El que siempre está de burlas nunca es hombre de veras.","Qui plaisante toujours n’est jamais un homme sérieux.",["WRY"]),
GR("76-100","No hay mayor desaire que el contino donaire.","Il n’y a pas pire maladresse que l’esprit continuel.",["IRONIC"]),
GR("101-125","Trabajosa ocupación gobernar hombres, y más, locos o necios","Pénible occupation que de gouverner les hommes, surtout fous ou sots",["CYNICAL","FUNNY"]),
GR("101-125","Máxima es de cuerdos dejar las cosas antes que los dejen.","C’est une maxime des sages de quitter les choses avant qu’elles ne les quittent.",["REFLECTIVE"]),
GR("126-150","Antes loco con todos que cuerdo a solas, dicen políticos.","Plutôt fou avec tous que sage tout seul, disent les politiques.",["CYNICAL","IRONIC"]),
GR("126-150","Muchas veces empeoran los males con los remedios.","Bien souvent, les remèdes aggravent les maux.",["WRY"]),
GR("176-200","Serían sabios algunos si no creyesen que lo son.","Certains seraient sages s’ils ne croyaient pas l’être.",["IRONIC"]),
GR("176-200","Pecho sin secreto es carta abierta.","Poitrine sans secret est lettre ouverte.",["WRY"]),
MA("XVII","gli uomini dimenticano piuttosto la morte del padre, che la perdita del patrimonio.","les hommes oublient plutôt la mort de leur père que la perte de leur patrimoine.",["CYNICAL","DARK"]),
MA("XVII","Dipoi le cagioni del torre la roba non mancano mai","Et puis les raisons de prendre les biens ne manquent jamais",["CYNICAL"]),
MA("XVIII","il lione non si defende da’ lacci, la volpe non si defende da’ lupi.","le lion ne se défend pas des pièges, le renard ne se défend pas des loups.",["REFLECTIVE"]),
MA("XVIII","Ognuno vede quel che tu pari","Chacun voit ce que tu parais",["CYNICAL"]),
MA("XXV","se si mutasse natura con li tempi e con le cose, non si muterebbe fortuna.","si l’on changeait de nature avec les temps et les choses, la fortune ne changerait pas.",["REFLECTIVE"]),
KD("باب الحمامة المطوقة","إِنَّ الْعَاقِلَ لَا يَعْدِلُ بِالْإِخْوَانِ شَيْئًا","Le sage ne met rien en balance avec les amis",["TENDER"],ctx="Début du chapitre de la colombe au collier."),
KD("باب البوم والغربان","مَنِ اغْتَرَ بالْعَدُو الَّذِى لَمْ يَزَلْ عَدُوّاً ، أَصَابَهُ مَا أَصَابَ البُومَ مِنَ الْغِرْبَانِ","Qui se fie à l’ennemi qui n’a jamais cessé d’être un ennemi subit ce que les hiboux subirent des corbeaux",["DARK"],ctx="Début du chapitre des hiboux et des corbeaux."),
KD("باب الأسد والثور","إِذَا ٱبْتُلِيَ الْمُتَحَابَّانِ بِأَن يَدْخُلَ بَيْنَهُمَا الْكَذُوبُ الْمُحْتالُ، لَمْ يَلْبَثَا أن يتَقَاطَعَا وَيَتَدَابَرَا","Quand deux amis ont le malheur qu’un menteur rusé s’immisce entre eux, ils ne tardent pas à rompre et à se tourner le dos",["CYNICAL"],ctx="Réponse du sage Bidpaï au roi Dabchalim."),
MH("EERSTE HOOFDSTUK","Wie dit het eerst ontdekte, heeft nooit zusters gehad.","Celui qui a découvert cela le premier n’a jamais eu de sœurs.",["FUNNY"]),
MH("EERSTE HOOFDSTUK","Zeven en negen is verboden door de maat.","Sept et neuf, c’est interdit par la métrique.",["ABSURD","FUNNY"],ctx="Droogstoppel s’indigne que les poètes changent l’heure pour la rime."),
MH("DERDE HOOFDSTUK","Armen moeten er zyn, dit is noodig in de maatschappy, en ’t is Gods wil.","Il faut qu’il y ait des pauvres, c’est nécessaire dans la société, et c’est la volonté de Dieu.",["CYNICAL","DARK"]),
]
