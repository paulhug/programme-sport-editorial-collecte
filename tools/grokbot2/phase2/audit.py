import json
P="/workspace/programme-sport-editorial-collecte/data/candidates.jsonl"
rows=[json.loads(l) for l in open(P)]; byt={}
for c in rows:
    if c.get("lot","").startswith("900"): byt[c["text_witness"][:30]]=c
G="https://www.gutenberg.org/cache/epub/"
WS=lambda l,t,r:f"https://{l}.wikisource.org/w/index.php?oldid={r}"
IM="https://imsdb.com/scripts/"
A=[]
def a(prefix,grade,src,nature,note):
    c=[v for k,v in byt.items() if k.replace("\xa0"," ").startswith(prefix[:30].replace("\xa0"," "))]
    assert len(c)==1,prefix; A.append(dict(id=c[0]["id"],lot=c[0]["lot"],text=c[0]["text_witness"][:70],kind=c[0]["kind"],protected=c[0]["protected"],grade=grade,source=src,source_nature=nature,note=note))
a("So foul and fair a day","A",G+"1533/pg1533.txt","primaire (édition Gutenberg)","Texte identique.")
a("What a haste looks","A",G+"1533/pg1533.txt","primaire (édition Gutenberg)","Texte identique.")
a("Now, gods, stand up","A",G+"1532/pg1532.txt","primaire (édition Gutenberg)","Texte identique.")
a("Striving to better","A",G+"1532/pg1532.txt","primaire (édition Gutenberg)","Texte identique.")
a("There is all the difference","A",G+"2701/pg2701.txt","primaire (édition Gutenberg)","Texte identique, chapitre 1, narration d’Ishmael.")
a("Better sleep with a sober","A",G+"2701/pg2701.txt","primaire (édition Gutenberg)","Texte identique, chapitre 3, narration d’Ishmael.")
a("La curiosité n'est que","A",WS("fr","",12611578),"primaire (Pensées, 2e éd. Desprez, Wikisource)","Texte identique.")
a("C'est de quoi j'ai le plus","A",WS("fr","",4603338),"primaire (Essais, éd. Musart 1847, Wikisource)","Texte identique.")
a("Je veux que la mort","D",WS("fr","",14242508),"primaire (Essais, éd. Michaud 1907, I, 19)","Formulation condensée : l’original dit « Ie veux qu’on agisse […] et que la mort me treuue plantant mes choux ». La phrase de la fiche n’est pas attestée telle quelle.")
a("C’est la robe qu’on salue","A",WS("fr","",12789778),"primaire (Fables, éd. 1874, Wikisource)","Texte identique.")
a("Quand il y a à manger","A",WS("fr","",13025057),"primaire (L’Avare, éd. Louandre 1910, acte III)","Texte identique.")
a("Qui se sent morveux","A",WS("fr","",13025060),"primaire (L’Avare, éd. Louandre 1910, acte I)","Texte identique.")
a("Ah ! qu’en termes galants","A",WS("fr","",12339620),"primaire (Le Misanthrope, éd. Louandre 1910, acte I, v. 325)","Texte identique ; locuteur Philinte confirmé par l’édition.")
a("Les héros ne sentent pas","A",WS("fr","",12916142),"primaire (L’Éducation sentimentale, éd. Charpentier 1891, III, 1)","Texte identique.")
a("Tout le monde, par excès","A",WS("fr","",14076658),"primaire (Salammbô, chap. Hannon, Wikisource)","Texte identique.")
a("I would unite with anybody","A",WS("en","",15757801),"primaire (texte de la conférence de 1855, Wikisource)","Texte attesté avec une virgule au lieu du point-virgule.")
a("Ὅτι πᾶν ὑπόληψις","A",WS("el","",130155),"primaire (texte grec, Wikisource)","Texte identique, livre II.")
a("Αἱ περιστάσεις","A",WS("el","",161674),"primaire (texte grec, Wikisource)","Texte identique, livre I.")
a("Practice yourself, for","B",WS("en","",16286376),"traduction publiée (Higginson, Wikisource)","Traduction Higginson : « Practise yourself, for Heaven's sake, in little things, and thence proceed to greater » ; la fiche reprend une variante orthographique et de ponctuation.")
a("He who serves a revolution","A",WS("es","",1285405),"primaire (lettre à Flores, 1830, Wikisource)","Original espagnol : « El que sirve una revolución ara en el mar. » La fiche est une traduction anglaise fidèle.")
a("The only thing one can do","A",WS("es","",1285405),"primaire (lettre à Flores, 1830, Wikisource)","Original espagnol : « La única cosa que se puede hacer en América es emigrar. »")
a("Marchember 86","A",G+"36238/pg36238.txt","primaire (trad. Claud Field 1916, Gutenberg)","Texte identique dans la traduction citée.")
a("No date. The day had","A",G+"36238/pg36238.txt","primaire (trad. Claud Field 1916, Gutenberg)","Texte identique.")
a("Spain has a king","A",G+"36238/pg36238.txt","primaire (trad. Claud Field 1916, Gutenberg)","Texte identique.")
a("Алты́нного во́ра","A","https://ru.wikisource.org/w/index.php?oldid=2239222","primaire (Dal, Пословицы русского народа, 1862)","Dal donne « Алтынного вора вешают, полтинного чествуют » sans « а » ni accents.")
a("Ах, судья, судья","A","https://ru.wikisource.org/w/index.php?oldid=2239152","primaire (Dal, 1862, Суд — Лихоимство)","Texte identique (Dal termine par « ! »).")
a("A cada necio agrada","A",WS("es","",1544777),"primaire (Refranes de la lengua castellana, 1815)","Texte identique.")
a("A canas honradas","A",WS("es","",1544468),"primaire (Refranes de la lengua castellana, 1815)","Texte identique.")
a("良薬口に苦し","A","https://ja.wikisource.org/w/index.php?oldid=217851","primaire (浅井三代記, attestation d’usage)","Proverbe attesté dans « 忠言耳に逆ひ良薬口に苦し ».")
a("A fo ben, bid bont","B","https://cy.wikisource.org/w/index.php?oldid=98647","secondaire indépendant (Branwen, version de Tegla Davies)","Proverbe attesté et rattaché à Bendigeidfran ; version moderne, pas le manuscrit médiéval.")
for p,n in [("I speak for all mediocrities","Amadeus — Old Salieri"),("No. But I'm the best!","Amadeus — « No, but I'm the best. »"),("Cyborgs don't feel pain","Terminator — « Don't...do that...again »"),("Eve would ask Abbott","All About Eve — Karen confirmé"),("This is my house, not a theater","All About Eve — Margo confirmé"),("If the headline is big enough","Citizen Kane — coquille « new » dans la transcription"),("Take my hand. I only offer","Gladiator — Commodus confirmé, phrase précédée de « Maximus »"),("You're dumber than you think","Chinatown — « You're even dumber… »"),("I don't get tough with anyone","Chinatown — « anybody » au lieu de « anyone »")]:
    f={"I speak ":"Amadeus","No. But ":"Amadeus","Cyborgs ":"Terminator","Eve woul":"All-About-Eve","This is ":"All-About-Eve","If the h":"Citizen-Kane","Take my ":"Gladiator","You're d":"Chinatown","I don't ":"Chinatown"}[p[:8]]
    a(p,"B",IM+f+".html","secondaire indépendant (scénario, IMSDb)",n+" ; scénario, pas le film monté.")
