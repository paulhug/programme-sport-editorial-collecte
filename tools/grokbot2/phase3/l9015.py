import json
OL=json.load(open("vg/letters.json"))
def V(n,q,fr,tones,cats=("ART","CORRESPONDANCE"),**k):
    u=f"https://vangoghletters.org/vg/letters/let{n:03d}/letter.html"
    ti=OL.get(u,{}).get("title","") or f"Letter {n}"
    d=dict(url=u,stitle=f"Vincent van Gogh, lettre {ti.split(' - ')[0][:90]} — Vincent van Gogh: The Letters (Van Gogh Museum & Huygens ING), traduction anglaise de l’édition",
      rights="Texte de Van Gogh (mort en 1890) dans le domaine public ; traduction anglaise de l’édition Van Gogh Museum/Huygens ING (2009) protégée : extrait court, revue juridique requise.",prot=True,
      lang="en",olang="und",q=q,author="Vincent van Gogh",work=f"Lettre {n}",year=None,medium="lettre",cats=list(cats),tones=tones,fr=fr,
      level="édition scientifique en ligne (traduction anglaise officielle de l’édition)",grade="A",
      trnote="Traduction française de travail Grok Bot 2 faite sur la traduction anglaise de l’édition, non sur l’original.",
      unc=["Lettre écrite en néerlandais ou en français ; langue originale non contrôlée ; le témoin est la traduction anglaise publiée par l’édition."],**k)
    return d
def D(n,q,fr,tones,to,year,**k):
    u=f"https://www.darwinproject.ac.uk/letter/DCP-LETT-{n}.xml"
    return dict(url=u,stitle=f"Charles Darwin à {to}, {year} — Darwin Correspondence Project, DCP-LETT-{n}",
      rights="Texte de Darwin (mort en 1882) dans le domaine public ; transcription © Darwin Correspondence Project : extrait court.",prot=False,
      lang="en",q=q,author="Charles Darwin",work=f"Lettre à {to} ({year})",year=year,medium="lettre",cats=["SCIENCE","CORRESPONDANCE"],tones=tones,fr=fr,
      level="édition scientifique en ligne (transcription du Darwin Correspondence Project)",grade="A",**k)
