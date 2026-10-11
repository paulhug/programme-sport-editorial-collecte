import re,sys,subprocess
def dialog(pdf):
    t=subprocess.run(["pdftotext",pdf,"-"],capture_output=True,text=True).stdout
    L=[l.strip() for l in t.split("\n")]; out=[]; i=0
    while i<len(L):
        s=L[i]
        if re.fullmatch(r"[A-ZÀ-ÜŒ][A-ZÀ-ÜŒ .’'\-]{1,30}(\s*\((?:[A-Za-zÀ-ü .’'\-]+)\))?",s) and not re.match(r"^(INT|EXT|CUT|FADE|FIN|SUITE|CONTINUED)",s):
            sp=re.sub(r"\s*\(.*\)","",s); j=i+1; buf=[]
            while j<len(L) and L[j] and not re.fullmatch(r"[A-ZÀ-ÜŒ][A-ZÀ-ÜŒ .’'\-]{1,30}(\s*\(.*\))?",L[j]): buf.append(L[j]); j+=1
            txt=re.sub(r"\([^)]*\)"," "," ".join(buf)); txt=" ".join(txt.split())
            if txt: out.append((sp,txt))
            i=j
        else: i+=1
    return out
FR=set("le la les je tu il elle nous vous est pas que qui une des du de et ce ça mais pour avec".split())
if __name__=="__main__":
    lang=sys.argv[2] if len(sys.argv)>2 else "any"
    for sp,txt in dialog(sys.argv[1]):
        for sent in re.split(r"(?<=[.!?…])\s+",txt):
            w=sent.split()
            if not 4<=len(w)<=16: continue
            if lang=="fr" and sum(x.lower() in FR for x in w)<2: continue
            print(f"{sp:12s}| {sent}")
