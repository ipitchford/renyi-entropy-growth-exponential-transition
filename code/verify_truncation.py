"""Numerical check of the tail-truncation theorem (Theorem 2.4, proved in Section 10).

For the truncated exponential f_R(x) = e^{-x} 1[0,R](x) / (1 - e^{-R}) and n summands, the n-fold
convolution is g_R(s) = e^{-s} P_R(s) / (1 - e^{-R})^n with
P_R(s) = sum_k (-1)^k C(n,k) (s - kR)_+^m / m!,  m = n - 1.
The script evaluates delta_R = Delta_{p,n}(f_R) - Delta_{p,n}(e) by high-precision quadrature,
piecewise between the break points kR, and compares it with the leading terms of the theorem:
  p > 1 : -(m p / (p-1)) e^{-R}
  p = 1 : -m R e^{-R}
  p = inf: m log(1 - e^{-R})   (exact for R >= m)
  p < 1 : +e^{-pR} / (1-p)
These are floating-point consistency checks with 40 + R working digits, not interval certificates.
Exit status is nonzero if any sign or declared tolerance fails (no assert statements are used).
"""
import json
import sys
from pathlib import Path

import mpmath as mp

mp.mp.dps = 40


def P(s, R, n):
    m = n - 1
    tot = mp.mpf(0)
    for k in range(n + 1):
        x = s - k * R
        if x > 0:
            tot += (-1) ** k * mp.binomial(n, k) * x ** m
    tot = tot / mp.factorial(m)
    return tot if tot > 0 else mp.mpf(0)


def pieces(R, n, tail=True):
    pts = [mp.mpf(0)] + [k * R for k in range(1, n + 1)]
    return pts


def delta(p, n, R):
    R = mp.mpf(R)
    m = n - 1
    Z = 1 - mp.exp(-R)
    pts = pieces(R, n)
    if p == 'inf':
        # max of g_R: attained at s = m when R >= m
        grid_max = max(mp.exp(-s) * P(s, R, n) for s in mp.linspace(0, n * R, 4000))
        g0max = mp.exp(-m) * mp.mpf(m) ** m / mp.factorial(m)
        gmax = max(grid_max, mp.exp(-m) * P(mp.mpf(m), R, n)) / Z ** n
        h_sum_R = -mp.log(gmax)
        h_sum_0 = -mp.log(g0max)
        return (h_sum_R - (mp.log(Z))) - (h_sum_0 - 0)
    if p == 1:
        def integrand(s):
            g = mp.exp(-s) * P(s, R, n) / Z ** n
            return -g * mp.log(g) if g > 0 else mp.mpf(0)
        hR = mp.quad(integrand, pts)
        # h(Gamma(n,1)) = n + log Gamma(n) - (n-1) psi(n)  (shape n, rate 1)
        h0 = n + mp.loggamma(n) - m * mp.digamma(n)
        hfR = (1 - (R + 1) * mp.exp(-R)) / Z + mp.log(Z)
        return (hR - hfR) - (h0 - 1)
    p = mp.mpf(p)
    IR = mp.quad(lambda s: (mp.exp(-s) * P(s, R, n)) ** p, pts) / Z ** (n * p)
    I0 = mp.gamma(p * m + 1) / (mp.factorial(m) ** p * p ** (p * m + 1))
    JR = (1 - mp.exp(-p * R)) / (p * Z ** p)
    J0 = 1 / p
    return (mp.log(IR) - mp.log(JR) - mp.log(I0) + mp.log(J0)) / (1 - p)


def leading(p, n, R):
    R = mp.mpf(R)
    m = n - 1
    if p == 'inf':
        return m * mp.log(1 - mp.exp(-R))
    if p == 1:
        return -m * R * mp.exp(-R)
    p = mp.mpf(p)
    if p > 1:
        return -(m * p / (p - 1)) * mp.exp(-R)
    return mp.exp(-p * R) / (1 - p)


def main():
    out = []
    ok = True
    cases = [(n, p) for n in (2, 3, 4) for p in ('0.5', '0.8', 1, '1.5', '2', '3', 'inf')]
    for n, p in cases:
        Rs = (8, 16, 32, 64, 128) if p in (1, '0.5', '0.8') else (8, 16, 24, 32)
        errs = []
        for R in Rs:
            mp.mp.dps = 40 + R  # delta is of size e^{-pR}; keep 40 digits beyond the cancellation
            d = delta(p, n, R)
            L = leading(p, n, R)
            ratio = d / L
            subunit = p not in (1, 'inf') and mp.mpf(p) < 1
            sign_ok = (d > 0) if subunit else (d < 0)
            rec = {'n': n, 'p': str(p), 'R': R, 'delta': mp.nstr(d, 15), 'leading': mp.nstr(L, 15),
                   'ratio': mp.nstr(ratio, 12), 'sign_as_predicted': bool(sign_ok)}
            out.append(rec)
            print(json.dumps(rec), flush=True)
            errs.append(abs(ratio - 1))
            # The theorem asserts the sign only for all sufficiently large R; checked from R = 32 on.
            if R >= 32 and not sign_ok:
                ok = False
                print('sign failed', n, p, R, file=sys.stderr)
            if p == 'inf' and abs(ratio - 1) > mp.mpf('1e-30'):
                ok = False
        # Declared tolerance: relative error of the leading term must decrease along R,
        # and be below 1e-3 at the largest R for p > 1.
        if any(errs[i + 1] >= errs[i] for i in range(len(errs) - 1)) and p != 'inf':
            ok = False
            print('non-monotone error', n, p, [mp.nstr(e, 5) for e in errs], file=sys.stderr)
        if p not in (1, '0.5', '0.8', 'inf') and errs[-1] > mp.mpf('1e-3'):
            ok = False
            print('ratio tolerance failed', n, p, file=sys.stderr)
    Path(__file__).with_name('truncation_checks.json').write_text(json.dumps(out, indent=2) + '\n', encoding='utf-8')
    print('ALL_CHECKS_PASSED' if ok else 'CHECK_FAILED')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
