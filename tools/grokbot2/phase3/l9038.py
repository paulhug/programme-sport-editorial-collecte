exec(open("wsh.py").read())
for _f in ("l9032.py","l9034.py","l9035.py","l9036.py"): exec(open(_f).read().split("\nITEMS=[")[0].replace('exec(open("wsh.py").read())',''))
ITEMS=[
SE("VIII","ignoranti quem portum petat nullus suus ventus est.","Pour qui ignore vers quel port il se dirige, aucun vent n’est favorable.",["REFLECTIVE"]),
SE("VIII","non enim vivere bonum est, sed bene vivere.","Car ce n’est pas vivre qui est un bien, mais bien vivre.",["REFLECTIVE"]),
SE("IX","Tamdiu discendum est quamdiu nescias; si proverbio credimus, quamdiu vivas.","Il faut apprendre tant qu’on ignore ; à en croire le proverbe, tant qu’on vit.",["REFLECTIVE","WRY"]),
SE("IX","Quomodo fabula, sic vita: non quam diu, sed quam bene acta sit, refert.","Il en est de la vie comme d’une pièce : ce qui compte, ce n’est pas sa durée, mais la qualité du jeu.",["REFLECTIVE"]),
SE("X","Ingratus est qui beneficium reddit sine usura","Est ingrat celui qui rend un bienfait sans intérêts",["IRONIC","WRY"]),
MR("III","Versiculos in me narratur scribere Cinna. Non scribit, cuius carmina nemo legit.","On raconte que Cinna écrit des petits vers contre moi. Il n’écrit pas, celui dont personne ne lit les poèmes.",["CYNICAL","FUNNY"]),
MR("III","Callidus inposuit nuper mihi copo Ravennae: Cum peterem mixtum, vendidit ille merum.","Un aubergiste rusé de Ravenne m’a récemment roulé : je demandais du vin coupé, il m’a vendu du vin pur.",["FUNNY","IRONIC"],ctx="À Ravenne, l’eau était réputée plus rare que le vin."),
MR("IV","Non possunt nostros multae, Faustine, liturae Emendare iocos: una litura potest.","Beaucoup de ratures, Faustinus, ne peuvent corriger mes plaisanteries : une seule rature le peut.",["WRY","FUNNY"]),
MA("III","gli uomini si debbono o vezzeggiare o spegnere","les hommes doivent être ou caressés ou anéantis",["CYNICAL","DARK"]),
MA("VI","tutti li Profeti armati vinsono, e li disarmati rovinarono","tous les prophètes armés ont vaincu, et les désarmés ont échoué",["CYNICAL"]),
MA("XXIII","Come si debbino fuggire gli adulatori.","Comment on doit fuir les flatteurs.",["WRY"]),
CA(3,"se cacha du mieux qu’il put pendant cette boucherie héroïque.",["DARK","IRONIC"],ctx="Candide, « qui tremblait comme un philosophe », pendant la bataille entre Bulgares et Abares."),
CA(22,"j’étais fort pauvre : aussi n’eus-je ni amis, ni dévotes, ni médecins, et je guéris.",["CYNICAL","FUNNY"],ctx="Martin se souvient de sa maladie à Paris.",who="Martin"),
]
