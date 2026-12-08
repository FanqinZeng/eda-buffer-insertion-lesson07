"""Regenerate only the embedded Worker example sources."""
from pathlib import Path
import json
import argparse
root = Path(__file__).resolve().parents[1]
src = root / 'site/downloads'
ref = (src/'reference.py').read_text().split("if __name__ == '__main__':")[0]
net = json.loads((src/'examples.json').read_text())['teacher']
base = ref+'net = '+repr(net)+'\n'
examples = {
    'reference': base + "result = scan(net)\nfor step in result['steps']:\n    print(step['id'], round(step['slew'], 9), step['insert'], step['mid'])\nprint('BUF_X1:', result['count'])\n",
    'asymmetric': base + "for limit in [8, 96, 98.999999998, 98.9999999995, 99]:\n    net['limit'] = limit\n    print(limit, scan(net)['count'])\n",
    'exercise': (src/'exercise.py').read_text(),
}
content = 'export const RUN_TIMEOUT_MS=5000, LIVE_DEBOUNCE_MS=700, MAX_OUTPUT_CHARS=64000;\nexport const EXAMPLES = '+json.dumps(examples,ensure_ascii=False,indent=2)+';\n'
dest = root/'site/python/examples.mjs'
parser=argparse.ArgumentParser()
parser.add_argument('--check',action='store_true')
if parser.parse_args().check:
    assert dest.read_text()==content
else:
    dest.write_text(content)
