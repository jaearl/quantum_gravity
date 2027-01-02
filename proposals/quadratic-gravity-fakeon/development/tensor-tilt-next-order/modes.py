"""Tensor tilt at next order for R + R^2 + C^2 with the fakeon (Einstein frame, Starobinsky potential).
Tensor action (8 pi G = 1, m_phi = 1):  L/a^3 = K U_dot^2 + (A - q (gamma - B)) U^2,  q = k^2/a^2,
K = gamma + K1, gamma = 1 + 2H^2/m^2; K1, A, B linear in eps, eps', eps'' (decompose.py).
Observed mode outside the horizon: u = (1 + s) U, s = V/(M^2 U) solved to first order in {eps, eps', eps''}:
s = -[eps H^2 (m^2 - 4H^2) + 4 H^3 eps']/Mg^2 + 12 H^4 eps''/Mg^3, Mg = m^2 gamma. The algebraic inverse
s_alg = -C M^2/(2 m^2 gamma^2) misses terms of order eps'; drifts are printed for U alone, s_alg and s.
Solver: the amplitude R of U = R e^{iS}, not the oscillating mode. With x = e-folds, W = a^3 H K and W R^2 S' = 1,
L = ln R obeys L'' + L'^2 + (ln W)' L' + Q - e^{-4L}/W^2 = 0, Q = (q G - A)/(K H^2). Radau, about 10 s per rho.
The background is integrated with the mode; derivatives along it are complex-step, so nothing is interpolated.
variant: 'full' (all terms), 'lo' (eps terms only: the source's Eq. 3.25), 'gam' (K = gamma, B = A = 0).
fit: quadratic in ln k; the cubic fit's values are printed too (nT3, cons3).
usage: python modes.py KIN RTOL NPTS variant rho...     (KIN = k/(aH) at the start; the file quotes 300 1e-9 9)
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

s = np.sqrt(2 / 3)
V = lambda p: 0.75 * (1 - np.exp(-s * p)) ** 2
g1 = lambda p: 2 * s * np.exp(-s * p) / (1 - np.exp(-s * p))          # V'/V

def flow(p, x):                                                       # d/dn of (phi, phi_n)
    return x, -(3 - x * x / 2) * (x + g1(p))

def along(F, p, x, h=1e-30):                                          # dF/dn along the background
    dp, dx = flow(p, x)
    return np.imag(F(p + 1j * h * dp, x + 1j * h * dx)) / h

def slow(p, x):
    """eps, eps' , eps'' (cosmic time), H; closed forms, valid for complex arguments"""
    e = x * x / 2; H = np.sqrt(V(p) / (3 - e)); g = g1(p)
    x1 = -(3 - e) * (x + g); E1 = x * x1                              # d eps/dn
    dg = -s * g - g * g / 2                                           # g' for g = 2 s y/(1-y), y = e^{-s phi}
    x2 = E1 * (x + g) - (3 - e) * (x1 + dg * x)
    return e, H * E1, H * H * (x1 * x1 + x * x2 - e * E1), H

def coefs(p, x, m2, variant):
    e0, e1, e2, H = slow(p, x)
    if variant == 'gam': e0 = e1 = e2 = 0.0
    if variant == 'lo': e1 = e2 = 0.0
    m = np.sqrt(m2); mg = 2 * H**2 + m**2; gam = mg / m2
    K1 = 4*H**3*(-2*H**2*e1 + 3*H*e2 - e1*m**2)/(m**2*mg**2)
    A = H**2*(-12*H**3*e1 + 8*H**2*e2 + 3*H*e1*m**2 + e2*m**2)/(m**2*mg)
    B = 4*H**2*(6*H**3*e1 + 2*H**2*e0*m**2 - 5*H**2*e2 + 3*H*e1*m**2 + e0*m**4)/(m**2*mg**2)
    CM2 = 2*H**2*(-8*H**4*e0 - 4*H**3*e1 - 2*H**2*e0*m**2 - 4*H**2*e2 + 7*H*e1*m**2 + e0*m**4 + e2*m**2)/(m**2*mg)
    s_ = -(e0 * H**2 * (m2 - 4 * H**2) + 4 * H**3 * e1) / mg**2 + 12 * H**4 * e2 / mg**3
    return gam + K1, A, gam - B, 1 + s_, H, 1 - CM2 / (2 * m2 * gam * gam)

P0 = 6.0
Y0 = [P0, -g1(P0)]
bgf = lambda n, y: flow(y[0], y[1])
end = lambda n, y: y[1] ** 2 / 2 - 1
end.terminal = True
NEND = solve_ivp(bgf, [0, 300], Y0, rtol=1e-13, atol=1e-15, method='DOP853', events=end).t_events[0][0]

def background(n):
    return solve_ivp(bgf, [0, n], Y0, rtol=1e-13, atol=1e-15, method='DOP853').y[:, -1]

def setup(kind, m2, variant):
    """K, sound-speed factor G, mass term A, H and the conversion U -> observed"""
    if kind == 'S':
        return lambda p, x: (x * x / 2, 0.0, x * x / 2, 1.0, np.sqrt(V(p) / (3 - x * x / 2)), 1.0)
    return lambda p, x: coefs(p, x, m2, variant)

