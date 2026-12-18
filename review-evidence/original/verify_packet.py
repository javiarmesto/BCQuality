"""Verify the accompanying anonymized BCQuality evaluation artifacts, offline."""
import csv, hashlib, json
from pathlib import Path
root = Path(__file__).resolve().parent
def read(p): return json.loads(p.read_bytes())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
rows = list(csv.DictReader((root/'outcomes.csv').open(encoding='utf-8')))
assert len(rows)==24
cases=read(root/'cases.json')
assert len(cases)==4
assert {(x['host'],x['case'],x['variant']) for x in rows}=={(h,u,v) for h in ('claude','copilot','codex') for u in cases for v in ('A','B')}
new={p.parent.name:p for p in (root/'articles'/'microsoft'/'knowledge').glob('*/*.md')}
assert len(new)==2
for r in rows:
    uid=r['case']
    src=root/'fixtures'/uid
    d=root/'reviews'/r['host']/(uid+'-'+r['variant'])
    assert sha(src/'Service.al')==r['source_sha256']==cases[uid]['sha256']
    assert sha(src/'task.txt')==r['normalized_prompt_sha256']
    assert sha(d/'response.txt')==r['response_sha256']
    reads=read(d/'read-evidence.json')
    validation=read(d/'validation.json')
    assert validation['valid']==(r['valid']=='True')
    if validation['valid']:
        report=read(d/'response.txt')
        assert report['outcome']==r['outcome']
        assert len(report['findings'])==int(r['findings'])
        refs=[ref['path'] for f in report['findings'] for ref in f['references']]
        assert refs==validation['references']
        assert all(any(e['path']==ref and e['complete'] for e in reads) for ref in refs)
    article=new[r['domain']]
    target=article.relative_to(root/'articles').as_posix()
    assert (target in validation['references'])==(r['new_cited']=='True')
    assert (target in validation['reads'])==(r['new_read']=='True')
    for e in reads:
        if e['path']==target:
            assert r['variant']=='B'
            assert e['complete'] and e['sha256']==sha(article) and e['bytes']==article.stat().st_size
print('24 source, prompt and answer records checked. New article hashes verified against included files.')