ITEMS=[
V(155,"Someone has a great fire in his soul and nobody ever comes to warm themselves at it","Quelqu’un a un grand feu dans son âme et personne ne vient jamais s’y chauffer",["MELANCHOLIC"]),
V(193,"there is no such thing as an old woman","il n’y a pas de vieille femme",["TENDER"],unc2=1),
V(274,"the result must be an action , not an abstract idea","le résultat doit être une action, non une idée abstraite",["SOLEMN"]),
V(309,"If ‘love’ is dead, couldn’t ‘charity’ then be alive and well?","Si l’« amour » est mort, la « charité » ne pourrait-elle pas être bien vivante ?",["REFLECTIVE"]),
V(310,"What a riddle life is, and love is a riddle within a riddle.","Quelle énigme que la vie, et l’amour est une énigme dans l’énigme.",["REFLECTIVE","TENDER"]),
V(400,"If one has no horse, one is one’s own horse — a lot of people do that here.","Quand on n’a pas de cheval, on est son propre cheval — beaucoup de gens font ainsi ici.",["WRY"]),
V(537,"One ends by quietly creating from one’s palette, and nature is in accord with it, follows from it.","On finit par créer tranquillement à partir de sa palette, et la nature s’accorde avec elle, en découle.",["REFLECTIVE"]),
V(620,"So I believe that the future of the new art still lies in the south after all.","Je crois donc que l’avenir de l’art nouveau est bien dans le Midi, après tout.",["HOPEFUL"]),
V(652,"How short life is, and how like smoke.","Comme la vie est courte, et comme elle ressemble à une fumée.",["MELANCHOLIC"]),
V(673,"Tartarin, now, is so genuinely great — with the greatness of a masterpiece, just like Candide.","Tartarin, lui, est vraiment grand — de la grandeur d’un chef-d’œuvre, tout comme Candide.",["ENTHUSIASTIC"],cats=("ART","CORRESPONDANCE","LITTERATURE")),
V(695,"I have a portrait of myself, all ash-coloured.","J’ai un portrait de moi, tout couleur de cendre.",["MELANCHOLIC"]),
V(712,"Anyway, let’s all be of good heart.","Enfin, ayons tous bon cœur.",["TENDER"]),
V(776,"At present this horror of life is already less pronounced, and the melancholy less acute.","À présent cette horreur de la vie est déjà moins prononcée, et la mélancolie moins aiguë.",["MELANCHOLIC"]),
V(856,"One really must be able to laugh sometimes, and make merry a little or even a lot.","Il faut vraiment pouvoir rire parfois, et s’amuser un peu, voire beaucoup.",["FUNNY","TENDER"]),
V(863,"Yes, I must try to leave here, but where am I to go?","Oui, je dois essayer de partir d’ici, mais où aller ?",["MELANCHOLIC"]),
V(873,"I really felt in Paris that all the noise there wasn’t what I need.","J’ai bien senti à Paris que tout ce bruit n’était pas ce qu’il me faut.",["WRY"]),
D(1924,"What a book a Devil’s chaplain might write on the clumsy, wasteful, blundering low & horridly cruel works of nature!","Quel livre un chapelain du Diable pourrait écrire sur les œuvres maladroites, gaspilleuses, balourdes, basses et horriblement cruelles de la nature !",["DARK"],"J. D. Hooker",1856),
D(2743,"The sight of a feather in a peacock’s tail, whenever I gaze at it, makes me sick!","La vue d’une plume de la queue d’un paon, chaque fois que je la regarde, me rend malade !",["FUNNY","WRY"],"Asa Gray",1860),
D(729,"it is like confessing a murder","c’est comme avouer un meurtre",["WRY","DARK"],"J. D. Hooker",1844,ctx="Darwin confie à Hooker qu’il est presque convaincu que les espèces ne sont pas immuables."),
D(2285,"all my originality, whatever it may amount to, will be smashed","toute mon originalité, quelle qu’elle soit, va être réduite en miettes",["MELANCHOLIC"],"Charles Lyell",1858,ctx="Après réception du manuscrit de Wallace."),
D(12041,"I have never been an atheist in the sense of denying the existence of a God.","Je n’ai jamais été athée au sens de nier l’existence d’un Dieu.",["REFLECTIVE"],"John Fordyce",1879),
D(7471,"in some warm little pond","dans quelque petite mare tiède",["REFLECTIVE"],"J. D. Hooker",1871,ctx="Hypothèse sur l’origine de la vie."),
D(2814,"I cannot persuade myself that a beneficent & omnipotent God would have designedly created the Ichneumonidæ","Je ne parviens pas à me persuader qu’un Dieu bienfaisant et omnipotent aurait créé à dessein les ichneumonidés",["DARK","REFLECTIVE"],"Asa Gray",1860),
]
for it in ITEMS:
    if it.pop("unc2",None): it["unc"].append("Van Gogh semble reprendre ici une formule de Michelet ; attribution première non vérifiée.")
ITEMS+=[
V(450,"This symphony is surprisingly CALCULATED and yet simple and infinitely deep, like nature itself.","Cette symphonie est étonnamment CALCULÉE et pourtant simple et infiniment profonde, comme la nature elle-même.",["ENTHUSIASTIC"]),
V(898,"Lautrec ’s painting, portrait of a female musician, is quite astonishing, it moved me when I saw it.","Le tableau de Lautrec, portrait d’une musicienne, est tout à fait étonnant, il m’a ému quand je l’ai vu.",["ENTHUSIASTIC"]),
V(833,"Anyway, useless alas to fret about this – and one must do as one can.","Enfin, inutile hélas de s’en tracasser – et il faut faire comme on peut.",["WRY"]),
V(371,"Now the work is going slowly — all the more reason not to lose any time.","Le travail avance lentement — raison de plus pour ne pas perdre de temps.",["DRY"]),
V(743,"For if it must be done it will be done all on its own.","Car si cela doit se faire, cela se fera tout seul.",["REFLECTIVE"]),
V(666,"Handshake, I must get back to work.","Poignée de main, je dois me remettre au travail.",["DRY","TENDER"]),
V(164,"Where there is a will there is a way.","Quand on veut, on peut.",["HOPEFUL"],cats=("ART","CORRESPONDANCE","PROVERBE")),
]
ITEMS[-1]["unc"].append("Proverbe anglais cité par Van Gogh, et non formule de lui ; vérifier s’il est en anglais dans l’original.")
