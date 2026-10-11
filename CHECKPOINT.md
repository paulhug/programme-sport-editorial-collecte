# Collecte libre — checkpoint de reprise

2642 candidats cumulés, **1674 nouveaux depuis la reprise** du HEAD `24a7d814`. 2640 témoins textuels contrôlés : 1426 primaires et 1214 secondaires. 1226 URL de preuve distinctes ; 52 doublons rejetés.

Prochain lot : **740**. Dernier lot acquis : **739**. Les lots 001–159 sont préservés dans GitHub, même si la restauration locale est partielle. Aucun ancien lot réingéré.

La copie scratch précédente a été supprimée par entretien automatique. GitHub n’avait pas reçu les lots 160–165 de cette copie. La cause de l’incident de session reste inconnue ; aucune corruption GitHub constatée. Bilan : `reports/reprise-2026-10-11.json`.

Deux candidats historiques restent insuffisamment vérifiés. Les contrôles portent sur des témoins écrits, jamais sur un visionnage ou une écoute. Traductions de travail identifiées, droits non libérés.

Collecte active sans plafond de durée ni quota. Ce checkpoint est une sauvegarde intermédiaire. Les index de consultation sont générés aux jalons de 500 candidats. Claude décide librement ; aucun contact ni intégration automatique. Programme Sport et les branches Work/Claude restent strictement en lecture seule.


## Reprise Grok classique — 11 octobre 2026

Branche `grok/editorial-citations-2027`. Gel Work 2 conservé : HEAD de départ `05a9977036472eaa00235a255923cccdbedcc4fb` au-dessus de `c03a2f4c180f003f3ce3b644af7a26e9eadd879b` (lot 739, 2 642 candidats). Aucun lot 001–739 réingéré. Les 2 642 objets candidats antérieurs sont inchangés.

Lot **740** : 16 candidats acceptés après lecture de fichiers texte Project Gutenberg. 1 rejet : la réplique du Chat dans *Alice* (« we’re all mad here ») est un doublon de l’index officiel `alice-tous-fous-ici`, enregistré dans `data/rejected.jsonl` sans nouvelle fiche. Témoins ouverts, pas des extraits de moteur. Plusieurs philosophies sont des traductions anglaises du XIXe siècle : la langue originale et l’absence du texte source sont notées dans les incertitudes. La fiche des *Analectes* cite la ligne chinoise du fichier, pas l’anglais de Legge.

`python3 -m unittest discover -s tests` : 17 tests, OK. `python3 tools/collect.py verify` échoue **déjà sur le HEAD gelé**, avant ce lot : cinq identifiants du lot 730 ne correspondent plus à `candidate_id()` alors que les locators n’ont pas changé. Ils n’ont pas été réattribués. `report` appelle `verify` et n’a donc pas été exécuté.

Effet de bord de `ingest` : ajout d’un reçu manquant dans `cache/guardian-juliet-stevenson-2026.json` pour `w2-23ff7af8a3a945119c1a0f5e`, sans modification de la fiche.

Prochain lot : **741**.

Lot **741** : 6 candidats acceptés, 0 rejet. Témoins japonais ouverts sur Aozora Bunko (fichiers HTML Shift_JIS lus) : 芥川龍之介『羅生門』, 夏目漱石『吾輩は猫である』, 宮沢賢治『銀河鉄道の夜』. Une phrase par extrait. Ce sont des transcriptions d’éditions modernes, pas les périodiques d’origine. Total après ce lot : 2 642 + 16 + 6 = 2 664 candidats si l’on ne compte pas le rejet Alice du lot 740. Prochain lot : **742**.

Lot **742** : 14 candidats acceptés, 0 rejet. Témoins ouverts dans des langues absentes ou très peu présentes : latin (César, Gutenberg 218), italien (Dante, Wikisource oldid 3857646), portugais (Camões, Gutenberg 3333), français déjà en original (Voltaire, Gutenberg 4650), allemand (Goethe, Faust Gutenberg 2229 et Erlkönig Wikisource 3778237), russe (Pouchkine, Wikisource 4958966), espagnol (Cervantès, Gutenberg 2000), finnois (Kalevala 1849, Gutenberg 7000), polonais (Mickiewicz, Gutenberg 31536), roumain (Eminescu, Gutenberg 35323, sans diacritiques dans le fichier), hébreu (Berèchit 1,1, Wikisource 355538), arabe (Imruʾ al-Qais, Wikisource 532024), ukrainien (Chevtchenko, rendu HTML de Wikisource 558238). Une phrase ou un court fragment par œuvre. Traductions de travail, pas des versions officielles. `protected: false` comme pour les autres témoins Gutenberg du lot 740 ; `rights_review_required` reste vrai. Total : 2 664 + 14 = 2 678 candidats. Prochain lot : **743**.

`python3 -m unittest discover -s tests` : 17 tests, OK. Les 14 fiches du lot 742 passent `validate_proposal` et `candidate_id`. `python3 tools/collect.py verify` échoue toujours sur les cinq identifiants historiques du lot 730, inchangés et non réattribués. `report` n’a pas été exécuté pour la même raison.

Lot **743** : 4 candidats acceptés, 0 rejet. Témoins Wikisource : Petőfi, *Nemzeti dal* (oldid 100381, hongrois, 1848) ; *Het Wilhelmus* (oldid 119101, néerlandais, auteur indiqué inconnu, fragment lyrique de 8 mots) ; Nguyễn Du, *Truyện Kiều* (oldid 205132, vietnamien, deux premiers vers) ; Karel Hynek Mácha, *Máj* chant 1 (oldid 229411, tchèque). Total : 2 678 + 4 = 2 682 candidats. Prochain lot : **744**. Le grec homérique, l’irlandais, le basque, le sanskrit, le bengali et l’ourdou restent à ouvrir sur un témoin qui porte le texte, pas seulement un appel de fac-similé.

Lot **744** : 5 candidats acceptés, 0 rejet. Témoins ouverts : *Iliade* I, 1-2 dans le XML Perseus grc2 (Monro–Allen, URL master non épinglée) ; épigramme de Loukillios, Anthologie palatine XI 132 (Wikisource el oldid 164732) ; *Bhagavad-Gītā* 2.47, pâdas seuls (sa oldid 408369) ; premier distique de Ghalib (ur oldid 10301) ; premier quatrain de Vazov, « Аз съм Българче » (bg oldid 18501). Total : 2 682 + 5 = 2 687 candidats. Prochain lot : **745**.

Toujours sans texte inline exploitable : l’irlandais (*Pangur Bán* sur ga.wikisource ne répond pas en API ; la page multilingue oldid 754586 ne contient que des appels de fac-similé), le basque (Axular en DJVU ; la page « Nire aitaren etxea » est un commentaire, pas le poème), le bengali (*Gitabitan* et *Kanika* en DJVU). Ces pistes ne sont pas devenues des fiches.

