"""Independent check of modes.py: the oscillating mode itself, complex, integrated explicitly (DOP853), one k at a time.
With x = e-folds: U'' + (3 + (ln H K)') U' + Q U = 0, from k/(aH) = KIN on the slowly varying Bunch-Davies solution.
usage: python second_solver.py KIN rho...      (the file quotes 50)"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
import modes as M

def slope(rho, kin, npts=9):
    nstar = M.NEND - 60.0; lH = np.log(M.slow(*M.background(nstar))[3])
    F = M.setup('T', rho / (2 * (1 - rho)) if rho < 1 else 1e12, 'full')
    lw = lambda p, x: np.log(F(p, x)[4] * F(p, x)[0])
    lcs = lambda p, x: np.log(F(p, x)[2] / (F(p, x)[0] * F(p, x)[4] ** 2)) / 2
    ds = np.linspace(-1, 1, npts); out = []
    for d in ds:
        def Q(n, p, x):
            K, A, G, _, H, _ = F(p, x)
            return (np.exp(2 * (lH + d - n)) * G - A) / (K * H * H)
        n0 = d - np.log(kin); p, x = M.background(nstar + n0)
        q = Q(n0, p, x); dW = 3 + M.along(lw, p, x); dQ = 2 * (-1 + M.along(lcs, p, x))
        Lp = -dW / 2 - dQ / 4; q2 = q + Lp ** 2 + dW * Lp; Lp = -dW / 2 - dQ * q / (4 * q2)
        L0 = -(3 * n0 + lw(p, x)) / 2 - np.log(q2) / 4                      # ln|U|; U'/U = L' + i sqrt(q2)
        def rhs(n, y):
            dp, dx = M.flow(y[0], y[1]); W = 3 + M.along(lw, y[0], y[1]); k = Q(n, y[0], y[1])
            return [dp, dx, y[4], y[5], -W * y[4] - k * y[2], -W * y[5] - k * y[3]]
        r = solve_ivp(rhs, [n0, 14], [p, x, 1, 0, Lp, np.sqrt(q2)], method='DOP853', rtol=1e-11, atol=1e-13)
        assert r.success
        y = r.y[:, -1]
        out.append(2 * L0 + np.log(y[2] ** 2 + y[3] ** 2) + 2 * np.log(F(y[0], y[1])[3]))
    return 3 + np.polyfit(ds, out, 2)[1]

for rho in [float(v) for v in sys.argv[2:]]:
    print('KIN', sys.argv[1], 'rho', rho, 'nT', f'{slope(rho, float(sys.argv[1])):.8g}', flush=True)
