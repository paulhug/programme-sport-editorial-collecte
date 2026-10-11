import re,subprocess,sys,html,json
def get(u):
    r=subprocess.run(["curl","-sL","-A","Mozilla/5.0","--max-time","30",u],capture_output=True).stdout.decode("utf-8","ignore"); return r
out={}
cat=sys.argv[1]
for y in range(int(sys.argv[2]),int(sys.argv[3])):
    s=get(f"https://www.nobelprize.org/prizes/{cat}/{y}/summary/")
    links=sorted(set('https://www.nobelprize.org/prizes/%s/%d/%s/lecture/'%(cat,y,n) for n in re.findall(rf'prizes/{cat}/{y}/([a-z\-]+)/facts/',s)))
    for l in links:
        h=get(l); h=re.sub(r"<(script|style)[^>]*>.*?</\1>"," ",h,flags=re.S)
        m=re.search(r'<article.*?</article>',h,flags=re.S); body=m.group(0) if m else h
        t=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",body)).split())
        out[l]=t; print(y,l,len(t),flush=True)
json.dump(out,open(f"nobel/{cat}-lecture.json","w"),ensure_ascii=False)
