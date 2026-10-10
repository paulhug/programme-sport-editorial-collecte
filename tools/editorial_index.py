#!/usr/bin/env python3
"""Generate consultation indexes at each crossed 500-candidate milestone, offline."""
import json
from collections import defaultdict
from pathlib import Path
import collect

def generate(root=collect.ROOT):
 rows=collect.read_rows(root/'data/candidates.jsonl')
 milestone=(len(rows)//500)*500
 if milestone<500:return None
 target=root/f'indexes/milestone-{milestone:05d}.json'
 if target.exists():return None
 facets={k:defaultdict(list) for k in ['genre','theme','tone','work','author','language','verification']}
 lookup={}
 for c in rows:
  cid=c['id'];w=c['work'];lot=c.get('lot','001')
  lookup[cid]={'lot':lot,'review_file':f'reports/lot-{lot}.tsv','source_id':c['source_id'],'work':w,'author':c.get('author'),'character':c.get('character'),'verification':c['verification']}
  vals={'genre':[w['medium']],'theme':c['categories'],'tone':c['tones'],'work':[w['title']],'author':[c.get('author') or '(non attribué)'],'language':[c['witness_language']],'verification':[c['verification']]}
  for k,items in vals.items():
   for v in set(items):facets[k][v].append(cid)
 index={'milestone':milestone,'candidate_count':len(rows),'status':'CANDIDATS_NON_INTEGRES','scope':'Facettes documentaires proposées, sans sélection ni hiérarchie artistique.','lookup':lookup,'facets':{k:dict(sorted(v.items())) for k,v in facets.items()}}
 assert set(lookup)=={c['id'] for c in rows}
 assert all(set(ids)<=set(lookup) for facet in facets.values() for ids in facet.values())
 collect.write(target,json.dumps(index,ensure_ascii=False,indent=2)+'\n')
 lines=[f'# Consultation éditoriale — jalon {milestone}',f'\n{len(rows)} candidats. Aucun candidat intégré automatiquement. Claude peut consulter cette réserve à tout moment et reste libre de tout retenir, adapter ou refuser.\n',f'Index structuré : [milestone-{milestone:05d}.json](milestone-{milestone:05d}.json).\n','Les facettes donnent les identifiants stables ; lookup indique le lot et le fichier TSV où lire texte, provenance et incertitudes. Les catégories restent des suggestions de collecte.\n']
 for k,facet in facets.items():
  lines+=[f'## {k}\n','| Valeur | Candidats |\n|---|---:|']+[f'| {v.replace("|","/")} | {len(ids)} |' for v,ids in sorted(facet.items())]+['']
 collect.write(target.with_suffix('.md'),'\n'.join(lines)+'\n')
 collect.write(root/'indexes/README.md',f'# Index de consultation\n\nDernier jalon : [{milestone} candidats](milestone-{milestone:05d}.md).\n\nChaque index est une photographie documentaire. Données actuelles : `data/candidates.jsonl`, manifeste : `sources/manifest.json`, bilans : `reports/cumulative.json`.\n')
 return {'milestone':milestone,'indexed_candidates':len(rows)}
if __name__=='__main__':print(json.dumps(generate()))
