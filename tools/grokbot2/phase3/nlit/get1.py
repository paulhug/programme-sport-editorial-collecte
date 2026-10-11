import re,subprocess,html,sys
def get(u): return subprocess.run(["curl","-sL","-A","Mozilla/5.0","--max-time","40",u],capture_output=True).stdout.decode("utf-8","ignore")
p=get(sys.argv[1]); p=re.sub(r"<(script|style)[^>]*>.*?</\1>"," ",p,flags=re.S)
m=re.search(r'<article.*?</article>',p,flags=re.S); body=m.group(0) if m else p
print(" ".join(html.unescape(re.sub(r"<[^>]+>"," ",body)).split()))
