exec(open("l9064.py").read().split("H=")[0])
F="Человек в футляре (Чехов)"; K="Крыжовник (Чехов)"; D="Душечка (Чехов)"; G="Глупый француз (Чехов)"
def FU(q,fr,t,ctx="",who=""):
    d=CH(F,1898,q,fr,t,ctx=ctx,who=who)
    d["work"]="« Человек в футляре » (1898), texte de la première publication, Русская мысль, 1898, livre VII"
    d["level"]="transcription ru.wikisource d’après Русская мысль (1898) selon la page ; édition imprimée non contrôlée"
    return d
ITEMS=[
FU("— Оно, конечно, так-то так, всё это прекрасно, да как бы чего не вышло.","— Bien sûr, c’est ainsi, tout cela est très bien, mais pourvu qu’il n’en sorte rien de fâcheux.",["IRONIC","WRY"],who="Belikov"),
FU("И мысль свою Беликов также старался запрятать в футляр.","Et sa pensée aussi, Belikov s’efforçait de la cacher dans un étui.",["IRONIC"]),
CH(K,1898,"Человеку нужно не три аршина земли, не усадьба, а весь земной шар, вся природа","Ce qu’il faut à l’homme, ce ne sont pas trois archines de terre, ni un domaine, mais le globe terrestre tout entier, toute la nature",["PHILOSOPHICAL"],who="Ivan Ivanytch, narrateur du récit enchâssé"),
CH(D,1899,"А как это ужасно не иметь никакого мнения!","Et comme c’est terrible de n’avoir aucune opinion !",["IRONIC","DARK"],ctx="Olenka, « la Chérie », seule, sans plus personne dont reprendre les idées."),
CH(G,1886,"Разве один человек может съесть так много теста?","Est-ce qu’un seul homme peut manger autant de pâte ?",["FUNNY","ABSURD"],ctx="Pensée du clown français Pourquoi devant un mangeur de blinis.",who="le clown Henry Pourquoi"),
CH(G,1886,"Подай сразу штук десять или пятнадцать!","Apporte-m’en tout de suite dix ou quinze !",["FUNNY","ABSURD"],who="le voisin de table, mangeur de blinis"),
]