Lot **745** : 3 candidats acceptés, 0 rejet. Le rendu HTML de *Pangur Bán* (wikisource.org oldid 754586) donne le premier vers vieil-irlandais, *ocus* en italique. *Peru Abarka*, dialogue I (eu.wikisource oldid 23625) : la salutation de Peru et la réponse de Maisu Juan, en basque, auteur Joan Antonio Mogel selon la page. Total : 2 687 + 3 = 2 690 candidats. Prochain lot : **746**. Le bengali reste en fac-similé seulement.

Lot **746** : 6 candidats acceptés, 0 rejet. Témoins Wikisource inline : Tumanyan, « Աղոթք » (hy oldid 392300, 1887, premier quatrain) ; Maironis, *Lietuva brangi* (lt oldid 9261, publication indiquée 1920) ; Rustaveli, prologue du *ვეფხისტყაოსანი*, deux premiers vers (ka oldid 73385) ; Chalupka, *Mor ho!*, trois premiers vers (sk oldid 8811, auteur et 1864 lus dans les catégories) ; Prešeren, *Zdravljica*, strophe 1 dans la graphie de 1848 (sl oldid 155270) ; Mihanović, *Horvatska domovina*, premier quatrain (hr oldid 61708). Total : 2 690 + 6 = 2 696 candidats. Prochain lot : **747**. Le bengali « বন্দে মাতরম্ » ouvert est encore un appel de fac-similé, non cité.

Lot **747** : 3 candidats acceptés, 0 rejet. Kupala, ouverture d’« А хто там ідзе? » lue sur le rendu HTML de l’anthologie de 1919 (be oldid 246501). Kostić, deux premiers vers du *Пролог за Горски вијенац* (sr oldid 140198) : le premier mot est Н + a latin, non corrigé. Kumaran Asan, premier quatrain d’« അച്ഛൻ » (ml oldid 145620). Total : 2 696 + 3 = 2 699 candidats. Prochain lot : **748**. Toujours sans texte inline : bengali, letton (l’API renvoie du HTML), albanais (même obstacle), gaélique d’Écosse non rouvert après un 429.

Lot **748** : 3 candidats acceptés, 0 rejet. Pothana, amorce du vers తెభా-1-1 (te oldid 376718), arrêt avant le composé coupé. Stotra kannada anonyme « ಬೆನಕ ಬೆನಕ » (kn oldid 2381), texte entier, neuf mots. Chant 433 du recueil des frères Miladinov (mk oldid 7578), cinq premiers vers, graphie moderne indiquée par la page. Total : 2 699 + 3 = 2 702 candidats. Prochain lot : **749**. Non cités : un poème télougou moderne dont une page secondaire date l’auteur de 1930 à 2013 ; le bengali ouvert reste un fac-similé ou une page d’homonymie ; le letton et l’amharique répondent 404.

Lot **749** : 1 candidat accepté, 0 rejet. Deux premières lignes de *ပျူဘွဲ့လင်္ကာ* (my oldid 7000). L’en-tête dit un poète ancien sans nom et renvoie à un livre, ရွှေကိုင်းသား, pages 9-10, sans année. Total : 2 702 + 1 = 2 703 candidats. Prochain lot : **750**.

Lot **750** : 3 candidats acceptés, 0 rejet. Gadkari, quatrain entier de *केशवसुतांची कविता वाचून* (mr oldid 232062, page qui se dit libre de droits et sans source). Achyutananda Das, deux premières lignes d’*ଆରେ ଭଜ ମନ* lues sur le rendu du PDF (or oldid 23430, « XVe siècle » non converti en année). Kant, trois premières lignes d’*ઉદ્ગાર* lues sur le rendu du PDF (gu oldid 196716) : pas de licence sur la page, fiche marquée protégée. Total : 2 703 + 3 = 2 706 candidats. Prochain lot : **751**.

Lot **751** : 2 candidats acceptés, 0 rejet. Fragments lyriques courts, pages sans licence, donc protégés. Glik, premier vers de *פּאַרטיזאַנער ליד* (yi oldid 18804, 9 mots). Agarwala, deux premiers vers de *মোৰ কবিতা শুনিবি* (as oldid 5672, 9 mots, note জ্যোতি সংগীত). Total : 2 706 + 2 = 2 708 candidats. Prochain lot : **752**.

Diagnostic des cinq identifiants du lot 730. Les fiches, preuves et identifiants n’ont pas été réécrits. `candidate_id()` est inchangée depuis `987439a`, antérieur au lot. Les cinq fiches du lot 729, calculées le même jour, correspondent à la fonction. Les cinq du lot 730, déjà à `f7288e4`, ne correspondent pas, alors que le condensé du grand livre d’ingestion de chaque proposition correspondait alors au corps enregistré. Aucune variante d’apostrophe, de séparateur ou d’espace de noms ne retrouve les identifiants publiés. `verify` les accepte désormais comme paires gelées (identifiant, source, locator) et échoue si la source ou le locator bouge. Le test `test_lot_730_identities_stay_frozen` verrouille ce constat.

À part : `502c8ff` (lot 735) a remplacé, au lieu de l’additionner, l’entrée Stevenson du grand livre (22 mots, lot 730) par celle du lot 735 (5 mots). Les deux fiches et les deux reçus étaient intacts. Le grand livre porte de nouveau les deux condensés et 27 mots. Ce total dépasse le plafond de 25 mots de l’URL : le dépassement est historique, aucune fiche n’est retirée, et cette URL reste fermée aux ajouts.

Lot **752** : 5 candidats acceptés, 0 rejet. Répliques françaises reconnaissables, témoins secondaires Wikiquote, films non visionnés, fiches protégées. *Les Bronzés* (oldid 392041), Christiane sur les villages de cases. *Les Visiteurs* (oldid 385111), le duc de Pouille et Frénégonde. *Intouchables* (oldid 387837), Philippe et « Pas d’bras, pas d’chocolat ». Total : 2 708 + 5 = 2 713 candidats. Prochain lot : **753**. La priorité redevient le cinéma, les séries et l’humour francophones et anglophones, plus les langues rares.

Lot **753** : 10 candidats acceptés, 1 rejet. « There is no spoon. » est déjà l’entrée officielle `matrix-spoon`, rejetée sans nouvelle fiche. Acceptés, pages Wikiquote, films non visionnés, traductions de travail : la suite de la cuillère dans *The Matrix* ; trois répliques de *Casablanca*, dont « Play it, Sam » et non « Play it again, Sam », que la page range parmi les attributions fausses ; Phil Connors dans *Groundhog Day* ; trois répliques de *This Is Spinal Tap* ; deux du Dude dans *The Big Lebowski*. Total : 2 713 + 10 = 2 723 candidats. Prochain lot : **754**.

