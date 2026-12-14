from math import isfinite
from operator import xor, and_, or_


def relax(weights, alpha=0.5):
    if not 0 < alpha <= 1 or any(v < 0 or not isfinite(v) for v in weights.values()):
        raise ValueError('Invalid exponent or weights')
    peak = max(weights.values(), default=0)
    if not peak:
        raise ValueError('Need positive mass')
    raw = {k: (v / peak) ** alpha for k, v in weights.items()}
    total = sum(raw.values())
    return {k: v / total for k, v in raw.items()}


def compare(rows, expand=False):
    rules = {'A': lambda x, y: x, 'B': lambda x, y: y}
    if expand:
        rules.update(XOR=xor, AND=and_, OR=or_)
    rows = list(rows)
    if not rows or any(len(r) != 3 or any(v not in (0, 1) or type(v) is not int for v in r) for r in rows):
        raise ValueError('Expected binary triples')
    return {k: sum(f(x, y) != z for x, y, z in rows) for k, f in rules.items()}
