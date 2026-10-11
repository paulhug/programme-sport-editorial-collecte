exec(open("wsh.py").read())
exec(open("l9026.py").read().split("\nSA_=")[0])
SI="1985/simon/25233-claude-simon-nobel-lecture-1985"; NE="1971/neruda/25206-pablo-neruda-nobel-lecture-1971"; PZ="1990/paz/25350-octavio-paz-nobel-lecture-1990"
FO="1997/fo/25808-dario-fo-discorso-del-nobel"; CE="1989/cela/25546-camilo-jose-cela-nobel-lecture-1989"
CA=lambda c,q,t,ctx="",who=None:dict(WS("fr",f"Candide, ou l’Optimisme/Garnier 1877/Chapitre {c}",q,None,t,"Voltaire",f"Candide, ou l’Optimisme, chapitre {c} (Œuvres complètes, Garnier, 1877, t. 21)",1759,"livre",["LITTERATURE","HUMOUR","PHILOSOPHIE"],
  "Voltaire mort en 1778, édition 1877 : domaine public.","transcription Wikisource de l’édition Garnier (Moland, 1877), liée au fac-similé ; fac-similé non contrôlé",ctx=ctx,kind="fiction_quote" if who else "real_quote"),**({"who":who,"who_v":True} if who else {}))
ITEMS=[
NL(SI,"Claude Simon",1985,"Comme on voit, je n’ai rien à dire, au sens sartrien de cette expression.","fr",None,["WRY","IRONIC"]),
NL(SI,"Claude Simon",1985,"Non plus démontrer, donc, mais montrer, non plus reproduire mais produire","fr",None,["REFLECTIVE"]),
NL(NE,"Pablo Neruda",1971,"El poeta no es un “pequeño dios”.","es","Le poète n’est pas un « petit dieu ».",["SOLEMN"]),
NL(NE,"Pablo Neruda",1971,"Nuestras estrellas primordiales son la lucha y la esperanza.","es","Nos étoiles premières sont la lutte et l’espérance.",["SOLEMN"]),
NL(NE,"Pablo Neruda",1971,"Lo decidí viendo gloriosos fracasos, solitarias victorias, derrotas deslumbrantes.","es","Je l’ai décidé en voyant de glorieux échecs, des victoires solitaires, des défaites éblouissantes.",["REFLECTIVE"]),
NL(PZ,"Octavio Paz",1990,"Somos y no somos europeos.","es","Nous sommes et ne sommes pas européens.",["REFLECTIVE"]),
NL(PZ,"Octavio Paz",1990,"Las polémicas se disipan; quedan las obras.","es","Les polémiques se dissipent ; les œuvres restent.",["REFLECTIVE"]),
NL(PZ,"Octavio Paz",1990,"Acepté lo inaceptable: fui adulto.","es","J’ai accepté l’inacceptable : je suis devenu adulte.",["WRY","DARK"]),
NL(PZ,"Octavio Paz",1990,"El tiempo era elástico; el espacio, giratorio.","es","Le temps était élastique ; l’espace, giratoire.",["TENDER"],ctx="Souvenir d’enfance à Mixcoac."),
NL(FO,"Dario Fo",1997,"Poi avete dato il Nobel a un ebreo … adesso addirittura a un giullare!","it","Puis vous avez donné le Nobel à un Juif… et maintenant carrément à un bouffon !",["FUNNY","IRONIC"],ctx="Fo rapporte la réaction indignée de ses détracteurs."),
NL(CE,"Camilo José Cela",1989,"No; el pueblo no crea el lenguaje: lo condiciona.","es","Non ; le peuple ne crée pas le langage : il le conditionne.",["REFLECTIVE"]),
NL(CE,"Camilo José Cela",1989,"Sabemos que pensamos y pensamos porque somos libres.","es","Nous savons que nous pensons, et nous pensons parce que nous sommes libres.",["REFLECTIVE"]),
CA(1,"Les jambes sont visiblement instituées pour être chaussées, et nous avons des chausses.",["ABSURD","FUNNY"],who="Pangloss"),
CA(19,"C’est à ce prix que vous mangez du sucre en Europe.",["DARK"],who="L’esclave de Surinam"),
CA(21,"Je connus la canaille écrivante, la canaille cabalante, et la canaille convulsionnaire.",["CYNICAL","FUNNY"],who="Martin"),
CA(23,"pour encourager les autres",["DARK","IRONIC"],ctx="Sur l’exécution d’un amiral anglais (allusion à l’amiral Byng)."),
CA(25,"Les sots admirent tout dans un auteur estimé.",["CYNICAL"],who="Pococurante"),
CA(25,"J’ai beaucoup de tableaux, mais je ne les regarde plus.",["WRY"],who="Pococurante"),
CA(30,"Paquette continuait son métier partout, et n’y gagnait plus rien.",["DARK","IRONIC"]),
CA(4,"Pangloss, dans la cure, ne perdit qu’un œil et une oreille.",["DARK","FUNNY"]),
]
