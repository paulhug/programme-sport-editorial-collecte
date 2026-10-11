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
