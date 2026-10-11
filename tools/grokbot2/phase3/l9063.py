exec(open("wsh.py").read())
def KR(t,q,fr,tones,ctx="",fable=True):
    return WS("pl",f"Bajki i przypowieści (1856)/{t}",q,fr,tones,"Ignacy Krasicki",f"Bajki i przypowieści, fable « {t} » (éd. K. J. Turowski, Biblioteka Polska, Sanok, 1856)",1779,"fable",["LITTERATURE","POLOGNE","HUMOUR","FABLE"],
      "Krasicki mort en 1801, édition 1856 : domaine public.","transcription pl.wikisource de l’édition de Sanok (1856), liée au fac-similé ; fac-similé non contrôlé",ctx=ctx,
      unc=(["Vers cités sur deux lignes : saut de vers rendu par un espace."] if not fable else [])+["Date : recueil publié en 1779 ; texte suivant l’édition de 1856 (graphie de cette édition)."])
ITEMS=[
KR("Komar i mucha","Gdy to mówił, wpadł w świecę i w ogniu się spalił.","Tandis qu’il disait cela, il tomba dans la chandelle et brûla dans le feu.",["DARK","IRONIC"],ctx="Le moustique, qui plaignait la mouche noyée de ne pas voler plus haut."),
KR("Szczurek i matka","Najokrutniejszy taki, co gryzie, a pieści.","Le plus cruel est celui qui mord en caressant.",["CYNICAL"]),
KR("Malarze","Piotr malował podobne, Jan piękniejsze twarze.","Pierre peignait des visages ressemblants, Jean des visages embellis.",["CYNICAL","WRY"],ctx="Réponse à la question : pourquoi le bon peintre était pauvre et le mauvais riche ?"),
KR("Wilczki","Oto strzelec was pozwie, a kuśnierz osądzi.","Voici que le chasseur vous citera en justice, et le fourreur rendra le jugement.",["DARK","FUNNY"],ctx="Aux trois louveteaux qui se disputent pour savoir lequel est le plus beau."),
KR("Słowik i szczygieł","A ja tego, rzekł słowik, który mnie osądził.","Et moi, je plains, dit le rossignol, celui qui m’a jugé.",["IRONIC"]),
KR("Ptak i osieł","Mnie?... jakem się odezwał, zarazem go zgłuszył.","Moi ?... dès que j’ai ouvert la bouche, je l’ai couvert.",["FUNNY","ABSURD"],ctx="Réponse de l’âne, interrogé sur le chant du rossignol."),
KR("Rybka mała i szczupak","Rzekła rybka: Dobrze to czasem bydź i małą.","Le petit poisson dit : Il est bon parfois d’être petit.",["WRY"]),
KR("Dewotka","Uchowaj panie boże! takiej pobożności.","Préserve-nous, Seigneur Dieu, d’une telle piété !",["IRONIC","CYNICAL"],ctx="La dévote bat sa servante en récitant « pardonne-nous nos offenses »."),
KR("Filozof i orator","My się na tem, chłop rzecze, nie znamy, Wolałbym jednak obraz, aniżeli ramy.","Nous n’y connaissons rien, dit le paysan, mais je préférerais pourtant le tableau au cadre.",["WRY","FUNNY"],fable=False),
]
