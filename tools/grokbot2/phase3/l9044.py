exec(open("wsh.py").read())
BT="Journal of researches into the natural history and geology of the countries visited during the voyage of H.M.S. Beagle round the world"
BG=lambda c,q,fr,t:WS("en",f"{BT}/Chapter {c}",q,fr,t,"Charles Darwin",f"Journal of Researches (Voyage du Beagle), chapitre {c}",1845,"livre",["SCIENCES","EXPLORATION","HISTOIRE"],
  "Darwin mort en 1882 : domaine public.","transcription en.wikisource sous le titre de la 2e édition (Murray, 1845) ; fac-similé non contrôlé",unc=["Édition imprimée exacte de la transcription (1845 ou réimpression) non vérifiée par Grok Bot 2."])
SC=lambda c,q,fr,t,ctx="",unc=None:WS("en",f"Scott's Last Expedition/Volume 1/Chapter {c}",q,fr,t,"Robert Falcon Scott",f"Scott’s Last Expedition, vol. 1 (Smith, Elder, Londres, 1913), chapitre {c} (journal)",1912,"journal",["EXPLORATION","HISTOIRE","ANTARCTIQUE"],
  "Scott mort en 1912, édition 1913 : domaine public.","transcription en.wikisource de l’édition de 1913 (journal édité par L. Huxley) ; fac-similé non contrôlé",ctx=ctx,unc=["Texte du journal tel qu’édité en 1913 ; le manuscrit original (British Library) n’a pas été consulté."]+(unc or []))
BF=lambda s,q,fr,t:WS("en",f"The Autobiography of Benjamin Franklin/Section {s}",q,fr,t,"Benjamin Franklin",f"Autobiographie (rédigée à partir de 1771), section {s}",1771,"mémoires",["HISTOIRE","SCIENCES","MEMOIRES"],
  "Franklin mort en 1790 : domaine public.","transcription en.wikisource du texte du manuscrit (graphie d’origine conservée) ; fac-similé non contrôlé")
FA=lambda l,q,fr,t:WS("en",f"The Chemical History of a Candle/Lecture {l}",q,fr,t,"Michael Faraday",f"The Chemical History of a Candle (éd. W. Crookes, 1861), leçon {l}",1861,"conférence",["SCIENCES","CHIMIE","VULGARISATION"],
  "Faraday mort en 1867, édition 1861 : domaine public.","transcription en.wikisource de l’édition de 1861 (texte recueilli par W. Crookes) ; fac-similé non contrôlé",unc=["Conférences de Noël 1860 publiées d’après une transcription de W. Crookes : formulation éditée."])
ITEMS=[
BG(17,"I scarcely hesitate to affirm, that there must be in the whole archipelago at least two thousand craters.","J’ose à peine affirmer qu’il doit y avoir dans tout l’archipel au moins deux mille cratères.",["REFLECTIVE"]),
BG(3,"I was asked whether the earth or sun moved","On me demanda si c’était la terre ou le soleil qui tournait",["FUNNY","ABSURD"]),
BG(1,"This was the first of many delightful days never to be forgotten.","Ce fut le premier de nombreux jours délicieux à ne jamais oublier.",["TENDER"]),
BG(2,"we were obliged to kill, with stones, the poultry for our own supper.","nous étions obligés de tuer à coups de pierres la volaille de notre propre souper.",["FUNNY","ABSURD"]),
BG(21,"indeed I should think that Calais or Boulogne was much more Anglified.","à vrai dire, je croirais Calais ou Boulogne bien plus anglicisés.",["IRONIC","WRY"]),
BG(11,"I dare say they were worthless vagabonds, but I never saw more miserable looking ones.","J’ose dire que c’étaient des vagabonds sans valeur, mais je n’en ai jamais vu de plus misérables.",["CYNICAL"]),
BG(4,"Well may we affirm, that every part of the world is habitable!","On peut bien affirmer que chaque partie du monde est habitable !",["REFLECTIVE"]),
BG(10,"Yet we Europeans all know how difficult it is to distinguish apart the sounds in a foreign language.","Pourtant, nous Européens savons tous combien il est difficile de distinguer les sons d’une langue étrangère.",["WRY"]),
BG(9,"This day I shot a condor.","Ce jour-là, j’ai abattu un condor.",["DARK","WRY"]),
BG(8,"The church is a curious ruin","L’église est une ruine curieuse",["WRY"]),
SC(18,"Great God! this is an awful place","Grand Dieu ! cet endroit est affreux",["DARK"],ctx="Journal du 17 janvier 1912, au pôle Sud, après la découverte de l’avance d’Amundsen."),
SC(20,"I am just going outside and may be some time.","Je sors juste, et je serai peut-être un moment.",["DARK","WRY"],ctx="Paroles du capitaine Oates rapportées par Scott dans son journal (mars 1912).",unc=["Phrase prononcée par Lawrence Oates, connue uniquement par le journal de Scott."]),
SC(20,"For God's sake look after our people.","Pour l’amour de Dieu, prenez soin des nôtres.",["DARK"],ctx="Dernière entrée du journal (29 mars 1912)."),
BF("Eight","very fond we were of Argument, & very desirous of confuting one another.","nous aimions beaucoup argumenter, et nous désirions fort nous réfuter l’un l’autre.",["WRY"]),
BF("Eleven","Perhaps I was too saucy & provoking.","Peut-être étais-je trop insolent et provocant.",["WRY","SELF_DEPRECATING"]),
BF("Six","But one does not dress for private Company as for a public Ball.","Mais on ne s’habille pas pour une compagnie privée comme pour un bal public.",["WRY"]),
BF("Nine","I presently found that I could save half what he paid me.","Je m’aperçus bientôt que je pouvais économiser la moitié de ce qu’il me versait.",["WRY"]),
BF("Thirteen","my Pockets were stuff’d out with Shirts & Stockings","mes poches étaient bourrées de chemises et de bas",["FUNNY"]),
FA("I","I claim the privilege of speaking to juveniles as a juvenile myself.","Je revendique le privilège de parler aux jeunes gens en jeune homme moi-même.",["PLAYFUL"]),
FA("II","Talk about laying on gas—why, we can actually lay on a candle!","On parle d’installer le gaz : eh bien, nous pouvons carrément installer une bougie !",["FUNNY","PLAYFUL"]),
FA("III","strange to say, we find that that part of the product is just water—nothing but water.","chose étrange, nous trouvons que cette partie du produit n’est que de l’eau, rien que de l’eau.",["UNEXPECTED"]),
FA("VI","the brightness of the candle is due to this smoke, which becomes ignited.","l’éclat de la bougie est dû à cette fumée qui s’enflamme.",["REFLECTIVE"]),
]
