exec(open("l9026.py").read().split("\nSA_=")[0])
exec(open("l9021a.py").read().split("\nITEMS=[")[0])
def NT(slug,author,year,q,olang,fr,tones,ctx=""):
    d=NL(f"{slug}/lecture",author,year,q,"en",fr,tones,ctx)
    d.update(olang=olang,stitle=f"{author} — Conférence Nobel de littérature {year}, version anglaise publiée (NobelPrize.org)",level="traduction anglaise publiée par la Fondation Nobel ; original non contrôlé")
    d["unc"]=[f"Témoin : traduction anglaise publiée par la Fondation Nobel ; langue originale de la conférence : {olang}, non contrôlée.","Traduction française de travail Grok Bot 2, faite sur l’anglais ; non officielle."]
    return d
CL="2008/clezio/25795-jean-marie-gustave-le-clezio-conference-nobel"; AL="2015/alexievich/25414-svetlana-aleksievitch-nobel-lecture-in-russian"
FO="2023/fosse/215846-nobel-lecture-norwegian"; HK="2024/han/225027-nobel-lecture-korean"
ITEMS=[
NL(CL,"J. M. G. Le Clézio",2008,"L’écrivain se veut témoin, alors qu’il n’est, la plupart du temps, qu’un simple voyeur.","fr",None,["IRONIC","REFLECTIVE"],ctx="Conférence « Dans la forêt des paradoxes »."),
NL(CL,"J. M. G. Le Clézio",2008,"Agir, plutôt que témoigner.","fr",None,["SOLEMN"]),
NL(AL,"Svetlana Alexievitch",2015,"Я жила в стране, где нас с детства учили умирать.","ru","J’ai vécu dans un pays où, dès l’enfance, on nous apprenait à mourir.",["DARK"],ctx="Conférence « Sur une bataille perdue »."),
NL(AL,"Svetlana Alexievitch",2015,"Учили любить человека с ружьем.","ru","On nous apprenait à aimer l’homme au fusil.",["DARK"]),
NL(AL,"Svetlana Alexievitch",2015,"Зло беспощадно, к нему нужно иметь прививку.","ru","Le mal est impitoyable ; il faut être vacciné contre lui.",["SOLEMN"]),
NL(FO,"Jon Fosse",2023,"Livet er ikkje til å skjøna.","nn","La vie ne se comprend pas.",["REFLECTIVE"],ctx="Conférence en nynorsk « Ein taus tale » (Une parole silencieuse)."),
NL(FO,"Jon Fosse",2023,"Så skal eg nytta ein metafor for det å skriva må det altså bli å lytta.","nn","Si je dois employer une métaphore pour l’écriture, ce doit donc être l’écoute.",["REFLECTIVE"]),
NL(HK,"Han Kang",2024,"현재가 과거를 도울 수 있는가?","ko","Le présent peut-il aider le passé ?",["SOLEMN"],ctx="Questions qu’elle notait dans ses journaux, reprises à propos de son roman sur Gwangju."),
NL(HK,"Han Kang",2024,"산 자가 죽은 자를 구할 수 있는가?","ko","Les vivants peuvent-ils sauver les morts ?",["SOLEMN","DARK"]),
NL(HK,"Han Kang",2024,"우리는 결국 식물이 될 수 없다.","ko","Nous ne pouvons pas, finalement, devenir des plantes.",["REFLECTIVE"],ctx="À propos de « La Végétarienne » et du roman suivant."),
NT("1996/szymborska","Wisława Szymborska",1996,"Whatever inspiration is, it’s born from a continuous “I don’t know.”","pl","Quelle que soit l’inspiration, elle naît d’un « je ne sais pas » continuel.",["REFLECTIVE"]),
NT("1987/brodsky","Joseph Brodsky",1987,"For aesthetics is the mother of ethics","ru","Car l’esthétique est la mère de l’éthique",["SOLEMN"]),
NT("1988/mahfouz","Naguib Mahfouz",1988,"I am the son of two civilizations that at a certain age in history have formed a happy marriage.","ar","Je suis le fils de deux civilisations qui, à un certain moment de l’histoire, ont formé un heureux mariage.",["TENDER"],ctx="Les civilisations pharaonique et islamique."),
]
for s,ps in [("Былое — Будущее",[("Знать бы, где пасть, так бы соломки подостлать.","Si l’on savait où l’on va tomber, on y étendrait de la paille.",["WRY"]),("После дождика в четверг.","Après la petite pluie du jeudi (= jamais).",["IRONIC"]),("Дожидайся Юрьева дня, когда рак свистнет.","Attends la Saint-Georges, quand l’écrevisse sifflera.",["ABSURD","IRONIC"])]),
 ("Кабы — Если б",[("Кабы ведал, у чужого б не обедал.","Si j’avais su, je n’aurais pas dîné chez autrui.",["WRY"]),("Кабы знал да ведал, всего бы отведал.","Si j’avais su et deviné, j’aurais goûté à tout.",["WRY"])]),
 ("Молва — Слава",[("Об этом уже и собаки не лают.","Là-dessus, même les chiens n’aboient plus.",["FUNNY"]),("Хорошо врать на мертвого.","Il est commode de mentir sur un mort.",["CYNICAL"]),("Хоть денег ни гроша, зато слава хороша.","Pas un sou en poche, mais une bonne réputation.",["IRONIC"])]),
 ("Много — Мало",[("Мал язык, да человеком ворочает.","La langue est petite, mais elle fait tourner l’homme.",["WRY"]),("И одна корова, да жрать здорова.","Une seule vache, mais elle mange comme quatre.",["FUNNY"])]),
 ("Закон",[("Закон — дышло: куда захочешь, туда и воротишь.","La loi est un timon : on la tourne où l’on veut.",["CYNICAL"]),("Кто законы пишет, тот их и ломает.","Qui écrit les lois les enfreint.",["CYNICAL"]),("Дураку закон не писан.","La loi n’est pas écrite pour le sot.",["IRONIC"])]),
 ("Муж — Жена",[("С ним горе, а без него вдвое.","Avec lui, c’est le malheur ; sans lui, c’est le double.",["FUNNY","WRY"]),("Жена прядет, а муж пляшет.","La femme file, et le mari danse.",["IRONIC"]),("Хоть лыками сшит, да муж.","Même cousu de liber, c’est un mari.",["FUNNY"])])]:
    for q,fr,t in ps: ITEMS.append(R(s,q,fr,t))
