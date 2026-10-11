import sys,urllib.parse; sys.path.insert(0,"wsp"); from get import parse
REV={}
def U(lang,title):
    if title not in REV: REV[title]=parse(lang,title)[0]
    return f"https://{lang}.wikisource.org/w/index.php?title="+urllib.parse.quote(title)+f"&oldid={REV[title]}",REV[title]
WT="Traduction française de travail Grok Bot 2, non officielle."
def C(sec,q,lang,fr,tones,olang=None,unc=None):
    title="Quelque six mille proverbes/Proverbes "+sec; u,rev=U("fr",title)
    d=dict(url=u,rev=f"oldid {rev}",stitle=f"Charles Cahier, « Quelque six mille proverbes » (Paris, Julien, Lanier et Cie, 1856), « Proverbes {sec} » — fr.wikisource (révision {rev})",
      rights="Ouvrage de 1856, domaine public.",prot=False,lang=lang,q=q,author=None,kind="proverb",work=f"Proverbe ({sec}) recueilli par Charles Cahier, « Quelque six mille proverbes »",year=1856,
      medium="proverbe",cats=["PROVERBE"],tones=tones,fr=fr,level="transcription Wikisource (texte établi d’après le fac-similé djvu de 1856), fac-similé non contrôlé par Grok Bot 2",grade="A",unc=list(unc or []))
    if olang: d["olang"]=olang; d["unc"].append(f"Témoin : traduction française publiée par Cahier (1856) ; original ({olang}) non contrôlé.")
    if fr: d["trby"]="Charles Cahier — traduction française publiée dans l’ouvrage (1856)"; d["trnote"]="Traduction française attestée, imprimée par Cahier (pas une traduction Grok Bot 2)."
    return d
def B(sec,q,it,fr,tones):
    title="Raccolta di proverbi bergamaschi/"+sec; u,rev=U("it",title)
    return dict(url=u,rev=f"oldid {rev}",stitle=f"Antonio Tiraboschi, « Raccolta di proverbi bergamaschi » (Bergame, 1875), section « {sec} » — it.wikisource (révision {rev})",
      rights="Ouvrage de 1875, domaine public (transcription Wikisource sous CC BY-SA).",prot=False,lang="lmo",q=q,author=None,kind="proverb",
      work=f"Proverbe bergamasque recueilli par Antonio Tiraboschi, section « {sec} »",year=1875,medium="proverbe",cats=["PROVERBE","DIALECTE"],tones=tones,fr=fr,
      level="transcription Wikisource « completo, ma ancora da rileggere » (non relue), fac-similé non contrôlé",grade="A",
      ctx=f"Glose italienne imprimée par Tiraboschi : « {it} ».",unc=[WT+" Établie d’après la glose italienne de Tiraboschi.","Transcription Wikisource signalée comme non relue."])
