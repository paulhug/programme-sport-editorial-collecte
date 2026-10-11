import sys,re
f=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 40
L=open(f).read().split("\n")[2:]
out=[];stop=False
for i,l in enumerate(L):
    if re.match(r"^(Disputed|Misattributed|Attributed|Quotes about|About |Quotes about)",l): out.append("##STOP "+l); break
    if l.endswith("[edit]"): out.append("## "+l); continue
    if 25<len(l)<170 and "mw-parser" not in l: out.append(l)
print("\n".join(out[:n]))
