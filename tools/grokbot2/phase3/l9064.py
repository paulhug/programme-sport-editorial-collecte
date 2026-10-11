exec(open("wsh.py").read())
def CH(p,y,q,fr,t,ctx="",who=""):
    return WS("ru",p,q,fr,t,"Антон Чехов (Anton Tchekhov)",f"« {p.split(' (')[0]} » ({y}), texte de l’édition académique (Nauka)",y,"nouvelle",["LITTERATURE","RUSSIE","HUMOUR"],
      "Tchekhov mort en 1904 : texte du domaine public.","transcription ru.wikisource référencée sur les Œuvres complètes en 30 vol. (Nauka) ; édition imprimée non contrôlée",ctx=ctx,
      unc=(["Réplique d’un personnage ("+who+"), pas une opinion de l’auteur."] if who else []))
H="Хамелеон (Чехов)/Вариант ПСС Чехова 1974—1982"; T="Толстый и тонкий (Чехов)/ПСС 1975"; R="Размазня (Чехов)"; X="Хирургия (Чехов)"; O="Оратор (Чехов)"; P="Пересолил (Чехов)"; D="Дочь Альбиона (Чехов)"; M="Маска (Чехов)"
ITEMS=[
CH(H,1884,"Нынче не велено кусаться!","Aujourd’hui, il est interdit de mordre !",["ABSURD","FUNNY"],who="voix entendue par Otchoumelov, vraisemblablement Khrioukine (locuteur non nommé à cet endroit)"),
CH(H,1884,"Собака — нежная тварь…","Le chien est une créature délicate…",["IRONIC"],ctx="Otchoumelov, dès qu’on lui dit que la chienne est peut-être au général.",who="Otchoumelov"),
CH(H,1884,"Ежели сказал, что бродячая, стало быть и бродячая…","Si j’ai dit qu’elle est errante, c’est qu’elle est errante…",["CYNICAL","ABSURD"],who="Otchoumelov"),
CH(H,1884,"На морде у ней не написано…","Ce n’est pas écrit sur son museau…",["WRY","FUNNY"],who="le sergent de ville"),
CH(T,1883,"Тонкий пожал три пальца, поклонился всем туловищем и захихикал, как китаец","Le maigre serra trois doigts, s’inclina de tout le buste et ricana",["IRONIC","CYNICAL"]),
CH(T,1883,"Все трое были приятно ошеломлены.","Tous trois étaient agréablement abasourdis.",["WRY"]),
CH(R,1883,"Я поглядел ей вслед и подумал: легко на этом свете быть сильным!","Je la suivis du regard et pensai : qu’il est facile, en ce monde, d’être fort !",["DARK","CYNICAL"]),
CH(R,1883,"— В других местах мне и вовсе не давали…","— Ailleurs, on ne me donnait rien du tout…",["DARK"],who="Ioulia Vassilievna, la gouvernante"),
CH(X,1884,"Не рассуждайте, ежели у вас рот раскрыт...","Ne raisonnez pas quand vous avez la bouche ouverte...",["FUNNY","ABSURD"],who="le feldscher Kouriatine"),
CH(X,1884,"Дело-то ведь... хирургия... Сразу нельзя...","C’est que c’est... de la chirurgie... On ne peut pas d’un coup...",["FUNNY"],who="le feldscher Kouriatine"),
CH(O,1886,"Оно конечно, aut mortuis nihil bene, но все-таки он жулик.","Certes, aut mortuis nihil bene, mais c’était quand même un escroc.",["CYNICAL","FUNNY"],ctx="L’orateur funèbre, qui écorche l’adage latin.",who="Zapoïkine"),
CH(O,1886,"Он и не умирал! Умер Кирилл Иваныч!","Il n’est pas mort du tout ! C’est Kirill Ivanytch qui est mort !",["ABSURD","DARK"],ctx="Zapoïkine a prononcé l’éloge funèbre du mauvais défunt."),
CH(P,1885,"Где лошадиный хвост, там перед, а где сидит ваша милость, там зад…","Là où est la queue du cheval, c’est l’avant ; là où est assise Votre Grâce, c’est l’arrière…",["ABSURD","FUNNY"],who="le cocher Klim"),
CH(P,1885,"Ну, чего, дура, испугался? Я… я пошутил, а ты испугался… Садись!","Eh bien, de quoi as-tu eu peur, nigaud ? Je… je plaisantais, et toi tu as eu peur… Monte !",["IRONIC","FUNNY"],who="l’arpenteur Smirnov"),
CH(D,1883,"Это, брат, ей не Англия!","Ça, mon vieux, ce n’est pas l’Angleterre pour elle !",["CYNICAL","FUNNY"],who="Griabov"),
CH(M,1884,"Негодяй, подлый человек, но ведь — благодетель!.. Нельзя!..","Un gredin, un homme vil, mais enfin — un bienfaiteur !.. Impossible !..",["CYNICAL"],who="Evstrat Spiridonytch"),
]
