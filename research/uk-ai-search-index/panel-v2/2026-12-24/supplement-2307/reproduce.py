import csv
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parent
with (base/'answer-observations.csv').open(encoding='utf-8',newline='') as f: obs=list(csv.DictReader(f))
with (base/'answer-links.csv').open(encoding='utf-8',newline='') as f: links=list(csv.DictReader(f))
assert len(obs)==3 and all(o['status']=='completed' for o in obs)
assert len({(o['question_id'],o['surface']) for o in obs})==len(obs)
c=Counter((x['question_id'],x['link_type']) for x in links)
for o in obs:
    assert c[o['question_id'],'related_result_card']==int(o['related_result_cards_with_external_url'])
    assert c[o['question_id'],'inline_destination']==int(o['unique_inline_destination_urls'])
assert len(links)==62
assert Counter(x['evidence_quality'] for x in links)=={'ax_displayed_destination':48,'dom_href':14}
with (base.parent/'answer-observations.csv').open(encoding='utf-8',newline='') as f: original=list(csv.DictReader(f))
assert len(original)==90 and sum(o['status']=='completed' for o in original)==3
assert sum(o['status']=='unavailable' for o in original)==2
assert sum(o['status']=='not_run' for o in original)==85
original_keys={(o['question_id'],o['surface']) for o in original if o['status']!='not_run'}
assert not original_keys.intersection((o['question_id'],o['surface']) for o in obs)
print('New completed: 3; cumulative completed: 6 of 90 (6.7%); unavailable: 2; unrun: 82')
print('New related cards: 28; inline destinations: 34; product cards without visible URL: 4')
print('Exact DOM href records: 14; AX displayed destination records: 48')
