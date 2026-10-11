exec(open("l9024.py").read().split("\nAN=")[0])
exec(open("l9021a.py").read().split("\nITEMS=[")[0])
SP=lambda s:f"https://www.sonyclassics.com/assets/screenplays/{s}/{s}-screenplay.pdf"
S_="Sony Pictures Classics"; LV=SP("living"); JK=SP("jockey")
ITEMS=[
F(LV,S_,"Living",2022,"Margaret","A zombie’s rather like an Egyptian mummy.","en","Un zombie, c’est un peu comme une momie égyptienne.",["FUNNY","ABSURD"],writers="Kazuo Ishiguro (d’après « Vivre » d’Akira Kurosawa)",ctx="Elle révèle le surnom qu’elle donne à M. Williams, « Mr Zombie »."),
F(LV,S_,"Living",2022,"Williams","An Egyptian mummy except... I can walk about!","en","Une momie égyptienne, sauf que… je peux me promener !",["FUNNY","IRONIC"],writers="Kazuo Ishiguro (d’après « Vivre » d’Akira Kurosawa)"),
F(LV,S_,"Living",2022,"Sutherland","Stomach. A death sentence.","en","L’estomac. Une condamnation à mort.",["DARK"],writers="Kazuo Ishiguro (d’après « Vivre » d’Akira Kurosawa)",ctx="Réponse au barman qui demande de quoi souffre M. Williams."),
F(JK,S_,"Jockey",2021,"Leo","Looks like he’s running downhill.","en","On dirait qu’il court en descente.",["WRY"],writers="Clint Bentley et Greg Kwedar",ctx="Deux vieux jockeys admirent un cheval à l’entraînement."),
F(JK,S_,"Jockey",2021,"Leo","Work these horses in the dark.","en","Faire travailler ces chevaux dans le noir.",["IRONIC"],writers="Clint Bentley et Greg Kwedar",ctx="Il soupçonne les entraîneurs de vouloir être malins."),
]
for s,ps in [("Сосед — Рубеж",[("Не купи двора, купи соседа.","N’achète pas la cour, achète le voisin.",["REFLECTIVE"]),("Близкий (Ближний) сосед лучше дальней родни.","Un voisin proche vaut mieux qu’une parenté lointaine.",["REFLECTIVE"]),("С соседом дружись, а тын (а забор) городи.","Sois ami avec ton voisin, mais dresse la clôture.",["CYNICAL"]),("Межа и твоя и моя.","La borne est à toi et à moi.",["WRY"])]),
 ("Своеобычие",[("Поп свое, а черт свое.","Le pope a son idée, le diable la sienne.",["WRY"]),("Как умею, так и брею.","Je rase comme je sais.",["FUNNY"]),("Всякий гад на свой лад.","Chaque bestiole à sa façon.",["FUNNY"]),("Каждая собака в своей шерсти ходит.","Chaque chien porte son propre poil.",["WRY"])]),
 ("Тайна — Любопытство",[("Что скажешь? — А что спросишь.","Que diras-tu ? — Ce que tu demanderas.",["IRONIC"]),("Что знаешь, того и знать не хочется.","Ce que l’on sait, on n’a plus envie de le savoir.",["IRONIC"]),("Много знать — скоро состареешься.","Trop savoir fait vieillir vite.",["CYNICAL"]),("Много знать — мало спать.","Beaucoup savoir, peu dormir.",["WRY"])]),
 ("Запас",[("Запас мешку не порча.","La réserve ne gâte pas le sac.",["REFLECTIVE"]),("Едешь на день, бери хлеба на неделю.","Tu pars pour un jour, prends du pain pour une semaine.",["WRY"]),("Хлеб-соль да камень за пазухой носи.","Porte le pain et le sel, et une pierre dans ta chemise.",["CYNICAL"])])]:
    for q,fr,t in ps: ITEMS.append(R(s,q,fr,t))