def amplitude(kind, ds, lH, m2, variant, nstar, kin, rtol):
    """ln |observed mode|^2 at nstar + 14 for k = k_* e^d, up to a constant, and the drift
    over the last 6 e-folds of U alone, of (1 + s_alg) U and of u = (1 + s) U.
    All modes are integrated together in x = n - d, so they leave the horizon at the same x and share every step:
    what step error there is varies smoothly with k and does not enter the slope."""
    F = setup(kind, m2, variant); npt = len(ds); x0 = nstar - np.log(kin)
    lnW = lambda p, x: np.log(F(p, x)[4] * F(p, x)[0])
    lcs = lambda p, x: np.log(F(p, x)[2] / (F(p, x)[0] * F(p, x)[4] ** 2)) / 2
    def Qf(xx, p, x):
        K, A, G, _, H, _ = F(p, x)
        return (np.exp(2 * (lH - (xx - nstar))) * G - A) / (K * H * H)            # k/a = e^{lH + d - (n - nstar)}
    b = np.array([background(x0 + d) for d in ds]).T; p, x = b; n = x0 + ds - nstar
    # slowly varying solution to second order in aH/k: e^{-4L}/W^2 = Q + L'^2 + (ln W)' L' (L'' is O(eps)).
    # Leading order alone leaves a (aH/k)^2 transient whose phase depends on k, which shifts n_T by 6e-7 at KIN = 300.
    Q = Qf(x0, p, x); dW = 3 + along(lnW, p, x); dQ = 2 * (-1 + along(lcs, p, x))
    Lp = -dW / 2 - dQ / 4; Q2 = Q + Lp ** 2 + dW * Lp
    L = -(3 * n + lnW(p, x)) / 2 - np.log(Q2) / 4; Lp = -dW / 2 - dQ * Q / (4 * Q2)
    def rhs(xx, y):
        p, x, L, Lp = y.reshape(4, npt); dp, dx = flow(p, x)
        return np.concatenate([dp, dx, Lp, -Lp ** 2 - (3 + along(lnW, p, x)) * Lp - Qf(xx, p, x)
                               + np.exp(-4 * L - 2 * (3 * (xx + ds - nstar) + lnW(p, x)))])
    sp = np.kron(np.ones((4, 4)), np.eye(npt))
    r = solve_ivp(rhs, [x0, nstar + 14 - ds.min()], np.concatenate([p, x, L, Lp]), method='Radau', rtol=rtol,
                  atol=rtol * 1e-2, dense_output=True, jac_sparsity=sp)
    def obs(nn):
        y = np.array([r.sol(nn - d).reshape(4, npt)[:, i] for i, d in enumerate(ds)]).T
        c = F(y[0], y[1])
        return np.array([y[2], y[2] + np.log(c[5] * np.ones(npt)), y[2] + np.log(c[3] * np.ones(npt))])
    o8, o14 = obs(nstar + 8), obs(nstar + 14)
    return 2 * o14[2], np.max(np.abs(np.expm1(o8 - o14)), axis=1)

def run(rho, kin=300.0, rtol=1e-10, npts=9, variant='full', N=60.0):
    nstar = NEND - N; p, x = background(nstar); e0, e1, e2, H = slow(p, x); lH = np.log(H)
    m2 = rho / (2 * (1 - rho)) if rho < 1 else 1e12
    ds = np.linspace(-1, 1, npts)
    T, drift = amplitude('T', ds, lH, m2, variant, nstar, kin, rtol)
    S, _ = amplitude('S', ds, lH, m2, variant, nstar, kin, rtol)
    cT = np.polyfit(ds, T, 2); cS = np.polyfit(ds, S, 2)
    # P_T = 2 k^3 |U|^2/(2 pi^2) with K/4 per polarisation; P_S = k^3 |z|^2/(2 pi^2) with 2 eps: ratio 2*4/(1/1)
    c3 = np.polyfit(ds, T, 3)
    r = 8 * np.exp(cT[2] - cS[2]) * NORM; nT = 3 + cT[1]
    return dict(variant=variant, rho=rho, eps=e0, eps2=e1 / (H * e0), r=r, nT=nT, ns=4 + cS[1],
                cons=r / (-8 * nT), nT3=3 + c3[2],
                cons3=8 * np.exp(c3[3] - np.polyfit(ds, S, 3)[3]) * NORM / (-8 * (3 + c3[2])),
                drift_U=drift[0], drift_alg=drift[1], drift=drift[2])

# amplitude normalisation: tensor weight K/4 against scalar weight 2 eps/2 = eps, both as W above
NORM = 2.0

if __name__ == '__main__':
    kin, rtol, npts, variant = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    for rho in [float(v) for v in sys.argv[5:]]:
        o = run(rho, kin, rtol, npts, variant)
        print(kin, rtol, npts, variant, ' '.join(f'{k}={o[k]:.8g}' for k in o if k != 'variant'), flush=True)