ITEMS=[
C("turcs","Qui cherche un ami sans défauts, reste sans ami.","fr",None,["WRY"],olang="tr"),
C("turcs","Dans le pays des aveugles, ferme les yeux.","fr",None,["IRONIC"],olang="tr"),
C("arabes","Si tu passes dans le pays des borgnes, fais-toi borgne.","fr",None,["IRONIC"],olang="ar"),
C("arabes","Habit d’emprunt ne tient pas chaud.","fr",None,["WRY"],olang="ar"),
C("arabes","Il vend sa vigne pour acheter un pressoir.","fr",None,["ABSURD","IRONIC"],olang="ar"),
C("chinois","Les plus jolis oiseaux sont en cage.","fr",None,["REFLECTIVE"],olang="zh"),
C("chinois","Quand les cuisiniers se battent, tout se refroidit ou se brûle.","fr",None,["FUNNY"],olang="zh"),
C("chinois","Beau tableau paie son cadre.","fr",None,["WRY"],olang="zh"),
C("indiens","Le juste doit imiter le bois du sandal, qui parfume la hache dont on le frappe.","fr",None,["TENDER","SOLEMN"],olang="und",unc=["Langue d’origine indienne non précisée par Cahier."]),
C("indiens","Le dard du mépris perce l’écaille de la tortue.","fr",None,["SOLEMN"],olang="und",unc=["Langue d’origine indienne non précisée par Cahier."]),
C("juifs","La nappe mise termine bien des disputes.","fr",None,["FUNNY","TENDER"],olang="und",unc=["Langue d’origine non précisée par Cahier."]),
C("juifs","Au sage, un signe suffit ; Au sot, à peine le bâton.","fr",None,["WRY"],olang="und",unc=["Langue d’origine non précisée par Cahier."]),
C("allemands","Das Alter ist ein Krankheit daran man sterben muss","de","La vieillesse est une maladie dont on meurt",["DARK"]),
C("allemands","Alte Kirchen haben dunkle Glæser","de","Les vieilles églises ont des vitraux sombres",["REFLECTIVE"]),
C("allemands","Kurze Abendmahlzeit Macht lange Lebenszeit","de","Abréger le souper, allonge la vie",["FUNNY"]),
C("espagnols","Buen abogado, mal vecino","es","Bon avocat, mauvais voisin",["CYNICAL"]),
C("espagnols","Quien abrojos siembra, espinas coge","es","Qui sème des chardons, recueille des piqûres",["WRY"]),
C("espagnols","En casa abierta, el justo peca","es","Maison ouverte, rend voleur l’homme honnête",["CYNICAL"]),
C("espagnols","Como canta el abad, responde el sacristan","es","Comme chante le curé, le magister répond",["IRONIC"]),
C("flamands","Een rotten appel in de mande, Maekt ook het gave fruyt te schande","nl","Pomme pourrie dans un panier, Fait rebuter toute la panerée",["WRY"],unc=["Néerlandais (flamand) ancien, graphie de l’édition."]),
B("Amicizia","Bisognerès viga di amìs ac a ca del diaol","Bisognerebbe avere degli amici anche a casa del diavolo","Il faudrait avoir des amis jusque chez le diable.",["FUNNY"]),
B("Amicizia","I veri amìs i è rar comè i mosche bianche","I veri amici sono rari come le mosche bianche","Les vrais amis sont rares comme les mouches blanches.",["WRY"]),
B("Fortuna","A la fortüna bisogna lassàga semper vèrt öna finestra","Alla fortuna bisogna lasciare sempre aperta una finestra","À la fortune, il faut toujours laisser une fenêtre ouverte.",["TENDER"]),
B("Fortuna","La ròba de fortüna la passa comè la lüna","La roba di fortuna passa come la luna","Le bien venu par chance passe comme la lune.",["REFLECTIVE"]),
B("Giuoco","Mat chi mèt e mat chi nó mèt","È pazzo chi giuoca al lotto, ed è pazzo chi non giuoca","Fou qui mise, et fou qui ne mise pas.",["ABSURD","FUNNY"]),
B("Giuoco","Chi zöga, nó dorma","Chi giuoca, non dorme","Qui joue ne dort pas.",["WRY"]),
B("Giuoco","Ol zöc l’è bel quando l’è cört","Il giuoco è bello quando è corto","Le jeu est beau quand il est court.",["WRY"]),
B("Bisogno, necessità","Mèi che negót, ègia balèm","Meglio che nulla, vecchia balliamo","Mieux que rien, la vieille, dansons !",["FUNNY"]),
B("Bisogno, necessità","In mancansa de caai a s’fa trotà di asegn","In mancanza di cavalli si fanno trottare degli asini","Faute de chevaux, on fait trotter des ânes.",["FUNNY","WRY"]),
B("Bisogno, necessità","A sto mond gh’è nissù de nessessare","A questo mondo nessuno è necessario","En ce monde, personne n’est nécessaire.",["DARK"]),
B("Fatti e parole","Chi no öl ered al sant, erede al miràcol","Chi non vuol credere al santo, creda al miracolo","Qui ne veut pas croire au saint, qu’il croie au miracle.",["WRY"]),
B("Fatti e parole","L’è belfà a criticà, bisogna proà a fa","È facile criticare, bisogna provarsi a fare","Il est facile de critiquer ; il faut essayer de faire.",["WRY"]),
B("Debiti, imprestiti, mallevadorie","O pagà, o pregà, o scapà","O pagare, o pregare, o scappare","Ou payer, ou prier, ou s’enfuir.",["FUNNY"]),
B("Debiti, imprestiti, mallevadorie","A pagà ü dèbet, a s’fa ü crèdet","Pagando un debito si fa un credito","En payant une dette, on se fait un crédit.",["WRY"]),
]
