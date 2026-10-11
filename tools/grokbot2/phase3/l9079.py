def AO(url,teihon,title_fr,q,fr,t,year,ctx="",who=None):
    d=dict(url=url,stitle=f"夏目漱石 (Natsume Sōseki), {title_fr} — Aozora Bunko, 底本 : {teihon}",rev="page consultée le 2026-10-12",
      rights="Natsume Sōseki mort en 1916 : domaine public.",prot=False,lang="ja",q=q,author="夏目漱石 (Natsume Sōseki)",kind=("fiction_quote" if who else "real_quote"),
      work=title_fr,year=year,medium="roman",cats=["LITTERATURE","JAPON","HUMOUR"],tones=t,fr=fr,
      level=f"transcription Aozora Bunko avec édition de base identifiée (底本 : {teihon}), saisie et relecture bénévoles ; édition imprimée non contrôlée",grade="A",ctx=ctx,
      unc=["Narrateur fictif, pas une déclaration de Sōseki.","Texte japonais : le budget de 25 « mots » de l’outil (séparés par des espaces) est inopérant ; limité volontairement à 3 phrases courtes par source."])
    if who: d["who"]=who
    return d
BO="https://www.aozora.gr.jp/cards/000148/files/752_14964.html"; BT="ちくま日本文学全集　夏目漱石（筑摩書房, 1992）"
NE="https://www.aozora.gr.jp/cards/000148/files/789_14547.html"; NT="夏目漱石全集1（ちくま文庫, 筑摩書房, 1987）"
ITEMS=[
AO(BO,BT,"坊っちゃん (Botchan, 1906)","野だの云う事は言語はあるが意味がない、漢語をのべつに陳列するぎりで訳が分らない。","Ce que dit Noda, ce sont des mots sans aucun sens : il étale des termes savants à la file, on n’y comprend rien.",["CYNICAL","FUNNY"],1906,who="le narrateur, « Botchan »"),
AO(BO,BT,"坊っちゃん (Botchan, 1906)","正直に白状してしまうが、おれは勇気のある割合に智慧が足りない。","Je l’avoue franchement : pour le courage que j’ai, je manque d’intelligence.",["WRY","FUNNY"],1906,who="le narrateur, « Botchan »"),
AO(BO,BT,"坊っちゃん (Botchan, 1906)","校長は狸、教頭は赤シャツ、英語の教師はうらなり、数学は山嵐、画学はのだいこ。","Le directeur, c’est le Blaireau ; le sous-directeur, Chemise rouge ; le prof d’anglais, la Courge pâle ; celui de maths, la Tempête ; celui de dessin, le Bouffon.",["FUNNY","IRONIC"],1906,who="le narrateur, « Botchan »",ctx="Les surnoms qu’il donne à ses collègues dès son arrivée."),
AO(NE,NT,"吾輩は猫である (Je suis un chat, 1905-1906)","人間は自分よりほかに笑えるものが無いように思っているのは間違いである。","Les humains ont tort de croire qu’il n’y a qu’eux qui sachent rire.",["IRONIC"],1905,who="le chat narrateur"),
AO(NE,NT,"吾輩は猫である (Je suis un chat, 1905-1906)","真似をする点において蝉は人間に劣らぬくらい馬鹿である。","Pour ce qui est d’imiter, la cigale est aussi bête que l’humain.",["CYNICAL","FUNNY"],1905,who="le chat narrateur"),
AO(NE,NT,"吾輩は猫である (Je suis un chat, 1905-1906)","だから人から珍重される人間ほど怪しいものはない。","C’est pourquoi rien n’est plus suspect qu’un humain que les autres tiennent en haute estime.",["CYNICAL"],1905,who="le chat narrateur"),
]
