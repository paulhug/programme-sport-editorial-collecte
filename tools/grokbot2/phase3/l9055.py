exec(open("wsh.py").read())
def BC(c,q,fr,t,ctx=""):
    return WS("pt",f"Memórias Póstumas de Brás Cubas/{c}",q,fr,t,"Machado de Assis",f"Memorias Posthumas de Braz Cubas (Typographia Nacional, Rio de Janeiro, 1881), chap. {c}",1881,"roman",["LITTERATURE","BRESIL","HUMOUR","PHILOSOPHIE"],
      "Machado de Assis mort en 1908, édition 1881 : domaine public.","transcription pt.wikisource de l’édition de référence 1881 (Typographia Nacional) ; fac-similé non contrôlé",ctx=ctx,
      unc=["Paroles du narrateur-personnage Brás Cubas (« défunt auteur »), pas nécessairement l’opinion de Machado de Assis.","Graphie hétérogène selon les chapitres de la transcription (certains modernisés) ; reproduite telle quelle."])
ITEMS=[
BC("V","Assim corre a sorte dos homens.","Ainsi va le sort des hommes.",["WRY"]),
BC("V","Tinha então 54 annos, era uma ruina, uma imponente ruina.","J’avais alors 54 ans, j’étais une ruine, une imposante ruine.",["SELF_DEPRECATING","WRY"]),
BC("XXVII","a morte não me tornou rabugento, nem injusto.","la mort ne m’a rendu ni grincheux ni injuste.",["DARK","WRY"]),
BC("XXVII","é uma errata pensante, isso sim.","c’est un erratum pensant, voilà tout.",["CYNICAL","FUNNY"],ctx="Réponse à Pascal : l’homme n’est pas un roseau pensant."),
BC("XXXIV","Não, alma sensível, eu não sou cínico, eu fui homem;","Non, âme sensible, je ne suis pas cynique, j’ai été homme ;",["CYNICAL","IRONIC"]),
BC("XXII","Capítulos compridos quadram melhor a leitores pesadões;","Les longs chapitres conviennent mieux aux lecteurs lourdauds ;",["FUNNY","IRONIC"]),
BC("LXIX","O tartaro tem a virtude de fazer Tartaros.","Le tartre a la vertu de faire des Tartares.",["ABSURD","FUNNY"],ctx="À propos du fou Romualdo, qui se croit Tamerlan."),
BC("LVI","Não ha amor possivel sem a opportunidade dos sujeitos.","Il n’y a pas d’amour possible sans l’opportunité des sujets.",["CYNICAL","WRY"]),
BC("CVIII","emfim, era amor sem amor, isto é, sem delirio;","enfin, c’était de l’amour sans amour, c’est-à-dire sans délire ;",["WRY"]),
BC("IV","Deus te livre, leitor, de uma idéa fixa;","Dieu te garde, lecteur, d’une idée fixe ;",["WRY"]),
BC("IV","Deixemos a historia com os seus caprichos de dama elegante.","Laissons l’histoire à ses caprices de dame élégante.",["IRONIC"]),
BC("XCVIII","Mas emfim eu escrevo as minhas memorias e não as tuas, leitor pacato.","Mais enfin, j’écris mes mémoires et non les tiennes, paisible lecteur.",["IRONIC","FUNNY"]),
BC("CLX","Este ultimo capitulo é todo de negativas.","Ce dernier chapitre est tout en négations.",["DARK","WRY"]),
BC("CXXXI","em amor, pelo menos, elas são um verdadeiro sepulchro.","en amour, du moins, elles sont un véritable tombeau.",["CYNICAL"]),
]