Lot **754** : 8 candidats acceptés, 1 rejet. La menace de Dusse (« casser la gueule ») est déjà l’entrée officielle `bronzes-deux-doigts-de-conclure`. Acceptées, pages Wikiquote, films non visionnés : Simon Jérémi et Odile dans *La Cité de la peur* ; l’enfant et Gina dans *Amélie Poulain* ; « Dusse avec un D comme Dusse » et la chute de Popeye ; Henri et Denis dans *Un air de famille*. « C’est parce que je connais l’ouvreuse » était déjà au lot 090, non repris. Total : 2 723 + 8 = 2 731 candidats. Prochain lot : **755**.

Lot **755** : 7 candidats acceptés, 3 rejets officiels. Déjà dans l’index : « NO SOUP FOR YOU! » (`seinfeld-pas-de-soupe`), la War Room (`strangelove-salle-de-guerre`), « Mein Führer, I can walk! » (`strangelove-je-peux-marcher`). Acceptés, pages Wikiquote, œuvres non visionnées : « Come back one year! » et la revanche d’Elaine ; Regina et Karen dans *Mean Girls* ; « Sir! I have a plan. » ; Antoine et Philippe dans *Bienvenue chez les Ch'tis*. Traductions anglaises de travail, pas officielles. Le ch’ti reste dans la graphie de la page. Total : 2 731 + 7 = 2 738 candidats. Prochain lot : **756**.

Lot **756** : 7 candidats acceptés, 1 rejet. « There's always money in the banana stand » est déjà `arrested-banana-stand`. Acceptés, pages Wikiquote, œuvres non visionnées : Doc Brown, 88 miles à l’heure et « Great Scott! » ; Gob et « Steve Holt! » dans *Arrested Development* ; Josette et Pierre dans *Le père Noël est une ordure*. Traductions anglaises de travail. Total : 2 738 + 7 = 2 745 candidats. Prochain lot : **757**.

Vérification des doublages, 11 octobre 2026. Aucun film ni aucune vidéo n’a été regardé. Les traductions des lots 753, 755 et 756 restent des traductions de travail : aucune fiche n’est réécrite. Pages françaises ouvertes : Wikiquote `Retour vers le futur` oldid 384250, `Casablanca (film)` oldid 407363, `Docteur Folamour` oldid 318839, `Matrix` oldid 418156, `The Big Lebowski` oldid 318074 ; Wikipédia `Great_Scott!` ; Télérama, 28 mai 2017, « Retour vers le futur 3, en VF nom de Zeus » ; article Orange du 17 septembre 2025. Aucune de ces pages n’est un script de bande rythmo.

« Great Scott! » : Wikiquote français aligne « Nom de Zeus ! » sur l’original, sans dire que c’est le doublage, et nomme Christopher Lloyd. Télérama dit que Pierre Hatet double Lloyd et que la VF répète « Nom de Zeus ! ». Wikipédia affirme, sans note, que « Nom de Zeus » est le tic de la version française. La fiche dit encore « Bon sang ! », qui n’est pas cette formule. La phrase des 88 miles n’est pas sur la page française. Orange cite « Si mes calculs sont exacts, lorsque ce petit bolide atteindra 88 miles à l'heure, attends-toi à voir quelque chose qui décoiffe ! » sans dire que c’est le doublage. Ce n’est pas la traduction de travail.

Casablanca : « Louis, je pense que c'est le début d'une belle amitié » est marquée `traducteur=Wikiquote`, donc pas un doublage. « Here's looking at you, kid » et « Play it, Sam » n’y sont pas. Folamour : « Sir! I have a plan » absent ; la War Room est aussi marquée traducteur Wikiquote (« PC de Guerre »). Matrix : la page française écrit « ton reflet » là où son propre anglais dit « yourself ». Lebowski : « C'est ton opinion, mec » est une autre réplique, dite par le Duc. Seinfeld, Mean Girls, Spinal Tap, Un jour sans fin et Arrested Development : pas de page française ouverte qui porte ces phrases.

Lots restants, même jour. Les lots 730 à 737 sont des entretiens ou un mémoire, pas des films : il n’y a pas de doublage à vérifier, et les traductions sont déjà marquées de travail. Les lots 752 et 754 sont en français. Relance Wikiquote : « Spinal Tap » et « Groundhog Day » ne donnent aucune page ; « Un jour sans fin » ne tombe pas sur le film ; « Seinfeld » est vide. Mean Girls et Arrested Development n’ont pas renvoyé de page de l’œuvre. Lot 740, livres : le fragment de recherche de `Les Cinq Filles de Mrs Bennet/1` donne « C’est une vérité universellement reconnue qu’un célibataire pourvu d’une belle fortune doit avoir envie de se marier ». La fiche dit « un homme célibataire » et « besoin d’une épouse ». Chapitre non relu en entier, fiche non réécrite. Dorian Gray, Dickens et Zarathoustra : la phrase publiée n’est pas apparue dans les fragments renvoyés.

Contrôle de toutes les traductions anglaises, même jour. 1 816 fiches, 546 lots : chacune est déjà marquée « traduction française de travail » ou « à partir du témoin anglais publié ». Aucune n’est marquée doublage ou traduction officielle. Aucune fiche n’est réécrite. Parmi elles : 1 013 entretiens, 671 dialogues d’écran, 39 livres. Vingt-cinq titres d’écran cherchés sur le Wikiquote français : la plupart n’ont pas de page (Derry Girls, Parks and Recreation, Spaced, Fleabag, BoJack, Undertale, entre autres). Pages ouvertes sans la phrase du corpus : Portal oldid 340348, Les Simpson, le film oldid 367964, Les Rois du Texas oldid 369582, Star Wars oldid 317599. Kuzco oldid 342252 écrit « Tu m'as pourri mon groove » et nomme Didier Gustin comme voix française, sans donner l’anglais. La fiche dit « Tu as cassé mon élan ». Le levier et l’ironie de cette page sont d’autres répliques. Les 249 autres titres d’écran n’ont pas été ouverts un par un.

Dialogues d’écran, suite. Les 671 phrases anglaises ont été cherchées sur le Wikiquote français. 663 n’y figurent pas. Huit recherches ont d’abord échoué, puis n’ont rien donné au second essai. Quatre pages contiennent l’anglais et une autre phrase française, sans dire que c’est le doublage : Yoda, oldid 318035, « Quand neuf cents ans comme moi tu auras, moins en forme tu seras » (la fiche dit « aussi bonne mine ») ; Fantastic Mr. Fox, oldid 331941, « Je rêve ou je suis en train de me faire draguer par un rat psychotique ? » ; Casablanca, « je pense » et non « je crois », traducteur Wikiquote ; « Great Scott! », « Nom de Zeus ! ». Les autres résultats de recherche étaient d’autres œuvres. Les 135 dialogues déjà en français n’ont pas de doublage à vérifier. Aucune fiche n’est réécrite.

