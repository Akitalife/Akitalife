#!/usr/bin/env python3
"""Reproduce descriptive metrics offline from the published index CSVs."""
import csv, collections, pathlib, json
from urllib.parse import urlsplit
root=pathlib.Path(__file__).parent
def read(name):
    with (root/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))
web=read('web-retrieval.csv')
answers=read('answer-observations.csv')
links=read('answer-links.csv')
with (root.parent/'questions.csv').open(encoding='utf-8', newline='') as f:
    panel=list(csv.DictReader(f))
by=collections.defaultdict(list)
for r in web:
    u=urlsplit(r['url'])
    assert u.scheme in ('http','https') and u.netloc.lower()==r['hostname']
    by[r['question_id']].append(r)
assert len(panel)==30 and len(by)==30 and len(web)==150
assert {r['question_id'] for r in panel}==set(by)
for q in panel:
    rr=by[q['question_id']]
    assert [int(r['result_order']) for r in rr]==[1,2,3,4,5]
    assert all(r['question']==q['question'] and r['sector']==q['sector'] for r in rr)
hosts={r['hostname'] for r in web}
paths={urlsplit(r['url']).netloc.lower()+urlsplit(r['url']).path for r in web}
repeated=sum(len(rr)-len({r['hostname'] for r in rr}) for rr in by.values())
assert len(answers)==90 and len({(r['question_id'],r['surface']) for r in answers})==90
coverage=collections.Counter(r['status'] for r in answers)
for r in answers:
    ll=[l for l in links if l['question_id']==r['question_id'] and l['surface']==r['surface']]
    if r['status']!='completed':
        assert not ll and not r['named_provider_options_pipe_separated']
        continue
    for typ, col in [('related_result_card','related_result_cards_with_external_url'),('inline_destination','unique_inline_destination_urls')]:
        pair=[l for l in ll if l['link_type']==typ]
        assert len(pair)==(int(r[col]) if r[col] else 0)
        assert [int(l['display_order_within_type']) for l in pair]==list(range(1,len(pair)+1))
sector={}
for name in dict.fromkeys(r['sector'] for r in panel):
    rr=[r for r in web if r['sector']==name]
    sector[name]={'links':len(rr),'hosts':len({r['hostname'] for r in rr}),
      'within_question_repeated_slots':sum(len(group)-len({r['hostname'] for r in group}) for group in by.values() if group[0]['sector']==name)}
print(json.dumps({'questions':len(by),'retrieval_links':len(web),'hostnames':len(hosts),'hostname_paths':len(paths),'within_question_repeated_slots':repeated,'sector':sector,'answer_coverage':dict(coverage),'answer_link_records':dict(collections.Counter(r['link_type'] for r in links))},indent=2))
