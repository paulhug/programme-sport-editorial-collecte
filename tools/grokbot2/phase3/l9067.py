exec(open("l9052.py").read().split("ITEMS=")[0].split("LA=lambda")[0])
B="Švejkova budějovická anabaze"
ITEMS=[
SW(B,"To přece není možný, abych se do těch Budějovic nedostal.","Ce n’est quand même pas possible que je n’arrive pas à Budějovice.",["ABSURD","FUNNY"],ctx="Švejk tourne en rond dans la campagne de Bohême du Sud."),
SW(B,"A přece jdu do Budějovic.","Et pourtant je vais à Budějovice.",["ABSURD","IRONIC"],ctx="Au chef de poste de gendarmerie, qui le voit marcher dans la direction opposée."),
SW(B,"každé zapírání ztěžuje přiznání a navopak.","toute dénégation rend l’aveu plus difficile, et inversement.",["ABSURD","FUNNY"],ctx="Réponse au gendarme qui l’exhorte à avouer."),
SW("Švejk simulantem","Byl zde také jeden s padoucnicí, ten nám vždy říkal, že mu na jednom záchvatu nezáleží, tak jich dělal třebas deset za den.","Il y avait aussi un épileptique, qui nous disait toujours qu’une crise de plus ou de moins, peu lui importait : il en faisait jusqu’à dix par jour.",["ABSURD","DARK"],who="un gros simulateur, codétenu à l’hôpital militaire"),
]
