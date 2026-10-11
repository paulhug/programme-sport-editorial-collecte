def N(cat,slug,q,author,fr,tones,lang="en",native=True,**k):
    y=int(slug.split("/")[0]); u=f"https://www.nobelprize.org/prizes/{cat}/{slug}/speech/"
    pr={"physics":"Physics","medicine":"Physiology or Medicine"}[cat]
    d=dict(url=u,stitle=f"{author} — Banquet speech, Nobel Prize in {pr} {y} (NobelPrize.org)",
      rights="Discours du lauréat ; © The Nobel Foundation. Extrait court ; revue juridique requise avant toute diffusion.",prot=True,
      lang=lang,q=q,author=author,work=f"Discours au banquet Nobel {y}",year=y,medium="discours",cats=["SCIENCE","DISCOURS"],tones=tones,fr=fr,
      level="transcription officielle en ligne (Fondation Nobel)",grade="A",ref=u,**k)
    if not native: d.setdefault("unc",[]).append("Langue réellement prononcée non contrôlée : le texte en ligne peut être une traduction publiée par la Fondation Nobel.")
    return d
P="physics"; M="medicine"
ITEMS=[
N(P,"1954/born","The human mind is conservative, and the scientist makes no exception from this rule.","Max Born","L’esprit humain est conservateur, et le scientifique ne fait pas exception à cette règle.",["WRY"],native=False),
N(P,"1955/kusch","Science is the greatest creative impulse of our time.","Polykarp Kusch","La science est la plus grande impulsion créatrice de notre temps.",["SOLEMN"]),
N(P,"1952/purcell","No walls of secrecy or suspicion divide us.","Edward M. Purcell","Aucun mur de secret ni de soupçon ne nous sépare.",["SOLEMN"]),
N(P,"1959/chamberlain","To him this edifice is a beautiful structure, although it will never be finished.","Owen Chamberlain","Pour lui, cet édifice est une belle construction, même s’il ne sera jamais achevé.",["REFLECTIVE"]),
N(P,"1969/gell-mann","For me, the study of these laws is inseparable from a love of Nature in all its manifestations.","Murray Gell-Mann","Pour moi, l’étude de ces lois est inséparable d’un amour de la Nature dans toutes ses manifestations.",["TENDER"]),
N(P,"1975/mottelson","It is the very essence of science that it is common for all mankind.","Ben R. Mottelson","Il est de l’essence même de la science d’être commune à toute l’humanité.",["SOLEMN"]),
N(P,"1979/salam","The creation of Physics is the shared heritage of all mankind.","Abdus Salam","La création de la physique est l’héritage partagé de toute l’humanité.",["SOLEMN"]),
N(P,"1983/chandrasekhar","This is our triumph; this is our consolation.","Subrahmanyan Chandrasekhar","C’est notre triomphe ; c’est notre consolation.",["MELANCHOLIC"]),
N(P,"1991/gennes","But in those days I still had some common sense, I said: No, this is too hard.","Pierre-Gilles de Gennes","Mais à l’époque j’avais encore du bon sens, j’ai dit : non, c’est trop difficile.",["FUNNY"],native=False),
N(P,"1993/taylor","We sought no other reward than the pleasure of an exciting journey.","Joseph H. Taylor Jr.","Nous ne cherchions d’autre récompense que le plaisir d’un voyage passionnant.",["TENDER"]),
N(P,"1997/cohen-tannoudji","It is during the hours of darkness that it is most glorious to believe in the light","Claude Cohen-Tannoudji","C’est pendant les heures sombres qu’il est le plus beau de croire à la lumière",["SOLEMN"],native=False,unc=["Phrase entre guillemets dans le discours : citation d’un autre auteur (traditionnellement rattachée à Rostand, Chantecler), non vérifiée ici."]),
N(P,"1998/laughlin","And of course, we have all been babies.","Robert B. Laughlin","Et bien sûr, nous avons tous été des bébés.",["FUNNY"]),
N(P,"2004/gross","Indeed, the most important product of knowledge is ignorance.","David J. Gross","En vérité, le produit le plus important du savoir, c’est l’ignorance.",["IRONIC","REFLECTIVE"]),
N(P,"2006/mather","Everybody asks that question, but I don’t have an answer.","John C. Mather","Tout le monde pose cette question, mais je n’ai pas de réponse.",["WRY"]),
N(P,"2010/geim","Science is not immune from such pressures.","Andre Geim","La science n’est pas à l’abri de telles pressions.",["DRY"]),
N(P,"2016/haldane","Quantum mechanics is notoriously difficult to explain to the general public.","F. Duncan M. Haldane","La mécanique quantique est notoirement difficile à expliquer au grand public.",["WRY"]),
N(P,"2018/strickland","Now, not everyone thinks physics is fun, but I do.","Donna Strickland","Tout le monde ne trouve pas la physique amusante, mais moi oui.",["FUNNY"]),
N(P,"2019/peebles","Research such as ours is driven by the human imperative to understand where we are.","James Peebles","Une recherche comme la nôtre est portée par l’impératif humain de comprendre où nous sommes.",["REFLECTIVE"]),
N(P,"2023/lhuillier","Science is truly international and unites people across borders.","Anne L’Huillier","La science est vraiment internationale et unit les gens par-delà les frontières.",["SOLEMN"],native=False),
N(M,"1963/eccles","There is absolutely no possible place for man to live other than on this earth.","John Eccles","Il n’existe absolument aucun autre endroit où l’homme puisse vivre que cette Terre.",["SOLEMN"]),
N(M,"1966/rous","I shoot it at you as if it were an arrow: The Future is yours!","Peyton Rous","Je vous la décoche comme une flèche : l’avenir est à vous !",["HEROIC"]),
N(M,"1972/edelman","Science is imagination in the service of the verifiable truth and that service is indeed communal.","Gerald M. Edelman","La science est l’imagination au service de la vérité vérifiable, et ce service est bel et bien collectif.",["REFLECTIVE"]),
N(M,"1976/blumberg","human values and science cannot be separated","Baruch S. Blumberg","valeurs humaines et science ne peuvent être séparées",["SOLEMN"]),
N(M,"1978/nathans","Scientific knowledge is cumulative; each individual builds on the accomplishments of others.","Daniel Nathans","Le savoir scientifique est cumulatif ; chacun bâtit sur les réalisations des autres.",["REFLECTIVE"]),
N(M,"1979/cormack","There is irony in this award, since neither Hounsfield nor I is a physician.","Allan M. Cormack","Il y a de l’ironie dans ce prix, puisque ni Hounsfield ni moi ne sommes médecins.",["IRONIC","FUNNY"]),
N(M,"1982/samuelsson","It is in the nature of the discovery that it can not be planned or programmed.","Bengt Samuelsson","Il est dans la nature de la découverte de ne pouvoir être ni planifiée ni programmée.",["REFLECTIVE"],native=False),
N(M,"1992/fischer","It is commonly said that a teacher fails if he has not been surpassed by his students.","Edmond H. Fischer","On dit couramment qu’un maître a échoué s’il n’a pas été dépassé par ses élèves.",["TENDER"]),
N(M,"1997/prusiner","the story of prions is truly an odyssey that has taken us from heresy to orthodoxy","Stanley B. Prusiner","l’histoire des prions est une véritable odyssée qui nous a menés de l’hérésie à l’orthodoxie",["WRY"]),
N(M,"2006/fire","Because Sweden really knows how to throw a party.","Andrew Z. Fire","Parce que la Suède sait vraiment faire la fête.",["FUNNY"]),
N(M,"2012/gurdon","For my part I have worked all my life with eggs and embryos of frogs.","John B. Gurdon","Pour ma part, j’ai travaillé toute ma vie avec des œufs et des embryons de grenouilles.",["FUNNY","DRY"]),
N(M,"1965/jacob","Pourtant, l’homme de science se nourrit des contradictions qui sont à la source même de toute recherche.","François Jacob",None,["REFLECTIVE"],lang="fr"),
N(M,"1962/watson","This evening is certainly the second most wonderful moment in my life.","James D. Watson","Cette soirée est certainement le deuxième plus beau moment de ma vie.",["FUNNY","WRY"]),
]
