def AZ(author,died,url,teihon,title_fr,q,fr,t,year,medium="roman",ctx="",who=None,unc=()):
    d=dict(url=url,stitle=f"{author}, {title_fr} — Aozora Bunko, 底本 : {teihon}",rev="page consultée le 2026-10-12",
      rights=f"Auteur mort en {died} : domaine public au Japon et dans l’UE.",prot=False,lang="ja",q=q,author=author,kind=("fiction_quote" if who else "real_quote"),
      work=title_fr,year=year,medium=medium,cats=["LITTERATURE","JAPON"],tones=t,fr=fr,
      level=f"transcription Aozora Bunko avec édition de base identifiée (底本 : {teihon}), saisie et relecture bénévoles ; édition imprimée non contrôlée",grade="A",ctx=ctx,
      unc=list(unc)+["Texte japonais : budget de mots de l’outil inopérant ; limité volontairement à 3 phrases courtes par source."])
    if who: d["who"]=who
    return d
SO="夏目漱石 (Natsume Sōseki)"; DA="太宰治 (Dazai Osamu)"
KU="https://www.aozora.gr.jp/cards/000148/files/776_14941.html"; KT="夏目漱石全集3（ちくま文庫, 筑摩書房, 1987）"
NS="https://www.aozora.gr.jp/cards/000035/files/301_14912.html"; NT="人間失格（新潮文庫, 新潮社, 1952 ; 改版 1985）"
HM="https://www.aozora.gr.jp/cards/000035/files/1567_14913.html"; HT="太宰治全集3（ちくま文庫, 筑摩書房, 1988）"
ITEMS=[
AZ(SO,1916,KU,KT,"草枕 (Oreiller d’herbes, 1906)","智に働けば角が立つ。情に棹させば流される。意地を通せば窮屈だ。","Agir par l’intellect, c’est se heurter ; se laisser porter par le sentiment, c’est être emporté ; s’obstiner, c’est être à l’étroit.",["PHILOSOPHICAL","WRY"],1906,ctx="Incipit : méditation du peintre-narrateur sur un chemin de montagne.",who="le peintre narrateur"),
AZ(SO,1916,KU,KT,"草枕 (Oreiller d’herbes, 1906)","とかくに人の世は住みにくい。","Quoi qu’on fasse, le monde des hommes est difficile à habiter.",["PHILOSOPHICAL","DARK"],1906,who="le peintre narrateur"),
AZ(SO,1916,KU,KT,"草枕 (Oreiller d’herbes, 1906)","どこへ越しても住みにくいと悟った時、詩が生れて、画が出来る。","Quand on comprend que, où qu’on aille, il est difficile d’y vivre, alors naît la poésie et se fait la peinture.",["PHILOSOPHICAL"],1906,who="le peintre narrateur"),
AZ(DA,1948,NS,NT,"人間失格 (La Déchéance d’un homme, 1948)","恥の多い生涯を送って来ました。","J’ai mené une vie pleine de honte.",["DARK"],1948,ctx="Première phrase du « premier cahier ».",who="Ōba Yōzō, auteur fictif des cahiers"),
AZ(DA,1948,NS,NT,"人間失格 (La Déchéance d’un homme, 1948)","世間とは、いったい、何の事でしょう。人間の複数でしょうか。","Le « monde », qu’est-ce que c’est, au juste ? Le pluriel d’être humain ?",["CYNICAL","PHILOSOPHICAL"],1948,who="Ōba Yōzō"),
AZ(DA,1948,NS,NT,"人間失格 (La Déchéance d’un homme, 1948)","いまは自分には、幸福も不幸もありません。","À présent, il n’y a pour moi ni bonheur ni malheur.",["DARK"],1948,who="Ōba Yōzō"),
AZ(DA,1948,HM,HT,"走れメロス (Cours, Melos !, 1940)","メロスには政治がわからぬ。","Melos ne comprenait rien à la politique.",["WRY"],1940,medium="nouvelle",ctx="Juste après « Melos était furieux » (incipit)."),
]
