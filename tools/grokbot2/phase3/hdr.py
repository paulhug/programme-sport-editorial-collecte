import re,glob,sys
v=sys.argv[1]; f=glob.glob(f"wsx/fr_Lettres_de_Madame_de_Sévigné_Édition_Monmerqué_Volume_{v}_*")[0]
t=" ".join(open(f).read().split())
for q in sys.argv[2:]:
    i=t.find(q)
    if i<0: print("NOTFOUND",q); continue
    hs=[m for m in re.finditer(r"(\d{3,4}\. ?[—-]? ?(DE |DE LA |DU |À )[^.]{0,120}\.)",t[:i])]
    print(q[:50],"||",hs[-1].group(1)[:110] if hs else "?")
