import json
exec(open("lot9005.py").read().split("P={}")[0])
src=json.load(open("lot9005.json"))["pages"]
P={}
def keep(page,quotes):
    m=dict(src[page]); m["quotes"]=quotes; P[page]=m
keep("en__The Seventh Seal",[q("My body is afraid, but I am not.","Antonius Block","Mon corps a peur, mais pas moi.",["DEFIANT"],"Réponse à la Mort au début du film.")])
keep("en__Gravity Falls",[q("The county jail was so cold.","Mabel","La prison du comté était si froide.",["ABSURD","FUNNY"],"Souvenir de la dernière « journée en famille » avec Grunkle Stan.")])
keep("en__Avatar: The Last Airbender (season 2)",[q("Never mind. It's too crazy.","Katara","Laisse tomber. C’est trop fou.",["FUNNY"])])
keep("en__Nikolai Gogol",[q("Spain has a king; he has been found, and I am he.","Poprichtchine (diariste)","L’Espagne a un roi ; on l’a trouvé, et c’est moi.",["ABSURD"],"Entrée datée « The year 2000: April 43rd ».",unc=["Traduction anglaise de Claud Field (1916)."])])
json.dump({"pages":P},open("lot9006.json","w"),ensure_ascii=False)