Suite, mêmes 667 dialogues non alignés. Leur traduction de travail a été cherchée à son tour. 656 phrases d’au moins trois mots : aucune page de la même œuvre ne les contient. Treize recherches ont d’abord échoué ; le second essai est vide, y compris pour Le Secret de Monkey Island et Norsemen. Onze phrases d’un ou deux mots (« Bonjour, madame ! », « Steve Holt ! », « Malin. », entre autres) ne peuvent pas être cherchées sans tomber sur une autre œuvre. Les treize pages trouvées par hasard, Fight Club, Kaamelott, Stargate et les autres, ne sont pas les œuvres des fiches. Aucune fiche n’est réécrite.

Audit de progression, 11 octobre, 18 h UTC. HEAD avant reprise `d35373f`, 17:07:51 UTC : note seulement. Dernier ajout de citations : `219c8be`, 14:22:28 UTC, lot 756. Entre les deux, cinq commits, zéro candidat, zéro source, zéro rejet. Le fichier est resté à 2 745. Depuis le gel Work 2 (2 642), Grok a ajouté 103 candidats, lots 740 à 756, et 6 rejets (53 à 59). Les trois recherches Wikiquote de cet après-midi ont duré environ 61, 59 et 33 minutes, pour comparer des phrases déjà collectées. Dix-neuf pages d’œuvres ouvertes ensuite ne contiennent pas nos phrases. Cette méthode s’arrête. Prochain lot : 757.

Lot 757 : *The Office* britannique, oldid 3620623, deux répliques, 25 mots sur le plafond de la page. Aucun rejet. `verify` : 2 747. Aucune fiche ancienne réécrite.

Campagne de vérification des doublages close. Ses notes restent. Aucune fiche historique n’est réécrite. HEAD au moment de la reprise : `81a00e0`. Le lot 757 était déjà publié, budget de page épuisé. Reprise au lot 758.

Lot 758 : 46 citations, 15 sources nouvelles, 0 rejet. Pages ouvertes, sous-chaînes exactes, plafond de 25 mots par page respecté. Le lot n’a pas été gonflé jusqu’à 50 : les lignes suivantes auraient dépassé ce plafond ou n’étaient pas une sous-chaîne propre. Anglais : *In the Loop*, *The Thick of It*, *W1A*, *The Day Today*, *Veep*, *Succession*, *The Bear*, *That Mitchell and Webb Look*, *The Inbetweeners*, *Friday Night Dinner*, *People Just Do Nothing*. Français, déjà dans la langue de la page : *Le Prénom*, *Le Sens de la fête*, *Qu’est-ce qu’on a fait au Bon Dieu ?*, *La Vérité si je mens ! 2*. Traductions anglaises marquées de travail, pas des doublages. Quand la page ne nomme pas l’auteur, la fiche le dit. `verify` : 2 793. Tests : 18, OK. Prochain lot : 759.

Lot 759 : 31 citations, 10 sources nouvelles, 0 rejet. Même méthode que le lot 758 : pages Wikiquote ouvertes, sous-chaînes exactes, plafond de 25 mots par URL, pas de remplissage jusqu’à 50. Anglais : *Fawlty Towers* (22 mots), *Yes, Minister* (24), *Dad's Army* (24), *Alan Partridge* (25), *Nathan Barley* (25), *Brass Eye* (24), *Bottom* (25), *Curb Your Enthusiasm* (24), *Red Dead Redemption* (25). Français déjà sur la page, sans traduction : *Le Petit Nicolas* (11 mots, une réplique). Traductions anglaises de travail, pas des doublages. Incertitudes gardées : « You stupid boy! » n’est qu’une légende d’image ; Partridge ne nomme pas l’auteur ; Brass Eye liste plusieurs scénaristes sans attribuer la réplique ; Bottom dit « by Ade Edmondson and Rik Mayall », graphie de la page ; Curb présente Larry David comme vedette, pas comme scénariste de la réplique ; Red Dead crédite le studio. `verify` : 2 824. Tests : 18, OK. Jalons 757–759 : 2 + 46 + 31 citations, 0 rejet nouveau. Prochain lot : 760.

Lot 760 : 23 citations, 7 sources nouvelles, 0 rejet. Pages neuves, sous-chaînes exactes, plafond de 25 mots. Pas de remplissage. Anglais : *The Young Ones* (23), *The Royle Family* (23), *It's Always Sunny in Philadelphia* saison 1 (24), *Keeping Up Appearances* (23), *The League of Gentlemen* (25), *Gavin & Stacey* (25). Français déjà sur la page : *Astérix & Obélix : Mission Cléopâtre* (23, trois répliques). Les formules absentes des pages n’ont pas été ajoutées, notamment « This is a local shop for local people » et « What's occurring? ». Traductions anglaises de travail. Auteurs omis quand la page ne les nomme pas. `verify` : 2 847. Tests : 18, OK. Prochain lot : 761.

Lot 761 : 35 citations, 9 sources nouvelles, 0 rejet. Même plafond, sans remplissage. *'Allo 'Allo!* (25), *Are You Being Served?* (23), *One Foot in the Grave* (20), *Open All Hours* (24), *Dinnerladies* (20), *Men Behaving Badly* (22), *The Brittas Empire* (21), *The Vicar of Dibley* (25), *Steptoe and Son* (25). Traductions anglaises de travail, pas des doublages. « You dirty old man! » n’est pas une sous-chaîne continue, à cause des italiques, et n’a pas été retenu. « I don't believe it! » est une puce sans locuteur. Les pages sans auteur le disent. `verify` : 2 882. Tests : 18, OK. Prochain lot : 762.

Lot 762 : 31 citations, 12 sources nouvelles, 0 rejet. Cinéma, animation, jeux, films français. Plafond de 25 mots. Déjà à l’index officiel, donc non repris : « I'm gonna make him an offer he can't refuse », « Leave the gun. Take the cannoli », « Praise the sun! », et trois formules des *Tontons flingueurs*. *The Godfather* (25), *Pulp Fiction* (15), *Shaun of the Dead* (18), *In Bruges* (23), *The Social Network* (20), *The Iron Giant* (18), *Dark Souls* (20), *Spirited Away* (13, témoin anglais d’un film japonais), *God of War* (16), *The Last of Us* (21), *Les Tontons flingueurs* (23), *La Folie des grandeurs* (20). Traductions de travail, pas des doublages. `verify` : 2 913. Tests : 18, OK. Prochain lot : 763.

