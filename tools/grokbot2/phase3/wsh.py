import urllib.parse,glob,re
def WS(lang,title,q,fr,tones,author,work,year,medium,cats,rights,level,ctx="",grade="A",kind="real_quote",unc=None,edition=""):
    f=[x for x in glob.glob("wsx/*.txt") if open(x).readline().split("\t")[0]==title][0]
    rev=open(f).readline().split("\t")[1].strip()
    u=f"https://{lang}.wikisource.org/w/index.php?title={urllib.parse.quote(title)}&oldid={rev}"
    return dict(url=u,stitle=f"{author}, « {title} »{edition} — {lang}.wikisource (révision {rev})",rev=f"oldid {rev}",rights=rights,prot=False,lang=lang,q=q,
      author=author,kind=kind,work=work,year=year,medium=medium,cats=cats,tones=tones,fr=fr if lang!="fr" else None,level=level,grade=grade,ctx=ctx,unc=list(unc or []))
