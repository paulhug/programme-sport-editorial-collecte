exec(open("wsh.py").read())
def TB(sec,q,fr,t,gloss):
    d=WS("it",f"Raccolta di proverbi bergamaschi/{sec}",q,fr,t,None,f"Proverbe bergamasque, A. Tiraboschi, Raccolta di proverbi bergamaschi (Bergame, 1875), section « {sec} »",1875,"proverbe",["PROVERBE","ITALIE","LOMBARDIE","DIALECTE"],
      "Recueil publié en 1875 ; Tiraboschi mort en 1883 : domaine public.","transcription it.wikisource liée au fac-similé (texte « completo, ma ancora da rileggere » : non relu par les contributeurs) ; fac-similé non contrôlé par Grok Bot 2",
      kind="proverb",ctx=f"Équivalent italien donné par Tiraboschi : « {gloss} ».",
      unc=["Dialecte bergamasque (lombard oriental) dans la graphie de Tiraboschi ; codé « it » faute de code dialectal dans les conventions du lot.","Transcription Wikisource non relue (SAL 75 %)."])
    d["stitle"]=d["stitle"].replace("None, ","Antonio Tiraboschi (éd.), "); return d
ITEMS=[
TB("Ira, collera","La rabia de la sira sàlvela per la matina","La colère du soir, garde-la pour le matin",["WRY"],"La collera della sera va serbata alla mattina"),
TB("Ira, collera","Quando ’l gós l’è pié, bisogna che l’isćiòpe","Quand le gosier est plein, il faut qu’il éclate",["WRY"],"Quando il gozzo è pieno, bisogna che scoppii"),
TB("Famiglia","I sćèć i è compàgn di póe; i mangia töć i momènć","Les gamins sont comme les poulets : ils mangent à tout moment",["FUNNY"],"i ragazzi sono come i polli; mangiano ad ogni momento"),
TB("Famiglia","Chi gh’à madrégna, gh’à padrégn","Qui a une marâtre a un parâtre",["CYNICAL"],"Chi ha matrigna, ha patrigno"),
TB("Famiglia","Dés fiöi no manté miga ü pader","Dix enfants ne nourrissent pas un père",["CYNICAL","WRY"],"Dieci figli non mantengono un padre"),
TB("Economia domestica","Grassa cüsina, magher testamènt","Cuisine grasse, testament maigre",["WRY","CYNICAL"],"Grassa cucina, magro testamento"),
TB("Economia domestica","Töte i ròbe i vé a tai, fina i onge d’ pelà l’ ai","Tout finit par servir, même les ongles pour peler l’ail",["FUNNY","ABSURD"],"Tutte le cose vengono a taglio, perfino le unghie per pelar l’aglio"),
]
