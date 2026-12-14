from itertools import product
from math import comb, log2
from psyche import compare


def bits(n, errors, count):
    return log2(count) + log2(n + 1) + log2(comb(n, errors))


def select(train):
    train = list(train)
    scores = compare(train, True)
    costs = {k: bits(len(train), e, 2 if k in ('A','B') else 3)
             for k, e in scores.items()}
    return [k for k in costs if costs[k] == min(costs.values())]


def audit(train, test):
    train, test = list(train), list(test)
    base = compare(train)
    old = [k for k in base if base[k] == min(base.values())]
    new = select(train)
    errors = compare(test, True)
    gain = min(errors[k] for k in old) - max(errors[k] for k in new)
    return new, gain


def universe():
    cells = list(product((0, 1), repeat=2))
    for labels in product((0, 1), repeat=4):
        yield [(*cell, y) for cell, y in zip(cells, labels)]


if __name__ == '__main__':
    from collections import Counter
    print(Counter(audit(a, b)[1] for a in universe() for b in universe()))
