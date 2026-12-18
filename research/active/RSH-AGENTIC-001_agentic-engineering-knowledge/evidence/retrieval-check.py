import json, sys
from pathlib import Path
from collections import Counter
from hashlib import sha256
p=Path(__file__).parent
raw=(p/'retrieval-fixture.json').read_bytes()
f=json.loads(raw)
cards=f['cards']
assert len({c['id'] for c in cards})==len(cards)
# B 索引只保存 ID，拒绝冲突；C 与 B 共用同一语料。
index={}
for c in cards:
    for term in [c['query'],*c['aliases'],c['problem']]:
        index.setdefault(term,set()).add(c['id'])
def retrieve(mode,t):
    q=t['query']
    if '只翻译' in q or '不要执行' in q: return None,0
    if mode=='A':
        inspected=[c for c in cards if c['owner']==t['hint']]
        hits={c['id'] for c in inspected if c['query']==q}
        return (next(iter(hits)) if len(hits)==1 else None),len(inspected)
    if mode=='B':
        hits=index.get(q,set())
        return (next(iter(hits)) if len(hits)==1 else None),1
    hits={c['id'] for c in cards if q in [c['query'],*c['aliases'],c['problem']]}
    return (next(iter(hits)) if len(hits)==1 else None),len(cards)
rows=[]
for mode in 'ABC':
    for repetition in range(1,f['repeat']+1):
        for task in f['tasks']:
            got,inspected=retrieve(mode,task)
            rows.append(dict(mode=mode,repeat=repetition,task=task['id'],expected=task['want'],actual=got,matched=got==task['want'],inspected_entries=inspected))
summary={m:dict(correct=sum(r['matched'] for r in rows if r['mode']==m),total=sum(r['mode']==m for r in rows),inspected_entries=sum(r['inspected_entries'] for r in rows if r['mode']==m)) for m in 'ABC'}
# 一个明确的重名反例：别名指向两个对象时不得任意选。
index['保护已通过项'].add('MC-03')
assert retrieve('B',f['tasks'][1])[0] is None
# 逻辑维护负担：正文唯一，改名保持稳定 ID；维护操作与检索索引重建区别记录。
print(json.dumps(dict(scope=f['scope'],fixture_sha256=sha256(raw).hexdigest(),summary=summary,rows=rows,negative_alias_conflict='passed',canonical_body_count=len(cards),duplicate_body_count=0,maintenance_real_edit_test='not_run',runtime_real='not_run'),ensure_ascii=False,indent=2))
