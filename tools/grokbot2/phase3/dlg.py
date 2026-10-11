import re,sys,glob
def parse(f):
    L=open(f,errors="ignore").read().replace("\f","\n").split("\n"); out=[];cur=None;buf=[]
    for l in L:
        s=l.strip()
        if re.fullmatch(r"[A-Z][A-Z .'’\-]{1,25}( \((?:CONT'D|V\.O\.|O\.S\.|CONT’D|cont'd)\))?",s) and len(l)-len(l.lstrip())>=10:
            if cur and buf: out.append((cur," ".join(buf)))
            cur=re.sub(r"\s*\(.*\)","",s); buf=[]
        elif not s:
            if cur and buf: out.append((cur," ".join(buf)))
            cur=None if not buf else None; buf=[] if True else buf
        elif cur and not s.startswith("("): buf.append(s)
    return [(c,re.sub(r"\s+"," ",d)) for c,d in out]
if __name__=="__main__":
    for f in sys.argv[1:]:
        D=parse(f); S=[(c,d) for c,d in D if 5<=len(d.split())<=16 and not re.search(r"\d",d)]
        S=sorted(S,key=lambda x:(-(("?" in x[1])+("!" in x[1])+sum(w in x[1].lower() for w in (" never "," always "," life"," love"," god"," world"," idea"))),len(x[1])))
        print("##",f[:60],len(D)); [print("   ",c,"|",d) for c,d in S[:7]]
