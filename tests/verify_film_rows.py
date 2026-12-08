"""Compare all exported lesson calculations with independent Python arithmetic."""
from pathlib import Path
import json
import math
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'site/downloads'))
from reference import scan
data=json.loads((root/'video/data.json').read_text())
inputs=json.loads((root/'site/downloads/examples.json').read_text())
assert set(data)==set(inputs)
for name,case in data.items():
    net=inputs[name]
    assert net==case['input']
    answer=scan(net)
    assert case['count']==answer['count'] and case['checks']==len(net['edges'])
    pins={p['id']:p for p in net['nodes']}
    count=0
    assert len(answer['steps'])==len(case['steps'])
    for i,(expected,row) in enumerate(zip(answer['steps'],case['steps'])):
        assert {key:row[key] for key in expected}==expected,(name,i)
        a,b=pins[row['a']],pins[row['b']]
        count+=int(row['insert'])
        assert row['avg']==[(a[k]+b[k])/2 for k in ('x','y')]
        assert row['dx']==b['x']-a['x'] and row['dy']==b['y']-a['y']
        assert row['half']==.5*expected['L']
        assert row['checks']==i+1 and row['appended']==count
        assert row['totalCap']==row['C']+row['load']
        assert math.isclose(row['wireTerm'],2.2*net['r']*net['c']*row['L']**2)
        assert math.isclose(row['loadTerm'],2.2*net['r']*row['L']*b['load'])
        assert math.isclose(row['wireTerm']+row['loadTerm'],expected['slew'])
        assert row['threshold']==net['limit']+1e-9
        assert row['decision']==('>' if expected['insert'] else '≤')
print(f'Checked {len(data)} original-input fixtures and their augmented records.')
