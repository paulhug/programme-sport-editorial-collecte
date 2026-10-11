def NP(u,author,year,title,q,lang,fr,tones,ctx="",unc=None):
    return dict(url=u,stitle=f"{author} — Conférence Nobel de littérature {year}, « {title} », PDF en langue originale (NobelPrize.org)",rights="Conférence du lauréat ; © The Nobel Foundation (reproduction de larges extraits soumise à autorisation). Extrait court ; revue juridique requise.",prot=True,
      lang=lang,q=q,author=author,work=f"Conférence Nobel de littérature {year} « {title} »",year=year,medium="discours",cats=["LITTERATURE","DISCOURS"],tones=tones,fr=fr,ctx=ctx,
      level="PDF officiel de la Fondation Nobel, version en langue originale (texte extrait par pdftotext)",grade="A",ref=u,
      unc=["Traduction française de travail Grok Bot 2, non officielle."]+(unc or []))
MY="https://www.nobelprize.org/uploads/2018/06/yan-lecture_ki.pdf"; HK="https://www.nobelprize.org/uploads/2024/12/han-lecture-korean.pdf"
ITEMS=[
NP(MY,"莫言 (Mo Yan)",2012,"讲故事的人","用嘴说出的话随风而散，用笔写出的话永不磨灭。","zh","Les paroles dites de bouche s’envolent avec le vent ; les paroles écrites à la plume ne s’effacent jamais.",["REFLECTIVE"]),
NP(MY,"莫言 (Mo Yan)",2012,"讲故事的人","“难道我不是人吗？”","zh","« Est-ce que je ne suis pas quelqu’un, moi ? »",["FUNNY","IRONIC"],ctx="Réponse du jeune Mo Yan à un officier qui, entrant dans le bureau, demande : « Personne ? »"),
NP(HK,"한강 (Han Kang)",2024,"빛과 실","우리는 결국 식물이 될 수 없다.","ko","Nous ne pouvons pas, finalement, devenir des plantes.",["DARK","REFLECTIVE"],ctx="À propos de « La Végétarienne » et du roman suivant."),
NP(HK,"한강 (Han Kang)",2024,"빛과 실","과거가 현재를 도울 수 있는가?","ko","Le passé peut-il aider le présent ?",["SOLEMN"],ctx="Question retournée pendant l’écriture de « Celui qui revient » (Gwangju, 1980)."),
NP(HK,"한강 (Han Kang)",2024,"빛과 실","하나의 장편소설을 쓸 때마다 나는 질문들을 견디며 그 안에 산다.","ko","Chaque fois que j’écris un roman, j’endure des questions et je vis à l’intérieur.",["REFLECTIVE"]),
]
