import json,sys,urllib.request,urllib.parse,re,html,time
UA={"User-Agent":"GrokBot-research/1.0 (paulhug collecte)"}
def api(host,params):
    u=f"https://{host}/w/api.php?"+urllib.parse.urlencode(dict(params,format="json"))
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(10*(i+1)); continue
            raise
def wq_lines(lang,title):
    d=api(f"{lang}.wikiquote.org",dict(action="parse",page=title,prop="text",redirects=1))["parse"]["text"]["*"]
    t=html.unescape(re.sub(r"<[^>]+>","\n",d))
    L=[]
    for l in t.split("\n"):
        l=l.strip()
        if re.match(r"^(Disputed|Misattributed|Attribuées|Attribué|Citations sur|Quotes about|Zugeschrieben|Über )",l): break
        if 25<len(l)<170 and not re.search(r"\d{4}|ISBN|p\.\s?\d|éd\.|ed\.|Chapter|chap",l): L.append(l)
    return L
out=[]
for line in sys.stdin:
    wl,wst,title=line.rstrip("\n").split("|")
    try: L=wq_lines(wl,title)
    except Exception as e: print("ERR",title,e); continue
    for l in L[:60]:
        key=" ".join(l.split()[:9])
        if len(key.split())<5: continue
        time.sleep(0.4)
        try: r=api(f"{wst}.wikisource.org",dict(action="query",list="search",srsearch=f'"{key}"',srlimit=3))["query"]["search"]
        except Exception as e: continue
        if r: out.append(dict(author=title,lang=wst,quote=l,ws=[x["title"] for x in r])); print(title,"|",l[:80],"=>",r[0]["title"][:60],flush=True)
json.dump(out,open(sys.argv[1],"w"),ensure_ascii=False,indent=0)
