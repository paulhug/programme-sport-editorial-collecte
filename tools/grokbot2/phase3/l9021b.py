def G(n,stitle,rights,q,lang,fr,work,year,tones,trby=None,olang=None,unc=None,ctx="",kind="proverb"):
    d=dict(url=f"https://www.gutenberg.org/cache/epub/{n}/pg{n}.txt",stitle=stitle,rights=rights,prot=False,lang=lang,q=q,author=None,kind=kind,work=work,year=year,
      medium="proverbe",cats=["PROVERBE"],tones=tones,fr=fr,level="transcription Project Gutenberg d’une édition imprimée ; fac-similé non contrôlé",grade="A",ctx=ctx,unc=unc or [])
    if olang: d["olang"]=olang
    if trby: d["trby"]=trby; d["trnote"]="Traduction française attestée, imprimée dans l’ouvrage source (pas une traduction Grok Bot 2)."
    return d
LV=("Jean de La Véprie, « Les proverbes communs » (vers 1495) — Project Gutenberg n° 64130","Recueil de la fin du XVe siècle, domaine public.")
JS=("Artur Landsberger (éd.), « Jüdische Sprichwörter » (Leipzig, 1912) — Project Gutenberg n° 54248","Édition de 1912 ; Landsberger mort en 1933 : domaine public.")
CE=("Emanuele Celesia, « Linguaggio e proverbi marinareschi » (Gênes, 1884) — Project Gutenberg n° 48070","Ouvrage de 1884, domaine public.")
QF=("P.-M. Quitard, « Proverbes sur les femmes, l’amitié, l’amour et le mariage » (1861) — Project Gutenberg n° 63380","Ouvrage de 1861, domaine public.")
QD=("P.-M. Quitard, « Dictionnaire étymologique, historique et anecdotique des proverbes » (1842) — Project Gutenberg n° 51631","Ouvrage de 1842, domaine public.")
MF="Moyen français ; graphie de l’édition. Traduction française moderne de travail Grok Bot 2, non officielle."
ITEMS=[
G(64130,*LV,"Aux grans pescheurs eschapent les anguillez.","frm","Aux grands pêcheurs échappent les anguilles.","Les proverbes communs (Jean de La Véprie)",1495,["WRY"],unc=[MF]),
G(64130,*LV,"Besoing fait vielle trotter.","frm","Besoin fait trotter la vieille.","Les proverbes communs (Jean de La Véprie)",1495,["FUNNY"],unc=[MF]),
G(64130,*LV,"Beaulté sans bonté ne vault riens.","frm","Beauté sans bonté ne vaut rien.","Les proverbes communs (Jean de La Véprie)",1495,["REFLECTIVE"],unc=[MF]),
G(64130,*LV,"Belle chiere vault ung mets.","frm","Bon accueil vaut un plat.","Les proverbes communs (Jean de La Véprie)",1495,["TENDER"],unc=[MF,"« Chiere » : visage, accueil."]),
G(54248,*JS,"Wer ertrinken soll, ertrinkt in einem Löffel Wasser.","de","Qui doit se noyer se noie dans une cuillerée d’eau.","Proverbe yiddish, version allemande d’Artur Landsberger",1912,["DARK","WRY"],olang="yi",unc=["Témoin allemand d’un proverbe juif d’Europe de l’Est, langue d’origine présumée yiddish ; original yiddish non contrôlé.","Traduction française de travail Grok Bot 2, non officielle."]),
G(54248,*JS,"Frag' einen Feind um Rat, und mach es umgekehrt.","de","Demande conseil à un ennemi, et fais le contraire.","Proverbe yiddish, version allemande d’Artur Landsberger",1912,["WRY"],olang="yi",unc=["Langue d’origine présumée yiddish ; original non contrôlé.","Traduction française de travail Grok Bot 2, non officielle."]),
G(54248,*JS,"Iß dich satt, bevor du Kinder kriegst.","de","Mange à ta faim avant d’avoir des enfants.","Proverbe yiddish, version allemande d’Artur Landsberger",1912,["FUNNY"],olang="yi",unc=["Langue d’origine présumée yiddish ; original non contrôlé.","Traduction française de travail Grok Bot 2, non officielle."]),
G(48070,*CE,"Il vino non ha timone.","it","Le vin n’a pas de gouvernail.","Proverbe marin italien recueilli par Emanuele Celesia",1884,["WRY"],unc=["Traduction française de travail Grok Bot 2, non officielle."]),
G(48070,*CE,"E’ darebbe fondo a una nave di sughero.","it","Il ferait couler un navire de liège.","Proverbe marin italien recueilli par Emanuele Celesia",1884,["FUNNY"],unc=["Traduction française de travail Grok Bot 2, non officielle."]),
G(48070,*CE,"Tempesta senz’acqua.","it","Tempête sans eau.","Locution marine italienne recueillie par Emanuele Celesia",1884,["FUNNY"],ctx="Celesia : « Si dice di coloro che mangiano senza bere » (se dit de ceux qui mangent sans boire).",unc=["Traduction française de travail Grok Bot 2, non officielle."]),
G(48070,*CE,"Andare colla vela a mezz’arbore.","it","Aller la voile à mi-mât.","Locution marine italienne recueillie par Emanuele Celesia",1884,["WRY"],ctx="Celesia : se dit de qui se contente du médiocre.",unc=["Traduction française de travail Grok Bot 2, non officielle."]),
G(63380,*QF,"No hay mejor espejo que el amigo viejo.","es","Il n'y a pas de plus fidèle miroir qu'un vieil ami.","Proverbe espagnol cité par Quitard",1861,["TENDER"],trby="P.-M. Quitard — traduction publiée dans l’ouvrage (1861)"),
G(63380,*QF,"Freundes Stimme, Gottes Stimme.","de","Conseil d'ami, conseil de Dieu.","Proverbe allemand cité par Quitard",1861,["SOLEMN"],trby="P.-M. Quitard — traduction publiée dans l’ouvrage (1861)"),
G(63380,*QF,"Cad' amic que s'y found demoro tout en crasso.","oc","Chaque ami qui s'y fond demeure tout en crasse.","Vers proverbial en patois aveyronnais cité par Quitard",1861,["CYNICAL"],trby="P.-M. Quitard — traduction publiée dans l’ouvrage (1861)",ctx="À propos des amitiés éprouvées comme au creuset."),
G(63380,*QF,"Pluralité d'amis, nullité d'amis.","fr",None,"Proverbe français cité par Quitard",1861,["WRY"]),
G(51631,*QD,"Avaleur de charrettes ferrées.","fr",None,"Locution proverbiale expliquée par Quitard",1842,["FUNNY"],kind="proverb",ctx="Se dit d’un fanfaron."),
G(51631,*QD,"Au bout du fossé la culbute.","fr",None,"Locution proverbiale expliquée par Quitard",1842,["DARK","WRY"]),
G(51631,*QD,"La glose d’Orléans est pire que le texte.","fr",None,"Locution proverbiale expliquée par Quitard",1842,["IRONIC"]),
G(51631,*QD,"Devenir d’évêque meunier.","fr",None,"Locution proverbiale expliquée par Quitard",1842,["IRONIC"]),
]
