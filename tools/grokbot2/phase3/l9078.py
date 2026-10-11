exec(open("l9071.py").read().split("\nITEMS=")[0])
FE=SP("frenchexit"); TS=SP("theson"); DD=SP("daddio")
WE="Patrick deWitt (d’après son roman « French Exit »)"; WS_="Florian Zeller et Christopher Hampton (d’après la pièce « Le Fils » de Florian Zeller)"; WD="Christy Hall"
ITEMS=[
F(FE,S_,"French Exit",2020,"Frances Price","We’re vacationists. I want to see the Eiffel Tower, then die.","en","Nous sommes vacancières. Je veux voir la tour Eiffel, et puis mourir.",["DARK","IRONIC"],writers=WE,ctx="Au douanier français, qui lui demande le motif de son séjour."),
F(FE,S_,"French Exit",2020,"Frances Price","Did you drink to the brink of sound reasoning?","en","Avez-vous bu jusqu’au bord du bon sens ?",["WRY","FUNNY"],writers=WE),
F(TS,S_,"The Son",2022,"Anthony","I’ve never been fitter!","en","Je ne me suis jamais aussi bien porté !",["IRONIC"],writers=WS_,ctx="Le père de Peter, démentant les rumeurs sur sa santé."),
F(TS,S_,"The Son",2022,"Anthony","Is this why you came to see me? To tell me what a good dad you are?","en","C’est pour ça que tu es venu me voir ? Pour me dire quel bon père tu es ?",["CYNICAL","DARK"],writers=WS_),
F(DD,S_,"Daddio",2023,"Clark","I honest-to-god would have never guessed Oklahoma.","en","Franchement, jamais j’aurais deviné l’Oklahoma.",["WRY"],writers=WD,ctx="Le chauffeur de taxi, à sa passagère."),
F(DD,S_,"Daddio",2023,"Clark","Ones and zeros mean... true or false?","en","Les uns et les zéros, ça veut dire... vrai ou faux ?",["PLAYFUL"],writers=WD,ctx="La passagère est programmeuse."),
F(DD,S_,"Daddio",2023,"Clark","Easy. Make it about your daddy.","en","Facile. Ramène tout à ton papa.",["CYNICAL","FUNNY"],writers=WD),
]
