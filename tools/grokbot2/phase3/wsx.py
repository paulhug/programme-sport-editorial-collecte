import json,sys,urllib.parse,subprocess,re,html,os
def api(lang,title):
    u=f"https://{lang}.wikisource.org/w/api.php?action=query&prop=revisions&rvprop=ids&format=json&redirects=1&titles="+urllib.parse.quote(title)
    j=json.loads(subprocess.run(["curl","-s","-A","GrokBot-research/1.0","--max-time","30",u],capture_output=True).stdout)
    p=list(j["query"]["pages"].values())[0]; return p["title"],p["revisions"][0]["revid"]
if __name__=="__main__":
    lang=sys.argv[1]
    for t in sys.argv[2:]:
        try: T,r=api(lang,t)
        except Exception as e: print("ERR",t,e); continue
        u=f"https://{lang}.wikisource.org/w/index.php?title={urllib.parse.quote(T)}&oldid={r}"
        raw=subprocess.run(["curl","-sL","-A","GrokBot-research/1.0","--max-time","40",u],capture_output=True).stdout.decode("utf-8","ignore")
        m=re.search(r'id="mw-content-text".*',raw,re.S); raw=m.group(0) if m else raw
        raw=re.sub(r"<(script|style)[^>]*>.*?</\1>"," ",raw,flags=re.S)
        raw=re.sub(r"</(p|div|li|dd|h\d)>|<br\s*/?>","\n",raw)
        t=html.unescape(re.sub(r"<[^>]+>","",raw)); t="\n".join(" ".join(l.split()) for l in t.split("\n") if l.strip())
        import hashlib; fn="wsx/"+re.sub(r"\W+","_",lang+"_"+T)[:70]+"_"+hashlib.md5(T.encode()).hexdigest()[:6]+".txt"; os.makedirs("wsx",exist_ok=True); open(fn,"w").write(f"{T}\t{r}\n"+t)
        print(fn,r,len(t))
