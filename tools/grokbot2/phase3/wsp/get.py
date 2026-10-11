import json,subprocess,urllib.parse,re,html,sys,os
def parse(lang,title):
    u=f"https://{lang}.wikisource.org/w/api.php?action=parse&prop=text|revid&format=json&page="+urllib.parse.quote(title)
    d=json.loads(subprocess.run(["curl","-s","--max-time","40",u],capture_output=True).stdout or b"{}")
    if "parse" not in d: return None
    t=html.unescape(re.sub(r"<[^>]+>","\n",d["parse"]["text"]["*"]))
    return d["parse"]["revid"],t
def sub(lang,prefix):
    u=f"https://{lang}.wikisource.org/w/api.php?action=query&list=allpages&aplimit=200&format=json&apprefix="+urllib.parse.quote(prefix)
    return [p["title"] for p in json.loads(subprocess.run(["curl","-s","--max-time","40",u],capture_output=True).stdout)["query"]["allpages"]]
if __name__=="__main__":
    lang,title=sys.argv[1],sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 40
    r=parse(lang,title); 
    if not r: print("MISS"); sys.exit()
    rev,t=r; L=[" ".join(x.split()) for x in t.split("\n")]; L=[x for x in L if 3<=len(x.split())<=14]
    print(rev,len(L)); print(" ‖ ".join(L[:n]))
