import re,subprocess,html,json,sys
def get(u): return subprocess.run(["curl","-sL","-A","Mozilla/5.0","--max-time","40",u],capture_output=True).stdout.decode("utf-8","ignore")
L={"1998/saramago":["portug","1998/saramago/25345"],"2010/vargas_llosa":["discurso"],"2014/modiano":["conference-nobel"],"2022/ernaux":["french"],"1982/marquez":["spanish"],"2006/pamuk":["konusmasi"],
 "2008/le_clezio":["conference","francais","french"],"1996/szymborska":["polish","wyklad","odczyt"],"2002/kertesz":["hungarian","eloadas","nobel-eloadas"],"2009/muller":["german","vorlesung","nobelvorlesung"],
 "2019/handke":["german","vorlesung","nobelvorlesung"],"2004/jelinek":["german","vorlesung","nobelvorlesung"],"1999/grass":["german","vorlesung","nobelvorlesung"],"1997/fo":["italian","lezione","discorso"],
 "1990/paz":["spanish","conferencia","discurso"],"1987/brodsky":["russian","lekcija","lekciya","nobelevskaya"],"2019/tokarczuk":["polish","wyklad"],"2012/yan":["chinese"],"2000/gao":["chinese"],"2017/ishiguro":[],"2016/dylan":[]}
out={}
for k,keys in L.items():
    h=get(f"https://www.nobelprize.org/prizes/literature/{k}/lecture/")
    links=sorted(set(re.findall(rf'https://www.nobelprize.org/prizes/literature/{k}/[0-9]+-[a-z0-9\-]+/',h)))
    pick=[l for l in links if any(x in l for x in keys)]
    print(k,"links:",[l.split("/")[-2] for l in links],"pick:",pick[:1])
    if not pick: continue
    p=get(pick[0]); p=re.sub(r"<(script|style)[^>]*>.*?</\1>"," ",p,flags=re.S)
    m=re.search(r'<article.*?</article>',p,flags=re.S); body=m.group(0) if m else p
    t=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",body)).split()); out[pick[0]]=t; print("   len",len(t))
json.dump(out,open("lect.json","w"),ensure_ascii=False)
