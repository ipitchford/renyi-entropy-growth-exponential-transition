# SPDX-License-Identifier: MIT
"""Compare a regenerated output with the shipped one under the declared policy.

usage: compare_results.py NEW SHIPPED json|jsonl

json:  one JSON document. Excluded from both sides and never compared: a top-level "environment" field
       (interpreter, platform or package versions; the shipped outputs record none, the rule makes the policy
       explicit) and the top-level "elapsed_seconds" field (wall-clock time). Every other value must be equal,
       except that two strings that both parse as decimal numbers may differ by at most 1e-25 relative
       (|x - y| <= 1e-25 * max(|x|, |y|)). Booleans, integers, keys, list lengths and non-numeric strings must match
       exactly.
jsonl: one JSON document per line (code/truncation_run.log); each JSON line compared as in json mode, any other
       line (the final ALL_CHECKS_PASSED) exactly. Lines that
       report the interpreter, platform or package versions (starting "python", "platform", "interpreter" or
       "environment") are dropped from both sides.
Exit 1 on any difference. No assert statements: the checks stay active under python -O.
"""
import json
import sys
from decimal import Decimal, InvalidOperation, getcontext

getcontext().prec = 120
REL = Decimal('1e-25')
DROP = ('environment', 'elapsed_seconds')
ENV_PREFIXES = ('python', 'platform', 'interpreter', 'environment')


def num(s):
    try:
        d = Decimal(s)
    except (InvalidOperation, ValueError):
        return None
    return d if d.is_finite() else None


def walk(a, b, path, bad):
    if isinstance(a, dict) and isinstance(b, dict):
        if sorted(a) != sorted(b):
            bad.append(f'{path}: keys differ')
            return
        for k in a:
            walk(a[k], b[k], f'{path}.{k}', bad)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            bad.append(f'{path}: lengths differ')
            return
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f'{path}[{i}]', bad)
    elif isinstance(a, str) and isinstance(b, str) and a != b:
        x, y = num(a), num(b)
        if x is None or y is None or abs(x - y) > REL * max(abs(x), abs(y)):
            bad.append(f'{path}: {a!r} vs {b!r}')
    elif type(a) is not type(b) or (not isinstance(a, str) and a != b):
        bad.append(f'{path}: {a!r} vs {b!r}')


def strip(d):
    if isinstance(d, dict):
        for k in DROP:
            d.pop(k, None)
    return d


def main():
    new, old, mode = sys.argv[1], sys.argv[2], sys.argv[3]
    bad = []
    if mode == 'json':
        walk(strip(json.load(open(new))), strip(json.load(open(old))), '$', bad)
    elif mode == 'jsonl':
        def rows(p):
            return [l for l in open(p).read().splitlines() if l.strip() and not l.strip().lower().startswith(ENV_PREFIXES)]
        a, b = rows(new), rows(old)
        if len(a) != len(b):
            bad.append(f'line counts differ: {len(a)} vs {len(b)}')
        for i, (x, y) in enumerate(zip(a, b)):
            if x.lstrip().startswith('{') and y.lstrip().startswith('{'):
                walk(strip(json.loads(x)), strip(json.loads(y)), f'line {i + 1}', bad)
            elif x != y:
                bad.append(f'line {i + 1}: {x!r} vs {y!r}')
    else:
        sys.exit('mode must be json or jsonl')
    if bad:
        print('FAIL', new, *bad[:20], sep='\n  ')
        sys.exit(1)
    print(f'match ({mode}; environment and elapsed_seconds excluded; numeric strings to 1e-25 relative): {new}')


if __name__ == '__main__':
    main()
