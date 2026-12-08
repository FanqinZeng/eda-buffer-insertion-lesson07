"""One pass over the input edges. Units are normalized."""
import json
import math
import sys

def scan(net):
    pins = {p['id']: p for p in net['nodes']}
    edges = net['edges']
    if any(not isinstance(k,str) or not k for k in [*pins, *(e['id'] for e in edges)]):
        raise ValueError('Expected nonempty string IDs')
    if len(pins) != len(net['nodes']) or len({e['id'] for e in edges}) != len(edges):
        raise ValueError('Repeated ID')
    def check(value, low=-math.inf):
        if type(value) not in (int,float) or not math.isfinite(value) or value < low:
            raise ValueError('Invalid numeric parameter')
    for p in pins.values():
        check(p['x'])
        check(p['y'])
        check(p['load'], 0)
    for key in ('r','c','limit'):
        check(net[key], 0)
    trace = []
    for edge in edges:
        p, q = pins[edge['a']], pins[edge['b']]
        dx, dy = q['x'] - p['x'], q['y'] - p['y']
        length = abs(dx) + abs(dy)
        resistance, cap = net['r'] * length, net['c'] * length
        slew = 2.2 * resistance * (cap + q['load'])
        check(slew)
        remaining = length / 2
        if remaining <= abs(dx):
            mid = [p['x'] + math.copysign(remaining, dx), p['y']]
        else:
            mid = [q['x'], p['y'] + math.copysign(remaining - abs(dx), dy)]
        trace.append(dict(**edge, L=length, R=resistance, C=cap, load=q['load'],
                          slew=slew, mid=mid, insert=slew > net['limit'] + 1e-9))
    return dict(steps=trace, count=sum(s['insert'] for s in trace))

if __name__ == '__main__':
    if '--batch' in sys.argv:
        print(json.dumps([scan(net) for net in json.load(sys.stdin)]))
    else:
        from pathlib import Path
        net = json.loads(Path(__file__).with_name('examples.json').read_text())['teacher']
        print(json.dumps(scan(net), indent=2))
