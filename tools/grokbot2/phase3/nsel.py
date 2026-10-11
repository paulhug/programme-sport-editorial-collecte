import json,re,sys
D=json.load(open(sys.argv[1]))
for u,t in D.items():
    i=t.find("Your Majest"); t=t[i:] if i>=0 else t
    S=[s for s in re.split(r"(?<=[.!?])\s+",t) if 7<=len(s.split())<=20 and not re.search(r"\d|Majest|Royal Highness|thank|Thank|honou?r|grateful|Ladies|Prize|Academy|Stockholm|Sweden|Foundation|banquet",s)]
    S=sorted(S,key=lambda s:(-sum(w in s.lower() for w in ("science","truth","knowledge","nature","human","world","we ","curious","ignoran","market","econom","chemist","molecul","peace","freedom")),len(s)))[:3]
    if S: print("##",u.split("prizes/")[1]); [print("   -",s) for s in S]
