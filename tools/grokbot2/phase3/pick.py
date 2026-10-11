import re,sys,glob,random
pat=sys.argv[1]; kw=sys.argv[2]; n=int(sys.argv[3]); mx=int(sys.argv[4]) if len(sys.argv)>4 else 20
for f in sorted(glob.glob(pat)):
    T,body=open(f).read().split("\n",1); t=" ".join(body.split())
    ss=re.split(r"(?<=[.!?;])\s+",t)
    c=[s for s in ss if 6<=len(s.split())<=mx and re.search(kw,s,re.I) and not re.search(r"[\[\]{}<>]|wt\"|http",s)]
    print("==",T.split("/")[-1],len(c)); [print("   ",s[:220]) for s in c[:n]]
