import re,sys,random
for name in sys.argv[2:]:
    L=[l.strip() for l in open(f"bbc/{name}.txt",errors="ignore")]
    out=[];i=0
    while i<len(L):
        m=re.match(r"^([A-Z][A-Z .'\-]{1,25})(\s*\(.*\))?$",L[i])
        if m and not re.match(r"^(INT|EXT|CUT|FADE|THE END|CONTINUED|SCENE)",L[i]):
            sp=m.group(1).strip(); j=i+1; buf=[]
            while j<len(L) and L[j] and not re.match(r"^[A-Z][A-Z .'\-]{1,25}(\s*\(.*\))?$",L[j]):
                if not L[j].startswith("("): buf.append(L[j])
                j+=1
            d=" ".join(buf)
            if 5<=len(d.split())<=int(sys.argv[1]) : out.append((sp,d))
            i=j
        else: i+=1
    random.seed(1); s=out if len(out)<=40 else random.sample(out,40)
    print("=====",name,len(out)); [print(f"  {a}: {b}") for a,b in s]
