# extraction des répliques « NOM: » (scénarios BBC au format deux-points / post-production)
import re,sys
SP=re.compile(r"^\s*(?:\d\d:\d\d:\d\d\s+)?([A-Z][A-Z .'’\-]{1,25}):\s*(.*)$")
def lines(name):
    L=[l.rstrip() for l in open(f"bbc/{name}.txt",errors="ignore")]
    out=[];i=0
    while i<len(L):
        m=SP.match(L[i])
        if m:
            sp=m.group(1).strip(); buf=[m.group(2).strip()] if m.group(2).strip() else []; j=i+1
            while j<len(L) and L[j].strip() and not SP.match(L[j]) and not re.match(r"^\s*[A-Z][A-Z ,.'’\-]{8,}$",L[j]) and "SCRIPT" not in L[j]:
                buf.append(L[j].strip()); j+=1
            d=re.sub(r"\([^)]*\)","",re.sub(r"\s+"," "," ".join(buf))).strip()
            out.append((sp,d)); i=j
        else: i+=1
    return out
if __name__=="__main__":
    mx=int(sys.argv[1])
    for n in sys.argv[2:]:
        o=[x for x in lines(n) if 5<=len(x[1].split())<=mx]
        print("=====",n,len(o)); [print(f"  {a}: {b}") for a,b in o]