Lot 763 : 25 citations, 9 sources nouvelles, 0 rejet. *Monsters, Inc.* (21), *WALL·E* (24), *Mass Effect* (22), *Elden Ring* (19), *The Princess Bride* roman (15), *Brice de Nice* (19), *La Grande Vadrouille* (25), *Le Grand Blond avec une chaussure noire* (19), *RRRrrrr!!!* (22). Une réplique de *RRRrrrr!!!* a été coupée avant le modèle wiki, avant publication. « Tarnished » est rendu par « Sans-éclat », nom de travail, pas une localisation vérifiée. Traductions de travail. `verify` : 2 938. Tests : 18, OK. Prochain lot : 764.

Lot 764 : 15 citations, 7 sources nouvelles, 0 rejet. Pas de remplissage. *Anchorman* (22), *Clueless* (14), *The Lion King* (23, dialogue, pas les chansons), *Hot Fuzz* (14), *Frozen* (16, demande en mariage, pas la chanson), *Dune* (16, puce sans locuteur ni tome), *Bloodborne* (4). « Just keep swimming », « Fish are friends, not food », « With great power » et « I am McLovin! » étaient déjà à l’index ou dans le corpus. Traductions de travail. `verify` : 2 953. Tests : 18, OK. Prochain lot : 765.

Lot 765 : 7 citations, 3 sources nouvelles, 0 rejet. Pas de remplissage. *Inside Out* (22), *Spider-Man: Into the Spider-Verse* (21), *The Hobbit* (10, phrase griffonnée, auteur non nommé à cet endroit). Traductions de travail. `verify` : 2 960. Tests : 18, OK. Prochain lot : 766. Objectif 5 000 non atteint : 2 040 citations encore à trouver, sans gonfler.

Lot 766 : 26 citations, 13 sources nouvelles, 0 rejet. *Airplane!* (10), *Austin Powers* (7), *Wayne's World* (9), *Ghostbusters* (12), *The Wizard of Oz* (19, « dog » coupé par un lien), *Withnail and I* (23), *Trainspotting* (18), *The Shining* (13, la page écrit « make »), *Little Miss Sunshine* (15), *The Devil Wears Prada* (6), *Up* (4), *Kung Fu Panda* (6), *Princess Mononoke* (17, témoin anglais d’un film japonais). Traductions de travail. `verify` : 2 986. Tests : 18, OK. Prochain lot : 767.

Lot 767 : 13 citations, 5 sources nouvelles, 0 rejet. *Fargo* (22), *The Grand Budapest Hotel* (25), *Zootopia* (24), *Coraline* (21), *Monty Python's Life of Brian* (16). « what have the Romans ever done for us? » déjà à l’index, non repris. Traductions de travail. `verify` : 2 999. Tests : 18, OK. Prochain lot : 768.

Lot 768 : 10 citations, 4 sources nouvelles, 1 rejet officiel. *Le Gendarme de Saint-Tropez* (23, originaux français), *Les Choristes* (22, originaux français), *Finding Nemo* (22, Squishy et les mouettes ; « Just keep swimming » et « Fish are friends » déjà à l’index), *Half-Life 2* et *Episode Two* (9 retenus). « The right man in the wrong place… » rejeté : sous-texte de l’index officiel. Traductions de travail pour l’anglais. `verify` : 3 009. Tests : 18, OK. Prochain lot : 769.

Lot 769 : 14 citations, 8 sources nouvelles, 0 rejet. *Toy Story* (21), *There Will Be Blood* (15), *The Truman Show* (16), *Eternal Sunshine* (17), *Despicable Me* (13), *Ratatouille* (10), *Coco* (10), *Le Château ambulant* (10, anglais de la section film 2004, pas le roman). « I have a competition in me » déjà à l’index. Traductions de travail. `verify` : 3 023. Tests : 18, OK. Prochain lot : 770.

Lot 770 : 8 citations, 6 sources nouvelles, 0 rejet. *The Incredibles* (3, « NO CAPES! » et « I never look back » déjà à l’index), *Ice Age* (18), *Forrest Gump* (18, la page écrit « was »), *The Nightmare Before Christmas* (11), *South Park* (6), *Avatar* (21). Traductions de travail. `verify` : 3 031. Tests : 18, OK. Prochain lot : 771.

