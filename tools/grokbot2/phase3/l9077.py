exec(open("l9064.py").read().split("H=")[0])
def C2(p,y,q,fr,t,ctx="",who=""):
    d=CH(p+" (Чехов)",y,q,fr,t,ctx=ctx,who=who)
    d["level"]="transcription ru.wikisource ; la page indique comme source la FEB ou la bibliothèque Komarov d’après l’édition académique (Nauka) ; édition imprimée non contrôlée"
    return d
ITEMS=[
C2("Ионыч",1898,"если самые талантливые люди во всём городе так бездарны, то каков же должен быть город.","si les gens les plus talentueux de toute la ville sont si dépourvus de talent, que doit être la ville.",["CYNICAL","WRY"],ctx="Réflexion de Startsev après une soirée chez les Tourkine."),
C2("Дама с собачкой",1899,"А давеча вы были правы: осетрина-то с душком!","Et tout à l’heure vous aviez raison : l’esturgeon sentait un peu !",["ABSURD","DARK"],ctx="Réponse d’un fonctionnaire à Gourov, qui voulait parler de son amour.",who="un fonctionnaire, partenaire de cartes de Gourov"),
C2("Дама с собачкой",1899,"всё прекрасно на этом свете, всё, кроме того, что мы сами мыслим и делаем","tout est beau en ce monde, tout, sauf ce que nous pensons et faisons nous-mêmes",["PHILOSOPHICAL"],ctx="Pensée de Gourov à Oreanda.",who="Gourov (discours indirect libre)"),
C2("Письмо к учёному соседу",1880,"Этого не может быть, потому что этого не может быть никогда.","Cela ne peut pas être, parce que cela ne peut jamais être.",["ABSURD","FUNNY"],who="Vassili Semi-Boulatov, épistolier pédant"),
C2("Тоска",1886,"Кому повем печаль мою?..","À qui dirai-je ma peine ?..",["DARK"],ctx="Épigraphe du récit (vers spirituel ancien) : le cocher Iona ne trouve personne à qui parler de la mort de son fils."),
C2("Шуточка",1886,"— Я люблю вас, Наденька!","— Je vous aime, Nadenka !",["PLAYFUL","IRONIC"],ctx="Phrase que le narrateur souffle dans le vent à chaque descente en luge ; Nadia ne sait jamais si c’est lui ou le vent."),
C2("Радость",1883,"Теперь обо мне вся Россия знает!","Maintenant, toute la Russie sait qui je suis !",["ABSURD","FUNNY"],ctx="Le registrateur Kouldarov, cité dans le journal pour être tombé ivre sous un cheval.",who="Mitia Kouldarov"),
]
