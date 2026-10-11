import json,sys,subprocess,html,re,urllib.parse
D=json.load(open("dahl/dahl.json"))
for sec in sys.argv[1:]:
    t="Пословицы русского народа (Даль)/"+sec
    j=json.loads(subprocess.run(["curl","-sG","-A","GrokBot-research","https://ru.wikisource.org/w/api.php","--data-urlencode","action=parse","--data-urlencode","page="+t,"--data-urlencode","prop=text|revid","--data-urlencode","format=json"],capture_output=True).stdout)
    p=j["parse"]; raw=re.sub(r"<[^>]+>"," ",p["text"]["*"]); txt=" ".join(html.unescape(raw).split())
    D[sec]={"revid":str(p["revid"]),"text":txt}
    open(f"dahl/{sec}.txt","w").write(txt)
json.dump(D,open("dahl/dahl.json","w"),ensure_ascii=False)
