import json
def N(slug,q,author,fr,tones,olang="en",cats=("LITTERATURE","DISCOURS"),year=None,lang="en",**k):
    y=int(slug.split("/")[0]); u=f"https://www.nobelprize.org/prizes/literature/{slug}/speech/"
    d=dict(url=u,stitle=f"{author} — Banquet speech, Nobel Prize in Literature {y} (NobelPrize.org, Nobel Prize Outreach)",
      rights="Discours du lauréat ; © The Nobel Foundation. Extrait court ; revue juridique requise avant toute diffusion.",prot=True,
      lang=lang,olang=olang,q=q,author=author,work=f"Discours au banquet Nobel {y}",year=y,medium="discours",cats=list(cats),tones=tones,fr=fr,
      level="transcription officielle en ligne (Fondation Nobel)",grade="A",ref=u,**k)
    if olang!=lang: d.setdefault("unc",[]).append(f"Le texte en ligne est la version anglaise publiée par la Fondation Nobel ; discours prononcé ou écrit en {olang} (original non contrôlé).")
    return d
ITEMS=[
N("1954/hemingway","Writing, at its best, is a lonely life.","Ernest Hemingway","Écrire, dans le meilleur des cas, est une vie solitaire.",["MELANCHOLIC"],ctx="Discours écrit par Hemingway et lu par l’ambassadeur des États-Unis."),
N("1954/hemingway","He should always try for something that has never been done or that others have tried and failed.","Ernest Hemingway","Il devrait toujours tenter ce qui n’a jamais été fait, ou ce que d’autres ont tenté sans succès.",["HEROIC"]),
N("1957/camus","Truth is mysterious, elusive, always to be conquered.","Albert Camus","La vérité est mystérieuse, fuyante, toujours à conquérir.",["SOLEMN"],olang="fr",trnote="Traduction française de travail Grok Bot 2 (le texte original français de Camus n’a pas été contrôlé)."),
N("1957/camus","they are obliged to understand rather than to judge","Albert Camus","ils s’obligent à comprendre au lieu de juger",["REFLECTIVE"],olang="fr",trnote="Traduction française de travail Grok Bot 2 (original français non contrôlé)."),
N("1952/mauriac","The mystery of evil – there are no two ways of approaching it.","François Mauriac","Le mystère du mal : il n’y a pas deux manières de l’aborder.",["DARK"],olang="fr"),
N("1953/churchill","I feel we are both running a considerable risk and that I do not deserve it.","Winston Churchill","J’ai le sentiment que nous courons tous deux un risque considérable, et que je ne le mérite pas.",["WRY","FUNNY"],ctx="Discours lu par Lady Churchill."),
N("1962/steinbeck","We have usurped many of the powers we once ascribed to God.","John Steinbeck","Nous avons usurpé bien des pouvoirs que nous attribuions autrefois à Dieu.",["DARK","SOLEMN"]),
N("1976/bellow","No one can bear to be ignored.","Saul Bellow","Personne ne supporte d’être ignoré.",["WRY"]),
N("1976/bellow","For when I am praised on all sides I worry a bit.","Saul Bellow","Car quand on me loue de toutes parts, je m’inquiète un peu.",["FUNNY","WRY"]),
N("1978/singer","Yiddish is my mother language and a mother is never really dead.","Isaac Bashevis Singer","Le yiddish est ma langue maternelle, et une mère n’est jamais vraiment morte.",["TENDER"]),
N("1978/singer","The deader the language the more alive is the ghost.","Isaac Bashevis Singer","Plus la langue est morte, plus le fantôme est vivant.",["WITTY","DARK"]),
N("1975/montale","I have always knocked at the door of that wonderful and terrible enigma which is life.","Eugenio Montale","J’ai toujours frappé à la porte de cette énigme merveilleuse et terrible qu’est la vie.",["REFLECTIVE"],olang="it"),
N("1980/milosz","There is a paradox inherent in the poet’s calling.","Czesław Miłosz","Il y a un paradoxe inhérent à la vocation du poète.",["REFLECTIVE"]),
N("1983/golding","I only wish all borders were as easy to cross and all international exchanges as friendly.","William Golding","Je voudrais seulement que toutes les frontières soient aussi faciles à franchir et tous les échanges internationaux aussi amicaux.",["WRY"]),
N("1990/paz","Yet we can be certain of one thing: life on our planet is endangered.","Octavio Paz","Nous pouvons pourtant être sûrs d’une chose : la vie sur notre planète est en danger.",["SOLEMN"],olang="es",cats=("LITTERATURE","DISCOURS","SCIENCE")),
N("1991/gordimer","We had to enter through the tragedy of our own particular place.","Nadine Gordimer","Nous avons dû entrer par la tragédie de notre propre lieu.",["DARK"]),
N("1995/heaney","Oscar Wilde once said that the only way to survive temptation was to yield to it.","Seamus Heaney","Oscar Wilde a dit un jour que la seule façon de survivre à la tentation était d’y céder.",["FUNNY"],unc=["Heaney paraphrase un mot de Wilde (The Picture of Dorian Gray : « The only way to get rid of a temptation is to yield to it ») ; la fiche atteste la phrase de Heaney, pas celle de Wilde."]),
N("1997/fo","And if you have any problems, seek the support of the Pope.","Dario Fo","Et si vous avez le moindre problème, demandez le soutien du pape.",["FUNNY","IRONIC"],olang="it"),
N("1998/saramago","Let us think that no human rights will exist without symmetry of the duties that correspond to them.","José Saramago","Pensons qu’aucun droit humain n’existera sans la symétrie des devoirs qui lui correspondent.",["SOLEMN"],olang="pt",cats=("LITTERATURE","DISCOURS","POLITIQUE")),
N("2001/naipaul","Now my strapless watch, benign again, tells me without threat that my time is running out.","V. S. Naipaul","Maintenant ma montre sans bracelet, redevenue bienveillante, m’annonce sans menace que mon temps s’achève.",["WRY","FUNNY"]),
N("2003/coetzee","Now eat your carrots before they get cold.","J. M. Coetzee","Maintenant mange tes carottes avant qu’elles refroidissent.",["FUNNY","TENDER"],ctx="Coetzee imagine la réponse de sa mère à l’annonce du prix."),
N("2009/muller","luck is not something that can be deserved","Herta Müller","la chance n’est pas quelque chose qui se mérite",["REFLECTIVE"],olang="de"),
N("2012/yan","Without you, there would be no world literature.","Mo Yan","Sans vous, il n’y aurait pas de littérature mondiale.",["TENDER"],olang="zh",ctx="Adressé aux traducteurs."),
N("2015/alexievich","Freedom is not an instantaneous holiday, as we once dreamed.","Svetlana Alexievich","La liberté n’est pas une fête instantanée, comme nous l’avions rêvé.",["MELANCHOLIC"],olang="ru",cats=("LITTERATURE","DISCOURS","HISTOIRE")),
N("2016/dylan","That I now join the names on such a list is truly beyond words.","Bob Dylan","Que je rejoigne maintenant les noms d’une telle liste dépasse vraiment les mots.",["TENDER"],ctx="Discours lu par l’ambassadrice des États-Unis Azita Raji."),
N("2017/ishiguro","We live today in a time of growing tribal enmities, of communities fracturing into bitterly opposed groups.","Kazuo Ishiguro","Nous vivons aujourd’hui un temps d’hostilités tribales croissantes, de communautés qui se fracturent en groupes violemment opposés.",["SOLEMN"],cats=("LITTERATURE","DISCOURS","POLITIQUE")),
N("2018/tokarczuk","I can solemnly declare that I wrote all my own books myself.","Olga Tokarczuk","je peux déclarer solennellement que j’ai écrit tous mes livres moi-même.",["FUNNY","IRONIC"],olang="pl"),
N("2022/ernaux","Gratitude de m’avoir permis de rejoindre Camus et ces écrivains disparus ou contemporains que j’admire.","Annie Ernaux",None,["TENDER"],lang="fr",olang="fr"),
N("1960/perse","poetry is above all a way of life, of integral life","Saint-John Perse","la poésie est avant tout un mode de vie, et de vie intégrale",["SOLEMN"],olang="fr"),
N("2002/kertesz","I have not changed my opinion that the Holocaust is a trauma of European civilization.","Imre Kertész","Je n’ai pas changé d’avis : l’Holocauste est un traumatisme de la civilisation européenne.",["DARK","SOLEMN"],olang="hu",cats=("LITTERATURE","DISCOURS","HISTOIRE")),
]