a("I'm not going to waste my time","D",IM+"Jaws.html","secondaire indépendant (scénario, IMSDb)","Le scénario donne une réplique voisine à HOOPER (« I'm standing here arguing with a guy who can't wait to be a hot lunch ») ; attribution à Brody et formulation contestées.")
a("Twelve hours of work and I","C",IM+"Taxi-Driver.html","scénario consulté","Variante du scénario : « I still cannot sleep » ; texte de la fiche non confirmé.")
a("One never notices what","B","https://curie.fr/lheritage-de-marie-curie-perpetuer-lesprit-dune-pionniere","secondaire institutionnel (Institut Curie)","Formulation française attestée : « On ne fait jamais attention à ce qui a été fait ; on ne voit que ce qui reste à faire. » Lettre de 1894 non vérifiée.")
a("The Quantum Universe has","B","https://www.cambridge.org/core/books/new-quantum-universe/FA7AAADC4C474852DD2D82681405105A","secondaire indépendant (éditeur Cambridge University Press)","Texte identique, cité dans les extraits de critiques de la 1re édition.")
a("Better a live donkey","D","https://www.spri.cam.ac.uk/archives/shackleton/articles/1537,3,6.html","secondaire institutionnel (Scott Polar Research Institute)","Le SPRI paraphrase (« prefer a live donkey than a dead lion ») ; la formulation exacte de la fiche n’est pas attestée ; des récits donnent « a live ass ».")
for p in ["It's too bad she won't","I was quit when","The bullshit piled","this mission does not","It ate the light","Nothing beats the taste","Two men apiece","We meet at a crossroads","I always gagged","Two years, 264 days"]:
    a(p,"C","IMSDb (scénario consulté, réplique absente)","scénario consulté","Réplique absente du scénario consulté ; seule source : Wikiquote.")
for p in ["Optimism is true moral","If women want any rights","One more drink and I'd","I arrived at length at Cairo","Do they really look upon","what is the law that says","Am vielen Lachen","Alte Füchse gehen","Anielskie usta","Alderdom beskytter","A padre guadagnatore"]:
    a(p,"C","recherche Wikisource ciblée / web sans résultat indépendant","—","Aucune source indépendante trouvée ; reste Wikiquote seul.")
import collections
json.dump(A,open("audit.json","w"),ensure_ascii=False,indent=1)
print(len(A),collections.Counter(x["grade"] for x in A))
print("protected",sum(x["protected"] for x in A),collections.Counter(x["kind"] for x in A))