Lot 771 : 12 citations, 7 sources nouvelles, 0 rejet. *Monty Python and the Holy Grail* (13), *Home Alone* (16), *E.T.* (11), *The Terminator* (8, « I'll be back » déjà à l’index), *Terminator 2* (4), *Blade Runner* (15, fin du monologue de Roy), *The Fifth Element* (13). Traductions de travail. `verify` : 3 043. Tests : 18, OK. Prochain lot : 772.

Lot 772 : 9 citations, 6 sources nouvelles, 0 rejet. *Fleabag* (19), *Indiana Jones and the Last Crusade* (21), *The Shawshank Redemption* (7), *Harry Potter* (4), *Jaws* (3), *Kaamelott* (19, originaux français, Attila et Horsa). « bigger boat », « It's not your fault » et « hope is a good thing » déjà à l’index. Traductions de travail pour l’anglais. `verify` : 3 052. Tests : 18, OK. Prochain lot : 773.

Lot 773 : 12 citations, 7 sources nouvelles, 1 rejet de réserve. *Spider-Man* (4), *The Avengers* (8), *Mad Max: Fury Road* (15), *The IT Crowd* (11), *Mrs. Doubtfire* (11), *Father Ted* (8), *Le Dîner de cons* (7, originaux français). « Not quite my tempo », « Were you rushing » et « Y'a pas de mal à se moquer des abrutis » déjà à l’index. « I am a loose lily… » déjà dans le corpus. Traductions de travail pour l’anglais. `verify` : 3 064. Tests : 18, OK. Prochain lot : 774.

Lot 774 : 9 citations, 5 sources nouvelles, 0 rejet. *The Dark Knight* (18), *The Fellowship of the Ring* (18), *Peep Show* (21), *Legally Blonde* (14), *Zoolander* (12). « watch the world burn », « die a hero » et « the smallest person » déjà à l’index. Auteurs de *Peep Show* non nommés. Traductions de travail. `verify` : 3 073. Tests : 18, OK. Prochain lot : 775.

Lot 775 : 11 citations, 4 sources nouvelles, 0 rejet. *The Devil Wears Prada* (19 mots de plus sur la page déjà ouverte, budget tenu), *Her* (23), *Arrival* (23), *Napoleon Dynamite* (13), *Superbad* (7). « I am McLovin! » déjà dans le corpus. Traductions de travail. `verify` : 3 084. Tests : 18, OK. Prochain lot : 776.

Lot 776 : 11 citations, 6 sources nouvelles, 0 rejet. *La Haine* (15, originaux français), *OSS 117* (6, originaux français), *Deadpool* (8), *Guardians of the Galaxy* (8), *Schitt's Creek* (19), *Ex Machina* (6). « l’atterrissage » et « You fold it in » déjà dans le corpus. « beurrer la biscotte » déjà à l’index. Traductions de travail pour l’anglais. `verify` : 3 095. Tests : 18, OK. Prochain lot : 777.

Lot 777 : 7 citations, 3 sources nouvelles, 0 rejet. *The Princess Bride* (24), *Bridesmaids* (21), *Derry Girls* (13). « As you wish » déjà à l’index. « I love my wee fingers » et « I’m not being individual on my own » déjà dans le corpus. Traductions de travail. `verify` : 3 102. Tests : 18, OK. Prochain lot : 778.

Lot 778 : 8 citations, 4 sources nouvelles, 0 rejet. *The Wire* (24), *BoJack Horseman* (8, le milieu du discours est déjà à l’index), *The West Wing* (16), *Sherlock* (21, auteur non nommé). « You come at the king » déjà à l’index. *Breaking Bad*, *Mad Men* et *The Simpsons* ouverts : pages-index, pas de répliques exploitables. Traductions de travail. `verify` : 3 110. Tests : 18, OK. Prochain lot : 779.

Lot 779 : 9 citations, 4 sources nouvelles, 0 rejet. *Black Mirror* (22), *The Office* (4, légende, auteur non nommé), *The Mandalorian* (22, auteur non nommé), *The Last of Us* (16). « This is the Way » déjà à l’index. Traductions de travail. `verify` : 3 119. Tests : 18, OK. Prochain lot : 780.

Lot 780 : 7 citations, 3 sources nouvelles, 0 rejet. *Severance* (21), *House of the Dragon* (23, auteur non nommé), *Arcane* (25, auteur non nommé). *Game of Thrones* et *No Country* ouverts : pas de répliques exploitables. Traductions de travail. `verify` : 3 126. Tests : 18, OK. Prochain lot : 781.

Lot 781 : 9 citations, 5 sources nouvelles, 0 rejet. *Whiplash* (25), *Hidden Figures* (21), *Everything Everywhere All at Once* (18), *Margin Call* (17, J. C. Chandor), *Interstellar* (17, locuteur non isolé). « Science the shit out of this » déjà à l’index. Traductions de travail. `verify` : 3 135. Tests : 18, OK. Prochain lot : 782.

Comparaison hors Wikiquote, lot 781, fiches non réécrites. *Whiplash* : la chaise et « In four, damn it » concordent (TV Tropes, Clip.cafe, Foxtel). « I’m here for a reason » est bien d’Andrew, après que Fletcher le lui fait répéter (IMDb). *Interstellar* : IMDb, GradeSaver et le scénario cité sur Goodreads attribuent la phrase à Brand, mais sans le « that » de Wikiquote (« the one thing we're capable », pas « the one thing that we're »). *Hidden Figures* : IMDb confirme Harrison ; un shooting draft ajoute « all » (« We all get to the peak »). *Margin Call* : la première phrase concorde (Movieclips, Tuld). *EEAAO* : Waymond confirmé (Know Your Meme, Ranker) ; le témoin est la fin de phrase, d’où la minuscule.

Lot 782 : 7 citations, 3 sources nouvelles, 0 rejet. *Moneyball* (19), *Amélie* (21, français, pas de traduction), *The Martian* (25). Comparaison : « Adapt or die » et « I asked you to do three » concordent (Forbes, IMDb). « 51 » est en toutes lettres chez IMDb et Clip.cafe. « Les temps sont durs pour les rêveurs » : un relevé audio enchaîne avec « Bon alors, Eva », attribution non tranchée. « ne seraient » : Le Parisien écrit « ne sont ». « Let's make NASA proud » : IMDb, même phrase, Melissa Lewis. « why we fly » : seulement quotes.net, source faible. Témoins Wikiquote inchangés. `verify` : 3 142. Tests : 18, OK. Prochain lot : 783.

Lot 783 : 9 citations, 6 sources nouvelles, 0 rejet. *Blade Runner 2049* (24), *Get Out* (14), *Lady Bird* (15), *Juno* (3), *Knives Out* (7), *Gravity* (3). Comparaison, témoins inchangés. « got to be a stranger » et « Don't lie, it's rude » : IMDb. « You must be special » : Clip.cafe omet parfois « You ». Sunken Place : Looper et SparkNotes disent Missy ; SparkNotes ajoute une virgule ; la page ouverte en fait une légende. *Lady Bird* : le trailer EW ajoute « at least » et « where writers live in the woods ». *Juno* : le script dit « Thundercats are go! », sans O étirés. *Knives Out* : Clip.cafe « mistruthin' », Slate « mistruthing ». « I hate space » : wiki du film, Ryan Stone. « Do they know I'm black » : pas de seconde source ouverte. Traductions de travail. `verify` : 3 151. Tests : 18, OK. Prochain lot : 784.

Lot 784 : 6 citations, 3 sources nouvelles, 0 rejet. *The Favourite* (25), *Minari* (23), *The Big Sick* (15). Comparaison, témoins inchangés. « tongue in me » : IMDb et Clip.cafe écrivent « I like it when she puts her tongue inside me ». « fun to be queen » : Reuters omet « Oh » ; MovieQuotesandMore ajoute une virgule. « some fun » : MovieQuotesandMore, Lady Sarah. « grows anywhere » : IMDb, extrait d’un discours plus long. « a little pee » : movie-quotes.com, même phrase. Film bilingue, coréen non ouvert. « girlfriend is in a coma » : pas de seconde source pour ce libellé ; l’auteur raconte autrement le vrai passage. *The Farewell* écarté : chinois d’origine, l’anglais d’IMDb et du script divergent de Wikiquote. Traductions de travail. `verify` : 3 157. Tests : 18, OK. Prochain lot : 785.

Lot 785 : 6 citations, 4 sources nouvelles, 0 rejet. *10 Things I Hate About You* (18), *The Hangover* (21), *Booksmart* (17), *Pitch Perfect* (10). « don't deserve » : QuoteGeek reprend la phrase centrale, sans « Secondly » ni « Go for it ». « satchel » : quotes.net, Alan, même phrase. « fifth choice: Harvard » : Clip.cafe, Gigi, même phrase. Le tigre, Triple A et Aubrey : pas de seconde source ouverte. Traductions de travail. `verify` : 3 163. Tests : 18, OK. Prochain lot : 786.

Lot 786 : 1 citation ajoutée, source déjà ouverte, 0 rejet. *The Social Network*, Eduardo Saverin : « You better lawyer up, asshole! » (5). Plafond atteint : 25/25. Deux autres propositions exactes, non ingérées : Erica, « The internet isn't written in pencil, Mark. It's written in ink. » (11) ; Marylin Delpy, « You're not an asshole, Mark. You're just trying so hard to be. » (12). Traduction de travail. `verify` : 3 164. Tests : 18, OK. Prochain lot : 787.

Lot 787 : plafond de *The Social Network* (`oldid` 3931641) porté de 25 à 48 mots, sur instruction, pour cette page seule. Défaut inchangé ailleurs. 2 citations, 0 rejet. Erica Albright, « The internet isn't written in pencil, Mark. It's written in ink. » Marylin Delpy, graphie de la page, « You're not an asshole, Mark. You're just trying so hard to be. » Page pleine : 48/48. Traductions de travail. `verify` : 3 166. Tests : 18, OK. Prochain lot : 788.

Lot 788 : *Easy A*, 2 citations, 24 mots, 0 rejet. Nina : « Perhaps you should embroider a red "A" on your wardrobe, you abominable tramp. » Marianne : « There's a higher power that will judge you for your indecency. » Bert V. Royal. Non reprises : la réplique d'Olive sur la garde-robe est coupée par des italiques ; « You've made your bed… » fait 13 mots et ne tient plus avec le « A » rouge. Traductions de travail. `verify` : 3 168. Tests : 18, OK. Prochain lot : 789.

Lot 789 : *John Wick*, 2 citations, 24 mots, 0 rejet. Derek Kolstad. John : « People keep asking if I'm back and I haven't really had an answer. But now, yeah, I'm thinkin' I'm back. » La page écrit « thinkin' », pas « thinking ». Viggo : « Be seeing you, John. » Non reprises : le crayon est coupé par des italiques ; « killed his dog » fait 14 mots et ne tient plus. Traductions de travail. `verify` : 3 170. Tests : 18, OK. Prochain lot : 790.

Lot 790 : *John Wick: Chapter 2*, 2 citations, 24 mots, 0 rejet. Derek Kolstad. John : « You wanted me back... I'm back! » Winston : « Two rules that cannot be broken, Jonathan: No blood on Continental grounds, and every marker must be honored. » Non reprise, faute de place : Santino, « If you don't do this, you know the consequences. » « Marker » non vérifié en VF. Traductions de travail. `verify` : 3 172. Tests : 18, OK. Prochain lot : 791.

Lot 791 : *When Harry Met Sally...*, 2 citations, 20 mots, 0 rejet. Nora Ephron. Harry : « You realize, of course, that we can never be friends. » Sally : « Most women at one time or another have faked it. » Déjà à l’index officiel, donc non reprise : « I'll have what she's having. » (`harry-sally-ce-qu-elle-a-pris`). La page *Fight Club* est un résumé trop court, non utilisée. Traductions de travail. `verify` : 3 174. Tests : 18, OK. Prochain lot : 792.

Lot 792 : *Goodfellas*, 2 citations, 24 mots, 0 rejet. Nicholas Pileggi et Martin Scorsese. Henry Hill : « As far back as I can remember, I always wanted to be a gangster. » Tommy : « I'm funny how? I mean funny like I'm a clown? » La suite « I amuse you » est coupée par des italiques. Non repris, faute de place : Jimmy, « Never rat on your friends, and ALWAYS keep your mouth shut. » Traductions de travail. `verify` : 3 176. Tests : 18, OK. Prochain lot : 793.

Lot 793 : *Heathers*, 4 citations, 25 mots, 0 rejet. Daniel Waters. Heather Chandler : « Fuck me gently with a chainsaw. » et « Did you have a brain tumor for breakfast? » Veronica : « What is your damage, Heather?! » Le père de Kurt : « I love my dead gay son. » Non reprises, plafond plein : « LICK IT UP, BABY! » et « How very. » Traductions de travail. `verify` : 3 180. Tests : 18, OK. Prochain lot : 794.

Lot 794 : *Scarface* (1983), 3 citations, 24 mots, 0 rejet. Oliver Stone. Elvira Hancock : « Lesson number two: Don't get high on your own supply. » La page lui donne la réplique ; Frank Lopez la répète ensuite. Tony Montana : « SAY HELLO TO MY LITTLE FRIEND! » et « So say good night to the bad guy! » Non repris, trop long pour le reste : « All I have in this world is my balls and my word… » (20 mots). Traductions de travail. `verify` : 3 183. Tests : 18, OK. Prochain lot : 795.

Lot 795 : *Election*, 2 citations, 25 mots, 0 rejet. Alexander Payne et Jim Taylor, d'après Tom Perrotta. Tracy Flick : « You see, you can't interfere with destiny. That's why it's destiny. » et « It's like my mom says, "The weak are always trying to sabotage the strong." » Non reprise, plafond plein : Tammy, « Who cares about this stupid election? » *Le Goût des autres* et *Notting Hill* n'ont pas répondu (429). Traductions de travail. `verify` : 3 185. Tests : 18, OK. Prochain lot : 796.

Lot 796 : *Love Actually*, 2 citations, 24 mots, 0 rejet. Richard Curtis. David : « Whenever I get gloomy with the state of the world, I think about the arrivals gate at Heathrow Airport. » À l'écran : « love actually is all around. » Les cartons « to me, you are perfect » ne sont pas sur la page. Traductions de travail. `verify` : 3 187. Prochain lot : 797.

Lot 797 : *Dead Poets Society*, 2 citations, 25 mots, 0 rejet. Tom Schulman. John Keating : « I stand upon my desk to remind myself that we must constantly look at things in a different way. » et « Why do I stand up here? » Déjà à l'index officiel, donc non repris : « carpe diem, seize the day boys, make your lives extraordinary » (`dead-poets-carpe`). La page écrit « day boys », sans virgule. Traductions de travail. `verify` : 3 189. Tests : 18, OK. Prochain lot : 798.

Lot 798 : *Fallout 3*, jeu, 2 citations, 21 mots, 0 rejet. James : « What about you? What kind of person are you going to be? » et « Water, clean and free, for everyone in the Wasteland! » La page crédite Bethesda, pas un scénariste. « War never changes » n'y est pas. Traductions de travail, pas une VF. `verify` : 3 191. Prochain lot : 799.

Lot 799 : *La La Land*, 3 citations, 20 mots, 0 rejet. Damien Chazelle. Carton : « Here's to the fools who dream. » Sebastian : « That's L.A. They worship everything and they value nothing. » Mia : « I'm always gonna love you. » Le carton est aussi un chant ; le couplet coupé par des balises n'est pas repris. Traductions de travail. `verify` : 3 194. Tests : 18, OK. Prochain lot : 800.

Lot 800 : *Le Petit Prince*, livre, 2 citations, 17 mots, 0 rejet. Antoine de Saint-Exupéry, 1943. Déjà en français, pas de traduction. Le petit prince : « S'il vous plaît... dessine-moi un mouton. » Sans locuteur sur la page : « Tu deviens responsable pour toujours de ce que tu as apprivoisé. » Déjà à l'index officiel : « On ne voit bien qu'avec le cœur » et « L'essentiel est invisible pour les yeux » (`saint-exupery-essentiel`). *Hamlet* n'a pas répondu, *Mad Men* et *Cyrano* sont des résumés vides, *Maus* est absent. `verify` : 3 196. Tests : 18, OK. Prochain lot : 801.

Lot 801 : *Watchmen*, bande dessinée, 3 citations, 19 mots, 0 rejet. Alan Moore, dessins de Dave Gibbons, 1986-87. Adrian Veidt : « I did it thirty-five minutes ago. » Rorschach : « No. Not even in the face of Armageddon. » Ozymandias : « We can save this world. » « Never compromise » est en italique, non repris. La phrase de Doctor Manhattan sur la vie (12 mots) ne tenait plus. *The Sopranos* n'a pas répondu. Traductions de travail. `verify` : 3 199. Tests : 18, OK. Prochain lot : 802.

Lot 802 : *Good Will Hunting*, 4 citations, 23 mots, 0 rejet. Ben Affleck et Matt Damon. Morgan O’Mally : « My boy's wicked smart. » Sean : « Do you have a soul mate? » Will : « Why shouldn't I work for the N.S.A.? » et « I gotta see about a girl. » Cette dernière est rapportée par Chuckie. Déjà à l'index : « It's not your fault. » (`will-hunting-pas-ta-faute`). Sur *Iron Man*, « I am Iron Man. » n'apparaît que dans la bouche de Fury, non repris. *No Country for Old Men* n'a pas de répliques. Traductions de travail. `verify` : 3 203. Tests : 18, OK. Prochain lot : 803.

Lot 803 : *Black Panther*, 3 citations, 25 mots, 0 rejet. Ryan Coogler et Joe Robert Cole. T'Challa : « We let the fear of our discovery stop us from doing what is right. No more! » et « I AM YOUR KING NOW! » Carton : « Long live the king. » « Wakanda Forever » est coupé par des liens. « Just bury me in the ocean » aussi. « ALL OF YOU WERE WRONG! » ne tenait plus. Traductions de travail. `verify` : 3 206. Tests : 18, OK. Prochain lot : 804.

Lot 804 : *Kick-Ass*, 3 citations, 25 mots, 0 rejet. Matthew Vaughn et Jane Goldman. Carton : « With no power comes no responsibility. » Dave : « How come nobody's ever tried to be a superhero? » Hit-Girl : « Okay, you cunts, let's see what you can do now. » Traductions de travail. `verify` : 3 209. Prochain lot : 805.

Lot 805 : *Inside*, Bo Burnham, 3 citations, 23 mots, 0 rejet. Légende : « Could I interest you in everything, all of the time? » La page ne nomme pas la chanson. « Fuck you, and goodbye, and let's keep going. » et « I'm just talking to myself. » *The Twilight Zone* n'a pas répondu. Traductions de travail. `verify` : 3 212. Tests : 18, OK. Prochain lot : 806.

Lot 806 : *Good Omens*, roman, 2 citations, 23 mots, 0 rejet. Neil Gaiman et Terry Pratchett, 1990. Crowley, en parenthèse : « An Angel who did not so much Fall as Saunter Vaguely Downwards ». Dit à l'ange : « A demon can get into real trouble, doing the right thing. » La prophétie d'Agnes (14 mots) ne tenait plus. *The Sopranos* est un résumé vide. *Twin Peaks* n'a pas répondu. Traductions de travail. `verify` : 3 214. Tests : 18, OK. Prochain lot : 807.

Lot 807 : *12 Angry Men*, 2 citations, 24 mots, 0 rejet. Thème : le préjugé et le courage d'être seul. Reginald Rose. Juré n°8 : « It’s very hard to keep personal prejudice out of a thing like this. » Juré n°9 : « It's not easy to stand alone against the ridicule of others. » Traductions de travail. `verify` : 3 216. Prochain lot : 808.

Lot 808 : *The Exorcist*, 3 citations, 19 mots, 0 rejet. Thème : la foi contre la possession. William Peter Blatty. Père Merrin : « THE POWER OF CHRIST COMPELS YOU! » et « I cast you out, unclean spirit! » Regan, voix possédée : « What an excellent day for an exorcism. » *Le Goût des autres* est absent sous ce titre. Traductions de travail. `verify` : 3 219. Tests : 18, OK. Prochain lot : 809.

Lot 809 : *Almost Famous*, 3 citations, 25 mots, 0 rejet. Thème : le rock et le journalisme. Cameron Crowe, 2000. Lester Bangs : « The only true currency in this bankrupt world is what we share with someone else when we're uncool. » et « Be honest, and unmerciful. » Elaine Miller : « Don't take drugs! » Traductions de travail. `verify` : 3 222. Prochain lot : 810.

Lot 810 : *Oppenheimer*, 3 citations, 25 mots, 0 rejet. Thème : la science devenue pouvoir. Christopher Nolan. Répliques du film, pas des paroles historiques. Leo Szilard : « History will judge us, Robert. » Kitty : « The truly vindictive are as patient as saints. » Edward Teller : « You’re a politician now, Robert. You left physics behind many years ago. » « I am become Death » n'est pas sur la page. *The Menu*, *Les Tuche* et *Unforgiven* sont absents sous ces titres. Traductions de travail. `verify` : 3 225. Tests : 18, OK. Prochain lot : 811.

Lot 811 : *Hamlet*, pièce, 3 citations, 24 mots, 0 rejet. William Shakespeare. Hamlet : « To be, or not to be, — that is the question. » et « Frailty, thy name is woman! » Marcellus : « Something is rotten in the state of Denmark. » Traductions de travail, pas une traduction littéraire nommée. `verify` : 3 228. Prochain lot : 812.

Lot 812 : *L'Étranger*, roman, 2 citations, 23 mots, 0 rejet. Albert Camus, 1942. Déjà en français. Incipit : « Aujourd'hui, maman est morte. Ou peut-être hier, je ne sais pas. » « Du moment qu'on meurt, comment et quand, cela n'importe pas, c'était évident. » La phrase sur la vie qui ne vaut pas la peine (15 mots) ne tenait plus. Témoins pris dans la section du roman, sur la page Albert Camus. Locuteur non nommé. *Hades* est absent. `verify` : 3 230. Tests : 18, OK. Prochain lot : 813.










































