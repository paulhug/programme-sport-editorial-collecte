def AK(url,teihon,title_fr,q,fr,t,year,medium,ctx="",who=None,unc=()):
    d=dict(url=url,stitle=f"芥川龍之介 (Akutagawa Ryūnosuke), {title_fr} — Aozora Bunko, 底本 : {teihon}",rev="page consultée le 2026-10-12",
      rights="Akutagawa mort en 1927 : domaine public.",prot=False,lang="ja",q=q,author="芥川龍之介 (Akutagawa Ryūnosuke)",kind=("fiction_quote" if who else "real_quote"),
      work=title_fr,year=year,medium=medium,cats=["LITTERATURE","JAPON","PHILOSOPHIE"],tones=t,fr=fr,
      level=f"transcription Aozora Bunko avec édition de base identifiée (底本 : {teihon}), saisie et relecture bénévoles ; édition imprimée non contrôlée",grade="A",ctx=ctx,
      unc=list(unc)+["Texte japonais : budget de mots de l’outil inopérant ; limité volontairement à 3 phrases courtes par source."])
    if who: d["who"]=who
    return d
SJ="https://www.aozora.gr.jp/cards/000879/files/158_15132.html"; SJT="昭和文学全集 第1巻（小学館, 1987）"
AH="https://www.aozora.gr.jp/cards/000879/files/19_14618.html"; AHT="現代日本文学大系43 芥川龍之介集（筑摩書房, 1968）"
KM="https://www.aozora.gr.jp/cards/000879/files/92_14545.html"; KMT="芥川龍之介全集2（ちくま文庫, 筑摩書房, 1986）"
ITEMS=[
AK(SJ,SJT,"侏儒の言葉 (Paroles d’un pygmée, 1923-1927)","道徳は常に古着である。","La morale est toujours un vêtement d’occasion.",["CYNICAL"],1923,"aphorismes",ctx="Section « 修身 » (Morale)."),
AK(SJ,SJT,"侏儒の言葉 (Paroles d’un pygmée, 1923-1927)","人生は落丁の多い書物に似ている。","La vie ressemble à un livre auquel il manque beaucoup de pages.",["PHILOSOPHICAL","DARK"],1923,"aphorismes"),
AK(SJ,SJT,"侏儒の言葉 (Paroles d’un pygmée, 1923-1927)","阿呆はいつも彼以外の人人を悉く阿呆と考えている。","L’imbécile pense toujours que tous les autres que lui sont des imbéciles.",["CYNICAL","FUNNY"],1923,"aphorismes",ctx="Section « 阿呆 » (L’imbécile)."),
AK(AH,AHT,"或阿呆の一生 (Vie d’un idiot, 1927)","人生は一行のボオドレエルにも若かない。","La vie ne vaut pas une seule ligne de Baudelaire.",["DARK","PHILOSOPHICAL"],1927,"récit autobiographique",ctx="Pensée du jeune homme en haut de l’échelle d’une librairie, regardant les clients.",who="« il », double autobiographique de l’auteur",unc=["Orthographe ancienne (歴史的仮名遣) conservée par l’édition de base."]),
AK(KM,KMT,"蜘蛛の糸 (Le Fil de l’araignée, 1918)","こら、罪人ども。この蜘蛛の糸は己のものだぞ。","Hé, vous autres damnés ! Ce fil d’araignée est à moi !",["DARK","IRONIC"],1918,"conte",who="Kandata, le brigand damné",ctx="Juste avant que le fil ne se rompe."),
]
