#!/usr/bin/env python3
"""Audit pending discovery separately from admitted candidates; no network writes."""
import json
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit

import collect


def canonical(url):
    p = urlsplit(url)
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), unquote(p.path).rstrip('/'), p.query, ''))


def audit(root=collect.ROOT):
    rows = [json.loads(p.read_text()) for p in sorted((root / 'research/discovery').glob('*.json'))]
    sources = {s['id']: s for s in collect.read_json(root / 'sources/manifest.json', [])}
    usage = defaultdict(dict)
    for c in collect.read_rows(root / 'data/candidates.jsonl') + collect.read_rows(root / 'data/rejected.jsonl'):
        if c.get('text_witness') and c.get('source_id') in sources:
            usage[canonical(sources[c['source_id']]['url'])][collect.normalize(c['text_witness'])] = c['text_witness']
    opened = failed = fragments = 0
    for row in rows:
        if row['status'] != 'PENDING_ATTRIBUTION_REVIEW':
            raise ValueError('Discovery must not imply candidate admission')
        for s in row['sources']:
            if s['access'] == 'opened':
                opened += 1
            else:
                failed += 1
            q = s.get('quote')
            if not q:
                continue
            if s['access'] != 'opened' or collect.words(q) > 10 or q != q.strip():
                raise ValueError('Invalid pending fragment')
            if any(s.get(k) is not None for k in ['author', 'character', 'work', 'translation_fr']):
                raise ValueError('Automatic attribution or translation forbidden')
            fragments += 1
            usage[canonical(s['url'])][collect.normalize(q)] = q
    over = [{'url': u, 'unique_quoted_words': sum(collect.words(t) for t in ts.values())}
            for u, ts in usage.items() if sum(collect.words(t) for t in ts.values()) > 25]
    if over:
        raise ValueError(f'Combined quotation budget exceeded: {over}')
    result = dict(cycles=len(rows), opened_pages=opened, unresolved_retrievals=failed,
                  pending_fragments=fragments, candidates_admitted_automatically=0,
                  meaning='pending_leads_not_confirmed_attributions')
    collect.write(root / 'reports/discovery.json', json.dumps(result, indent=2) + '\n')
    return result


if __name__ == '__main__':
    print(json.dumps(audit()))
