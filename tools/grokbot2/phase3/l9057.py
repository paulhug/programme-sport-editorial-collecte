exec(open("wsh.py").read())
FERTIG="transcription de.wikisource « fertig » (relue deux fois sur le fac-similé par les contributeurs Wikisource, non par Grok Bot 2)"
TU=lambda q,fr,t:WS("de","Schnipsel (Weltbühne, 1932, Nr. 27)",q,fr,t,"Kurt Tucholsky (sous le pseudonyme Peter Panter)","« Schnipsel », Die Weltbühne, 28e année, n° 27, 5 juillet 1932, p. 21-23",1932,"article",["LITTERATURE","HUMOUR","ALLEMAGNE","APHORISME"],
  "Tucholsky mort en 1935 : domaine public depuis 2006 (UE, 70 ans).","transcription de.wikisource « korrigiert » (relue une fois sur le fac-similé Internet Archive par les contributeurs Wikisource) ; fac-similé non contrôlé par Grok Bot 2")
KR=lambda q,fr,t:WS("de","Pro domo et mundo (Fackel 333)",q,fr,t,"Karl Kraus","« Pro domo et mundo », Die Fackel n° 333, 14 octobre 1911, p. 1-13",1911,"article",["LITTERATURE","HUMOUR","AUTRICHE","APHORISME"],
  "Kraus mort en 1936 : domaine public depuis 2007 (UE, 70 ans).",FERTIG)
MU=lambda q,fr,t:WS("de","Aphorismen",q,fr,t,"Erich Mühsam","« Aphorismen », Kampf, nouvelle série, 1904, n° 2 p. 45 et n° 3 p. 79",1904,"article",["LITTERATURE","HUMOUR","ALLEMAGNE","APHORISME"],
  "Mühsam mort en 1934 : domaine public.",FERTIG)
HE=lambda q,fr,t:WS("de","Aus Friedrich Hebbel’s Tagebüchern",q,fr,t,"Friedrich Hebbel","« Aus Friedrich Hebbel’s Tagebüchern », Die Gartenlaube, 1887, cahier 13, p. 216",1887,"journal",["LITTERATURE","ALLEMAGNE","APHORISME"],
  "Hebbel mort en 1863, revue de 1887 : domaine public.",FERTIG,unc=["Extraits des journaux de Hebbel choisis par la rédaction de la Gartenlaube ; le manuscrit du journal n’a pas été consulté."])
KA=lambda p,q,fr,t:WS("de",p,q,fr,t,"Franz Kafka",f"« {p} », dans Beim Bau der Chinesischen Mauer (éd. Max Brod et H. J. Schoeps, Kiepenheuer, Berlin, 1931)",1918,"aphorisme",["LITTERATURE","PHILOSOPHIE","TCHEQUIE","APHORISME"],
  "Kafka mort en 1924 : texte du domaine public ; édition posthume 1931.",FERTIG,unc=["Texte posthume publié par Max Brod (titre et sélection éditoriaux) ; date de rédaction approximative (1917-1920)."])
B="Betrachtungen über Sünde, Leid, Hoffnung und den wahren Weg"; E="„Er“"
ITEMS=[
TU("Die meisten Hotels verkaufen etwas, was sie gar nicht haben: Ruhe.","La plupart des hôtels vendent quelque chose qu’ils n’ont pas du tout : le calme.",["CYNICAL","FUNNY"]),
TU("Wirf den Bankier, wie du willst: er fällt immer auf dein Geld.","Jette le banquier comme tu veux : il retombe toujours sur ton argent.",["CYNICAL","FUNNY"]),
KR("Es ist die äußerste Undankbarkeit, wenn die Wurst das Schwein ein Schwein nennt.","C’est le comble de l’ingratitude, quand la saucisse traite le cochon de cochon.",["ABSURD","FUNNY"]),
KR("Wiewohl ich viele Leute gar nicht kenne, grüße ich sie nicht.","Bien que je ne connaisse pas du tout beaucoup de gens, je ne les salue pas.",["ABSURD","IRONIC"]),
MU("Ein Aphorismus ist, wenn man kein Essay schreibt.","Un aphorisme, c’est quand on n’écrit pas d’essai.",["FUNNY","IRONIC"]),
MU("Die Erde ist ein möbliertes Zimmer ohne Bedienung.","La Terre est une chambre meublée sans service.",["CYNICAL","FUNNY"]),
MU("Magenknurren ist der Vordonner der Revolution.","Le gargouillement d’estomac est le grondement avant-coureur de la révolution.",["WRY"]),
HE("Das Stammbuch der Feinde trägt der Student im Gesicht.","L’étudiant porte sur son visage l’album de ses ennemis.",["WRY","DARK"]),
HE("Würdige Keinen des Hasses, den du nicht auch der Liebe würdigen könntest.","N’honore de ta haine personne que tu ne pourrais aussi honorer de ton amour.",["REFLECTIVE"]),
KA(E,"Alle Tugenden sind individuell, alle Laster sozial.","Toutes les vertus sont individuelles, tous les vices sociaux.",["CYNICAL"]),
KA(E,"Er hat Durst und ist von der Quelle nur durch ein Gebüsch getrennt.","Il a soif et n’est séparé de la source que par un buisson.",["ABSURD","DARK"]),
KA(B,"Ein Käfig ging einen Vogel suchen.","Une cage s’en alla chercher un oiseau.",["ABSURD","DARK"]),
KA(B,"Vielleicht aber gibt es nur eine Hauptsünde: die Ungeduld.","Mais peut-être n’y a-t-il qu’un seul péché capital : l’impatience.",["REFLECTIVE"]),
KA(B,"Dieses Leben scheint unerträglich, ein anderes unerreichbar.","Cette vie semble insupportable, une autre inaccessible.",["DARK"]),
]
