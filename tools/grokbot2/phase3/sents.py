import sys,re
for f in sys.argv[2:]:
    t=open(f).read().split("\n",1)[1]; t=" ".join(t.split())
    ss=re.split(r"(?<=[.!?;])\s+",t); out=[s for s in ss if 6<=len(s.split())<=int(sys.argv[1])]
    print("=="+f[4:60]); [print("  ",s) for s in out[:25]]
