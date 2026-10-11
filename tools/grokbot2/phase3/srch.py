import sys,json,urllib.parse,subprocess
lang=sys.argv[1]
for q in sys.argv[2:]:
    u=f"https://{lang}.wikisource.org/w/api.php?action=query&list=search&format=json&srlimit=5&srsearch="+urllib.parse.quote(q)
    j=json.loads(subprocess.run(["curl","-s","-A","GrokBot-research/1.0",u],capture_output=True).stdout)
    print(q,"=>",[x["title"] for x in j["query"]["search"]])
