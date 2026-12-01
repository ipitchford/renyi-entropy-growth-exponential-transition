"""Small numerical facts quoted in the revised manuscript (40-digit mpmath; not interval certificates).
1. The certified gap ell^2/(2M) of Theorem 2.3 at (p, n) = (0.5, 2).
2. The leading asymptotic e^{psi(n)} n^{1/b} against the computed threshold at (p, n) = (0.9, 2).
3. The scale T_{p,n} = C_{p,n}^{1/b} at the same parameters.
Exit status is nonzero if a recomputed value leaves its declared range.
"""
import json
import sys
from pathlib import Path
import mpmath as mp

mp.mp.dps = 40


def consts(p, n):
    m = n - 1
    a = p * m + 1
    b = m * (1 - p)
    C = mp.factorial(n) * p ** (-b) / mp.gamma(a)
    return m, a, b, C


def F(t, p, n):
    m, a, b, C = consts(p, n)
    # E (t + U)^{-b}, U ~ Gamma(n+1, rate p)
    E = mp.quad(lambda u: (t + u) ** (-b) * p ** (n + 1) * u ** n * mp.exp(-p * u) / mp.factorial(n), [0, mp.inf])
    return 1 + m * p * mp.exp(-(1 - p) * t) - C * E


def threshold(p, n):
    m, a, b, C = consts(p, n)
    T = C ** (1 / b)
    return mp.findroot(lambda t: F(t, p, n), T - (n + 1) / p)


out = {}
ok = True
p, n = mp.mpf('0.5'), 2
m, a, b, C = consts(p, n)
tstar = (2 * C) ** (1 / b)
ell = mp.exp(-p * tstar) / (2 * (1 - p))
M = ((1 + 1 / (4 * p)) * 2 ** a * a * (a + 1) + 4 + 4 * m * p) / (1 - p)
gap = ell ** 2 / (2 * M)
out['thm2_3_gap_p0.5_n2'] = mp.nstr(gap, 6)
out['thm2_3_tstar_p0.5_n2'] = mp.nstr(tstar, 10)
ok = ok and (mp.mpf('1e-30') < gap < mp.mpf('1e-15'))

p, n = mp.mpf('0.9'), 2
m, a, b, C = consts(p, n)
root = threshold(p, n)
lead = mp.exp(mp.digamma(n)) * n ** (1 / b)
out['threshold_p0.9_n2'] = mp.nstr(root, 12)
out['leading_law_p0.9_n2'] = mp.nstr(lead, 12)
out['leading_rel_error_p0.9_n2'] = mp.nstr(lead / root - 1, 6)
out['T_p0.9_n2'] = mp.nstr(C ** (1 / b), 12)
ok = ok and abs(root - mp.mpf('1676.8795848')) < mp.mpf('1e-6')

print(json.dumps(out, indent=1))
Path(__file__).with_name('claims_check.json').write_text(json.dumps(out, indent=2) + '\n', encoding='utf-8')
print('ALL_CHECKS_PASSED' if ok else 'CHECK_FAILED')
sys.exit(0 if ok else 1)
