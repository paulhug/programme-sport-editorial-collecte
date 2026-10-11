exec(open("wsh.py").read())
LX=lambda p,y,q,fr,t,ctx="":WS("zh",p,q,fr,t,"魯迅 (Lu Xun)",f"《{p}》 ({y}), recueilli dans 《呐喊》 (Cris, 1923)",y,"nouvelle",["LITTERATURE","CHINE","HUMOUR","SATIRE"],
  "Lu Xun mort en 1936 : domaine public (Chine : 50 ans ; UE : 70 ans, depuis 2007).","transcription zh.wikisource (caractères traditionnels ; texte du 《魯迅全集》, 1938, selon la page) ; édition imprimée non contrôlée",ctx=ctx,
  unc=["Édition exacte de la transcription : la page cite les Œuvres complètes de 1938 ; non vérifié sur fac-similé."])
CA=lambda p,q,fr,t,ctx="":WS("ro",p,q,fr,t,"Ion Luca Caragiale",f"« {p} », dans Opere, vol. 2, Nuvele și schițe (éd. Paul Zarifopol)",1900,"nouvelle",["LITTERATURE","ROUMANIE","HUMOUR","SATIRE"],
  "Caragiale mort en 1912 : domaine public.","transcription ro.wikisource liée au fac-similé des Opere, vol. 2 ; pages marquées non relues (niveau 1) : passage retenu vérifié lisible",ctx=ctx,
  unc=["Pages ro.wikisource au niveau « non relu » (OCR) ; date de première publication de la nouvelle non vérifiée (année indicative)."])
Q="阿Q正傳"; K="孔乙己"
ITEMS=[
LX(Q,1921,"就因爲趙太爺是不會錯的。","Justement parce que le vénérable Zhao ne peut pas avoir tort.",["IRONIC","CYNICAL"]),
LX(Q,1921,"辮子而至于假，就是沒有了做人的資格","Une natte qui en arrive à être fausse, c’est n’avoir plus la qualité d’homme",["ABSURD","IRONIC"],ctx="Point de vue d’Ah Q sur le « faux diable étranger »."),
LX(Q,1921,"我是蟲豸——還不放麽？","Je suis une vermine — tu ne me lâches toujours pas ?",["DARK","FUNNY"],ctx="Ah Q, battu, s’humilie pour qu’on le relâche."),
LX(K,1919,"孔乙己是站着喝酒而穿長衫的唯一的人。","Kong Yiji était le seul client qui buvait debout en portant la robe longue.",["WRY"]),
LX(K,1919,"孔乙己是這樣的使人快活，可是沒有他，別人也便這麽過。","Kong Yiji rendait ainsi les gens joyeux, mais sans lui, les autres vivaient tout aussi bien.",["DARK","CYNICAL"]),
CA("Bacalaureat","dacă sunt de familie bună, vom cauta să le dăm la toți nota 6.","s’ils sont de bonne famille, nous tâcherons de leur donner à tous la note 6.",["CYNICAL","FUNNY"],ctx="Le professeur de philosophie Popescu."),
CA("Căldură mare","de unde știi ce să-i spui, dacă nu ți-am spus ce să-i spui?","comment sais-tu ce qu’il faut lui dire, si je ne t’ai pas dit ce qu’il faut lui dire ?",["ABSURD","FUNNY"]),
CA("Căldură mare","Atunci feciorul e un stupid!...","Alors le valet est un imbécile !...",["FUNNY"]),
CA("Un pedagog de școală nouă","Elevul: Lucrul, dom'le, este care nu mișcă, și ființă pentru că mișcă!","L’élève : La chose, m’sieur, c’est ce qui ne bouge pas, et l’être, parce qu’il bouge !",["ABSURD","FUNNY"],ctx="Leçon de choses dans une classe inspectée."),
]
