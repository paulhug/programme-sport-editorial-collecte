exec(open("l9026.py").read().split("\nSA_=")[0])
exec(open("l9021a.py").read().split("\nITEMS=[")[0])
TK="2018/tokarczuk/104870-lecture-polish"
ITEMS=[
NL(TK,"Olga Tokarczuk",2018,"Ten, kto ma i snuje opowieść – rządzi.","pl","Celui qui possède et file le récit gouverne.",["SOLEMN"],ctx="Conférence « Czuły narrator » (Le narrateur tendre), prononcée le 7 décembre 2019 pour le prix 2018."),
NL(TK,"Olga Tokarczuk",2018,"Jeżeli się do kogoś tęskni, to on już jest.","pl","Si l’on se languit de quelqu’un, c’est qu’il existe déjà.",["TENDER"],ctx="Réponse de sa mère, rapportée au début de la conférence."),
NL("2005/pinter/lecture","Harold Pinter",2005,"Truth in drama is forever elusive.","en","En théâtre, la vérité est toujours insaisissable.",["REFLECTIVE"],ctx="Conférence « Art, Truth & Politics » (enregistrée en vidéo)."),
NL("2005/pinter/lecture","Harold Pinter",2005,"So as a writer I stand by them but as a citizen I cannot.","en","Ainsi, en tant qu’écrivain je les maintiens, mais en tant que citoyen je ne le peux pas.",["SOLEMN"],ctx="À propos de ses affirmations de 1958 sur le vrai et le faux."),
NL("2005/pinter/lecture","Harold Pinter",2005,"You’re a dog cook.","en","Tu es un cuisinier pour chiens.",["FUNNY","CYNICAL"],ctx="Réplique de Lenny à Max dans « The Homecoming », citée par Pinter."),
NL("1993/morrison/lecture","Toni Morrison",1993,"It is in your hands.","en","C’est entre vos mains.",["SOLEMN"],ctx="Réponse de la vieille femme aveugle à propos de l’oiseau, fable de la conférence."),
NL("1993/morrison/lecture","Toni Morrison",1993,"Among her people she is both the law and its transgression.","en","Parmi les siens, elle est à la fois la loi et sa transgression.",["REFLECTIVE"]),
NL("2007/lessing/lecture","Doris Lessing",2007,"They taught us to read but we have no books.","en","Ils nous ont appris à lire, mais nous n’avons pas de livres.",["DARK"],ctx="Parole d’un habitant du nord-ouest du Zimbabwe, rapportée dans « On not winning the Nobel Prize »."),
NL("2007/lessing/lecture","Doris Lessing",2007,"People have to eat.","en","Les gens doivent manger.",["WRY"],ctx="À propos d’une forêt rasée au Zimbabwe."),
NL("2021/gurnah/lecture","Abdulrazak Gurnah",2021,"Writing has always been a pleasure.","en","Écrire a toujours été un plaisir.",["TENDER"],ctx="Première phrase de la conférence « Writing »."),
]
for s,ps in [("Горе — Беда",[("Живем — покашливаем, ходим — похрамываем.","On vit en toussotant, on marche en boitillant.",["WRY"]),("Что день, то радость, а слез не убывает.","Chaque jour une joie, et les larmes ne diminuent pas.",["IRONIC"]),("Носи платье, не складывай; терпи горе, не сказывай!","Porte l’habit sans le ranger ; endure le chagrin sans le raconter !",["SOLEMN"])]),
 ("Причуда",[("И кафтан греет, когда шубы нет.","Même le caftan tient chaud quand on n’a pas de pelisse.",["WRY"]),("Зима не лето: живем и это","L’hiver n’est pas l’été : on vit aussi de cela",["WRY"]),("По которой воде плыть, ту воду и пить.","L’eau sur laquelle on navigue, c’est celle qu’on boit.",["REFLECTIVE"])]),
 ("Осторожность",[("Сказал бы словечко, да волк недалечко.","Je dirais bien un petit mot, mais le loup n’est pas loin.",["WRY"]),("Лес видит, а поле слышит.","La forêt voit et le champ entend.",["DARK"]),("Цыплят по осени считают.","On compte les poussins à l’automne.",["WRY"]),("Не верь чужим речам, верь своим очам!","Ne crois pas les paroles d’autrui, crois tes yeux !",["REFLECTIVE"])]),
 ("Человек",[("Бог — что захочет, человек — что сможет.","Dieu fait ce qu’il veut, l’homme ce qu’il peut.",["REFLECTIVE"]),("Все мы по пояс люди","Nous sommes tous des hommes jusqu’à la ceinture",["CYNICAL","FUNNY"]),("Трижды человек дивен бывает: родится, женится, умирает.","Trois fois l’homme est admirable : quand il naît, se marie et meurt.",["IRONIC"])]),
 ("Пища",[("Хлеб всему голова.","Le pain est la tête de tout.",["REFLECTIVE"]),("За обедом соловей, а после обеда воробей.","À table, un rossignol ; après le repas, un moineau.",["FUNNY"]),("На троих приспело, а четвертый сыт.","Il y en avait assez pour trois, et le quatrième est rassasié.",["ABSURD"])])]:
    for q,fr,t in ps: ITEMS.append(R(s,q,fr,t))
