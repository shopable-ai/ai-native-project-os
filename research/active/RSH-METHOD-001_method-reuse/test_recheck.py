from recheck import split_cases, demo
a,b,c = split_cases(demo()).values()
assert [len(a),len(b),len(c)] == [72,8,20]
assert a[0]=='9' and b[-1]=='8' and c[0]=='81'
print("100 项分流与边界 ID 通过")
for field in ['affected','verified','evidence','status']:
    row=demo()[8]
    del row[field]
    assert split_cases([row])['待复验']==['9']
    print("缺少",field,"转复验通过")
for rows in [[],[demo()[0]]*2,[{'id':' '}]]:
    try: split_cases(rows)
    except ValueError: continue
    raise AssertionError
print('空输入、重复 ID、空 ID 拒绝通过')
