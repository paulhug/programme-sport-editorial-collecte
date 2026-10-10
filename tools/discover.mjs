// Execute in the tools-enabled JavaScript orchestrator, not a standalone Node process.
const bootRaw=await tools.exec_command({cmd:"python3 - <<'PY'\nfrom pathlib import Path\nimport json\nr=Path('/workspace/scratch/b3e769a9b80e/programme-sport-editorial-collecte');ds=[json.loads(p.read_text()) for p in sorted((r/'research/discovery').glob('*.json'))]\nclock=json.loads((r.parent/'collecte-session-clock.json').read_text())\nu=[s['url'] for s in json.loads((r/'sources/manifest.json').read_text())]+[s['url'] for s in json.loads((r/'sources/deferred.json').read_text())]+[s['url'] for d in ds for s in d['sources']]\nprint(json.dumps(dict(clock=clock,cycle=len(ds),opened=sum(len(d['sources']) for d in ds),fragments=sum(bool(s.get('quote')) for d in ds for s in d['sources']),seen_urls=u)))\nPY",max_output_tokens:20000});
const boot=JSON.parse(bootRaw.output),started=boot.clock.wall_start*1000,stop=started+4800000;
const topics=["Douglas Adams interview","Ursula Le Guin speech","Octavia Butler interview","James Baldwin interview","Nina Simone interview","Miriam Makeba interview","Fela Kuti interview","Leonard Cohen interview","Tom Waits interview","Patti Smith interview","Bjork interview","David Bowie interview","Freddie Mercury interview","Tina Turner interview","Françoise Hardy entretien","Jacques Brel entretien","Barbara entretien","Raymond Devos citation","Pierre Dac citation","Pierre Doris humour","Les Nuls répliques","OSS 117 répliques","Le dîner de cons répliques","Astérix Mission Cléopâtre répliques","Les Tontons flingueurs répliques","La Cité de la peur répliques","La Grande Vadrouille répliques","Blackadder quotes","Fawlty Towers quotes","Red Dwarf quotes","Derry Girls quotes","Fleabag quotes","Brooklyn Nine Nine quotes","Community quotes","The Simpsons quotes","Futurama quotes","Adventure Time quotes","Bojack Horseman quotes","Avatar The Last Airbender quotes","Batman animated quotes","Cowboy Bebop quotes","One Piece quotes","One Punch Man quotes","Fullmetal Alchemist quotes","Princess Mononoke quotes","Porco Rosso quotes","Spirited Away quotes","Shrek quotes","Kung Fu Panda quotes","Paddington quotes","The Iron Giant quotes","Chicken Run quotes","The Muppet Christmas Carol quotes","Monkey Island quotes","Grim Fandango quotes","Psychonauts quotes","Portal 2 quotes","Baldur's Gate 3 quotes","The Witcher 3 quotes","Mass Effect quotes","Fallout New Vegas quotes","Planescape Torment quotes","Night in the Woods quotes","Kentucky Route Zero quotes","Outer Wilds quotes","Celeste quotes","Hollow Knight quotes","Hades Zagreus quotes","Red Dead Redemption quotes","Metal Gear Solid quotes","Final Fantasy IX quotes","Earthbound quotes","Katamari Damacy quotes","Civilization Leonard Nimoy quotes","Sid Meier interview","Serena Williams interview","Venus Williams interview","Naomi Osaka interview","Simone Biles interview","Usain Bolt interview","Roger Federer interview","Rafael Nadal interview","Billie Jean King interview","Johan Cruyff quotes","George Best interview","Brian Clough interview","Bobby Robson quotes","Dennis Rodman interview","Charles Barkley interview","Shaquille O'Neal interview","Toni Morrison interview","Fernando Pessoa poem","Clarice Lispector entrevista","Jorge Luis Borges entrevista","Julio Cortazar entrevista","Gabriel Garcia Marquez entrevista","Mario Benedetti poema","Eduardo Galeano entrevista","Nicanor Parra poema","Anna Akhmatova poem","Rabindranath Tagore poem","Matsuo Basho haiku","Kobayashi Issa haiku","Yosa Buson haiku","Swahili proverb university","Turkish proverb university","Persian proverb university","Chinese proverb university","Japanese proverb university","Arabic proverb university","Irish proverb university","Māori whakatauki museum","Hawaiian olelo noeau museum","Amalia Rodrigues entrevista","Cesaria Evora interview","Gilberto Gil entrevista","Caetano Veloso entrevista","Chavela Vargas entrevista","Mercedes Sosa entrevista","Léo Ferré entretien","Georges Brassens entretien","Louis Armstrong interview","Ella Fitzgerald interview","Duke Ellington interview","Miles Davis interview","Richard Feynman interview","Carl Sagan interview","Jane Goodall interview","Marie Curie letters archive","Albert Einstein letter archive","Alan Turing letter archive","Grace Hopper interview","Margaret Hamilton interview"];
function canonical(u){try{return decodeURI(u).replace(/%3D/gi,"=").replace(/\/$/,"");}catch{return u;}}
const seen=new Set(boot.seen_urls.map(canonical));let cycle=boot.cycle,opened=boot.opened,fragments=boot.fragments,errors=0;
function sections(r){const t=(r.content||[]).filter(x=>x.type==="text").map(x=>x.text).join("\n");return t.split(/\n-{10,}\n/).map(s=>{const m=s.match(/(?:^|\n)([^\n]+) \((https?:\/\/[^\n]+)\)\s*\n【([^】]+)】/);return m?{title:m[1],url:m[2],ref:m[3],body:s}:null;}).filter(Boolean);}
function norm(s){return s.normalize("NFD").replace(/\p{M}/gu,"").toLowerCase();}
while(Date.now()<stop-10000){
 const roundStart=Date.now(),topic=topics[((cycle-boot.cycle)*37)%topics.length];
 const record={cycle:++cycle,query:topic,collected_at:new Date().toISOString(),status:"PENDING_ATTRIBUTION_REVIEW",requests:[],sources:[],limits:[]};
 try{
  const words=norm(topic).split(/\W+/).filter(w=>w.length>2&&!/^(the|interview|quotes|citation|entretien|entrevista|poem|poema|archive|letters|proverb|university|museum)$/.test(w)).slice(0,2);
  let found=sections(await tools.mcp__codex_apps__search_service_web_run({system2_search_query:[{q:topic}],response_length:"long"}));record.requests.push("search2");
  let relevant=found.filter(s=>words.every(w=>norm(s.title).includes(w)));
  if(!relevant.length&&Date.now()<stop-10000){found=sections(await tools.mcp__codex_apps__search_service_web_run({system1_search_query:[{q:topic}],response_length:"long"}));record.requests.push("search1_fallback");relevant=found.filter(s=>words.every(w=>norm(s.title).includes(w)));}
  const choices=relevant.filter(s=>!seen.has(canonical(s.url))&&!/(reddit\.com|youtube\.com|azquotes|goodreads|brainyquote|shapes\.inc)/i.test(s.url)).slice(0,2);
  for(const c of choices)seen.add(canonical(c.url));
  if(choices.length&&Date.now()<stop-10000){
   record.requests.push("open_batch");
   const pages=sections(await tools.mcp__codex_apps__search_service_web_run({open:choices.map(s=>({ref_id:s.ref})),response_length:"long"}));
   for(const c of choices){
    const p=pages.find(p=>canonical(p.url)===canonical(c.url))||pages.find(p=>p.title===c.title);
    if(!p){errors++;record.sources.push({title:c.title,url:c.url,retrieval_ref:c.ref,access:"retrieval_error_or_unparsed",quote:null});continue;}
    opened++;
    const source={title:p.title,url:p.url,retrieval_ref:p.ref,access:"opened",author:null,character:null,work:null,original_language:"und",translation_fr:null,quote:null,verification:"opened_metadata_only"};
    const matches=[...p.body.matchAll(/“([^“”\n]{12,180})”|"([^"\n]{12,180})"/g)].map(m=>m[1]||m[2]);
    const qs=matches.filter(s=>s===s.trim()&&s.split(/\s+/).length>=4&&s.split(/\s+/).length<=10&&!/\bInput|Image:|Source:|https?:|Retrieved from\b/i.test(s));
    if(qs.length){source.quote=qs[0];source.verification="opened_text_fragment_pending_review";fragments++;}
    record.sources.push(source);
   }
  }
 }catch(e){errors++;record.limits.push(String(e).slice(0,180));}
 const path="/workspace/scratch/b3e769a9b80e/programme-sport-editorial-collecte/research/discovery/cycle-"+String(cycle).padStart(3,"0")+".json";
 await tools.apply_patch("*** Begin Patch\n*** Add File: "+path+"\n"+JSON.stringify(record,null,2).split("\n").map(s=>"+"+s).join("\n")+"\n*** End Patch");
 notify({cycle,opened,fragments,errors,elapsed_minutes:(Date.now()-started)/60000,last_topic:topic});
 const next=Math.min(roundStart+60000,stop);
 while(Date.now()<next)await new Promise(resolve=>setTimeout(resolve,Math.min(50000,next-Date.now())));
}
text({completed:true,cycle,opened,fragments,errors,elapsed_minutes:(Date.now()-started)/60000});
