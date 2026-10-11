exec(open("l9045.py").read().split("\nITEMS=[")[0])
COM=("SERIE","HUMOUR")
MB="Men Behaving Badly (série 6, épisode 1, « Stag Night »)"; IN="Inside No. 9 (série 3, épisode 2, « The Bill »)"; SG="Still Game (série 7, épisode 1, « Gadgets »)"
DR=["Document publié : 2e version de travail du scénario (7 mai 1997) ; le texte diffusé peut différer."]
ITEMS=[
B("men-behaving-badly-s6","Or would buying a dog make the same point in a slightly more fun way?","Gary",MB,1997,"Ou est-ce qu’acheter un chien ne marquerait pas le coup d’une façon un peu plus amusante ?",["FUNNY","CYNICAL"],"Simon Nye",cats=COM,xunc=DR,ctx="Dorothy vient de proposer le mariage."),
B("men-behaving-badly-s6","Well, that’s my life in ruins.","Sally-Anne",MB,1997,"Eh bien, voilà ma vie en ruine.",["IRONIC","FUNNY"],"Simon Nye",cats=COM,xunc=DR,ctx="Gary annonce qu’il se marie dans quelques jours."),
B("inside-no9-s3","Divorced. Best three quarters of a million pounds I ever spent.","Craig",IN,2017,"Divorcé. Les trois quarts de million de livres les mieux dépensés de ma vie.",["CYNICAL","FUNNY"],"Steve Pemberton et Reece Shearsmith",cats=COM),
B("inside-no9-s3","There are, like fine wines.","Malcolm",IN,2017,"Si, il y en a, comme les grands vins.",["ABSURD","FUNNY"],"Steve Pemberton et Reece Shearsmith",cats=COM,ctx="À propos des « différentes sortes de pisse » sur les bonbons à la menthe des restaurants."),
B("still-game-s7","I’m roasting! I’m sweatin’ like Pavarotti’s pallbearers.","Eric",SG,2016,"Je cuis ! Je transpire comme les porteurs du cercueil de Pavarotti.",["DARK","FUNNY"],"Ford Kiernan et Greg Hemphill",cats=COM,xunc=["Scénario de tournage daté du 27/06/2016 ; dialecte écossais reproduit tel quel ; épisode diffusé en 2017."]),
B("still-game-s7","Like yer starting a rockery. A one rock rockery. A shitey rockery.","Jack",SG,2016,"Comme si tu commençais une rocaille. Une rocaille à un caillou. Une rocaille de merde.",["ABSURD","FUNNY"],"Ford Kiernan et Greg Hemphill",cats=COM,xunc=["Scénario de tournage daté du 27/06/2016 ; dialecte écossais reproduit tel quel ; épisode diffusé en 2017."]),
]
