exec(open("wsh.py").read())
SV="Osudy dobrého vojáka Švejka za světové války"
def SW(ch,q,fr,t,ctx="",who="Švejk"):
    return WS("cs",f"{SV}/{ch}",q,fr,t,"Jaroslav Hašek",f"Osudy dobrého vojáka Švejka za světové války (1921-1923), « {ch} » (éd. Československý spisovatel, 1983)",1921,"roman",["LITTERATURE","HUMOUR","TCHEQUIE","HISTOIRE"],
      "Hašek mort en 1923 : domaine public (PD old 70).","transcription cs.wikisource d’après la 32e éd. (Československý spisovatel, Prague, 1983), fournie par la Bibliothèque municipale de Prague ; édition imprimée non contrôlée",ctx=ctx,
      unc=["Réplique du personnage ("+who+")."] if who else [])
LA=lambda q,fr,t,ctx="":WS("es","Vuelva usted mañana",q,fr,t,"Mariano José de Larra","« Vuelva usted mañana », El Pobrecito Hablador, n° 11 (1833)",1833,"article",["LITTERATURE","HUMOUR","ESPAGNE","SATIRE"],
  "Larra mort en 1837 : domaine public.","transcription es.wikisource de l’article paru dans El Pobrecito Hablador (1833) ; édition imprimée non identifiée sur la page, non contrôlée",ctx=ctx,unc=["Édition imprimée exacte de la transcription non identifiée."])
ITEMS=[
SW("Švejk před soudními lékaři","Soudní lékaři jsou lidi, a lidi mají svoje chyby.","Les médecins légistes sont des hommes, et les hommes ont leurs défauts.",["WRY","CYNICAL"]),
SW("Švejk před soudními lékaři","„Já ho prosím nevážil,“ se svým milým úsměvem odpověděl Švejk.","« Je ne l’ai pas pesé, s’il vous plaît », répondit Švejk avec son aimable sourire.",["ABSURD","FUNNY"],ctx="À la question des psychiatres : « Le radium est-il plus lourd que le plomb ? »",who=""),
SW("Švejk na policejním ředitelství v Salmově ulici","„Pak jste ztracenej,“ zádumčivě řekl Švejk.","« Alors vous êtes perdu », dit Švejk d’un air songeur.",["DARK","FUNNY"],who=""),
SW("Švejk na policejním ředitelství v Salmově ulici","Abychom se smířili, museli nás oba zatknout, a hned to bylo v odpoledníčku.","Pour qu’on se réconcilie, il a fallu nous arrêter tous les deux, et c’était aussitôt dans le journal de l’après-midi.",["ABSURD","FUNNY"]),
SW("Švejk vojenským sluhou u polního kuráta","„Politickej jsem až moc,“ usmál se Švejk.","« Politique, je le suis même beaucoup trop », sourit Švejk.",["IRONIC","FUNNY"],who=""),
SW("Švejk vojenským sluhou u polního kuráta","„Velice dobře, je bez sirek a nemůže nikomu připálit.","« Très bien, il est sans allumettes et ne peut mettre le feu à personne.",["ABSURD","FUNNY"],who="l’aumônier Katz"),
LA("La pereza es la verdadera intriga;","La paresse est la véritable intrigue ;",["CYNICAL","WRY"]),
LA("-Sería lástima que se acabara el modo de hacer mal las cosas.","Ce serait dommage que disparaisse la manière de mal faire les choses.",["IRONIC","CYNICAL"],ctx="Propos ironique de Fígaro (le narrateur) face à un défenseur de la routine."),
]
LC=lambda q,fr,t,ctx="":WS("es","El castellano viejo",q,fr,t,"Mariano José de Larra","« El castellano viejo », El Pobrecito Hablador (1832)",1832,"article",["LITTERATURE","HUMOUR","ESPAGNE","SATIRE"],
  "Larra mort en 1837 : domaine public.","transcription es.wikisource de l’article de 1832 ; édition imprimée non identifiée sur la page, non contrôlée",ctx=ctx,unc=["Édition imprimée exacte de la transcription non identifiée."])
ITEMS+=[
LC("un día malo, dije para mí, cualquiera lo pasa;","un mauvais jour, me dis-je, tout le monde le supporte ;",["WRY","CYNICAL"]),
LC("llama a la urbanidad hipocresía, y a la decencia monadas;","il appelle la politesse hypocrisie, et la décence simagrées ;",["CYNICAL"]),
]
