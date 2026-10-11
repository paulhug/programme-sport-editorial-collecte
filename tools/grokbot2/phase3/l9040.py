exec(open("l9039.py").read().split("\nITEMS=[")[0])
exec(open("l9034.py").read().split("\nITEMS=[")[0].replace('exec(open("wsh.py").read())',''))
ITEMS=[
GO("II","Да зачем же бы мне валяться? Не видал я разве кровати, что ли?","Et pourquoi donc je me vautrerais ? Je n’ai jamais vu de lit, peut-être ?",["FUNNY","IRONIC"],"Ossip (Осип)",ctx="Le valet Ossip, accusé par son maître de s’être couché sur le lit."),
GO("II","Несут! несут! несут!","On apporte ! on apporte ! on apporte !",["FUNNY","ABSURD"],"Khlestakov (Хлестаков)",ctx="Khlestakov, affamé et sans le sou, voit arriver le repas de l’auberge."),
GO("II","Как, только два блюда?","Comment, seulement deux plats ?",["FUNNY"],"Khlestakov (Хлестаков)"),
GO("IV","А выгодно, однако же, быть судьею?","Mais c’est avantageux, tout de même, d’être juge ?",["CYNICAL","FUNNY"],"Khlestakov (Хлестаков)"),
GO("IV","Знаете ли что? дайте их мне взаймы.","Savez-vous quoi ? Prêtez-les-moi.",["FUNNY","CYNICAL"],"Khlestakov (Хлестаков)",ctx="Le juge vient de laisser tomber des billets, que Khlestakov ramasse."),
GO("IV","присох, теперь совсем присох.","il a séché, maintenant il a tout à fait séché.",["ABSURD","FUNNY"],"Bobtchinski (Бобчинский)",ctx="Réponse à Khlestakov, qui s’inquiète du nez de Bobtchinski après sa chute."),
AV("I","Il est vrai ; cela ferme la bouche à tout. Sans dot ! Le moyen de résister à une raison comme celle-là ?",["IRONIC","FUNNY"],"Valère",ctx="Valère feint d’approuver Harpagon, qui veut marier sa fille à un vieillard parce qu’il la prend « sans dot »."),
GR("151-175","Saber sufrir necios.","Savoir supporter les sots.",["WRY","CYNICAL"]),
GR("151-175","Vencer a lo ruin no es victoria, sino rendimiento.","Vaincre ce qui est vil n’est pas une victoire, mais une reddition.",["REFLECTIVE"]),
GR("151-175","Los árboles que no dan fruto, sino hojas, no suelen tener corazón.","Les arbres qui ne donnent pas de fruits, mais seulement des feuilles, n’ont d’ordinaire pas de cœur.",["CYNICAL"],),
GR("201-225","Son tontos todos los que lo parecen y la mitad de los que no lo parecen.","Sont sots tous ceux qui le paraissent, et la moitié de ceux qui ne le paraissent pas.",["CYNICAL","FUNNY"]),
GR("201-225","No hacer de una necedad dos.","Ne pas faire d’une sottise deux.",["WRY"]),
GR("226-250","El ver guisar el manjar más regalado sirve antes de asco que de apetito.","Voir cuisiner le mets le plus délicat inspire le dégoût plutôt que l’appétit.",["WRY","FUNNY"]),
GR("226-250","Quiebran muchos el espejo porque les acuerda la fealdad.","Beaucoup brisent le miroir parce qu’il leur rappelle leur laideur.",["CYNICAL"]),
]
