exec(open("wsh.py").read())
KD=lambda b,q,fr,t,ctx="":WS("ar",f"كليلة ودمنة (الأميرية، 1937)/{b}",q,fr,t,"عبد الله بن المقفع (Ibn al-Muqaffaʿ)","كليلة ودمنة (Kalîla wa Dimna), éd. al-Amiriyya, Bûlâq, 1937",750,"livre",["LITTERATURE","PHILOSOPHIE","MONDE_ARABE"],
  "Texte du VIIIe siècle ; édition Bûlâq 1937 : texte ancien du domaine public.","transcription ar.wikisource de l’édition al-Amiriyya (Bûlâq, 1937), non relue : erreurs d’OCR visibles ailleurs sur la page ; passage retenu vérifié lisible",ctx=ctx,
  unc=["Transcription ar.wikisource non relue (OCR) ; voyelles du témoin reproduites telles quelles.","Attribution : Ibn al-Muqaffaʿ est le traducteur-adaptateur arabe (d’après le Pañcatantra via le pehlevi)."])
FA=lambda l,q,fr,t:WS("en",f"The Chemical History of a Candle/Lecture {l}",q,fr,t,"Michael Faraday",f"The Chemical History of a Candle (éd. W. Crookes, 1861), leçon {l}",1861,"conférence",["SCIENCES","CHIMIE","VULGARISATION"],
  "Faraday mort en 1867, édition 1861 : domaine public.","transcription en.wikisource de l’édition de 1861 (texte recueilli par W. Crookes) ; fac-similé non contrôlé",unc=["Conférences de Noël 1860 publiées d’après une transcription de W. Crookes : formulation éditée."])
ITEMS=[
KD("باب القرد والغيلم","إِنَّ الحكماء وَصَفُوا لِي قَلْبَ قِرْدٍ .","Les sages m’ont prescrit un cœur de singe.",["ABSURD","FUNNY"],ctx="Ruse de l’épouse de la tortue, qui feint d’être malade pour obtenir le cœur du singe."),
KD("باب السائح والصائغ","فَإِنَّهُ لَيْسَ شَيْءٌ أَقَلَّ شُكراً مِنَ الْإِنسَانِ .","Car il n’est rien de moins reconnaissant que l’homme.",["CYNICAL"]),
KD("باب السائح والصائغ","إِنَّ الْقُرُودَ لَا يَمْلِكُونَ شَيْئًا","Les singes ne possèdent rien",["FUNNY","WRY"]),
KD("باب الناسك والضيف","إِنَّهُ لَا يُعد حَكِيمًا مَنْ طَلَبَ مَا لَا يَجِدُ","N’est pas tenu pour sage celui qui cherche ce qu’il ne trouve pas",["REFLECTIVE"]),
KD("باب الناسك والضيف","إِنَّهُ يُعَدُّ جَاهِلًا مَنْ تَكَلَّفَ مِنَ الْأُمُورِ مَا لَا يُشَاكِلُهُ","Est tenu pour ignorant celui qui s’impose des choses qui ne lui conviennent pas",["WRY"]),
KD("باب الجرذ والسنور","إِنَّ قَوْلَكَ هَذَا لَشَبِيهُ بِالحَقِّ","Tes paroles ressemblent fort à la vérité",["IRONIC"],ctx="Le rat répond au chat qui lui promet son amitié."),
KD("باب الجرذ والسنور","وَإِنَّمَا الْعَقْلُ شَبِيه بِالْبَحْرِ الَّذِي لَا يُدْرَكُ غَوره .","L’intelligence ressemble à la mer dont on n’atteint pas le fond.",["REFLECTIVE"]),
KD("باب الناسك وابن عرس","فَهَذَا مَثَلُ مَنْ لَا يَتَثَبَّتُ فِي أَمْرِهِ","Telle est la fable de celui qui n’agit pas avec réflexion",["REFLECTIVE"]),
FA("IV","Now you will see the power.","Maintenant, vous allez voir la puissance.",["PLAYFUL"]),
FA("V","Hydrogen, you know, comes from the candle, and oxygen, you believe, comes from the air.","L’hydrogène, vous le savez, vient de la bougie, et l’oxygène, vous le croyez, vient de l’air.",["PLAYFUL","WRY"]),
]
