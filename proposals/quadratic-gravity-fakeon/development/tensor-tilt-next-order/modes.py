"""Tensor tilt at next order for R + R^2 + C^2 with the fakeon (Einstein frame, Starobinsky potential).
Tensor action (8 pi G = 1, m_phi = 1):  L/a^3 = K U_dot^2 + (A - q (gamma - B)) U^2,  q = k^2/a^2,
K = gamma + K1, gamma = 1 + 2H^2/m^2; K1, A, B linear in eps, eps', eps'' (decompose.py).
Observed mode u = U (1 - C M^2/(2 m^2 gamma^2)) outside the horizon.
variant: 'full' (all terms), 'lo' (eps terms only: the source's Eq. 3.25), 'gam' (K = gamma, B = A = 0).
usage: python modes.py KIN RTOL NPTS variant rho...   (the file used 3000 1e-11 9 and 1000 1e-10 9; about 30 min per run)
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

KIN, RTOL, NPTS = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
VARIANT = sys.argv[4]
s = np.sqrt(2 / 3)
V = lambda p: 0.75 * (1 - np.exp(-s * p)) ** 2
dV = lambda p: 0.75 * 2 * (1 - np.exp(-s * p)) * s * np.exp(-s * p)

def bg(n, y):
    p, qq = y
    eps = qq * qq / 2
    H2 = V(p) / (3 - eps)
    return [qq, -(3 - eps) * qq - dV(p) / H2]

p0 = 6.0
sol = solve_ivp(bg, [0, 300], [p0, -dV(p0) / V(p0)], rtol=1e-12, atol=1e-14, dense_output=True,
                events=lambda n, y: y[1] ** 2 / 2 - 1)
nend = sol.t_events[0][0]

def state(n):
    p, qq = sol.sol(n)
    eps = qq * qq / 2
    H2 = V(p) / (3 - eps)
    return eps, H2

def deps(n):                      # d eps/dn = qq * qq' from the background equation
    p, qq = sol.sol(n)
    return qq * bg(n, [p, qq])[1]

def slow(n, hh=2e-3):
    """eps, eps' = H d eps/dn, eps'' = H d/dn (H d eps/dn), H"""
    eps, H2 = state(n)
    H = np.sqrt(H2)
    e1 = H * deps(n)
    g = lambda x: np.sqrt(state(x)[1]) * deps(x)
    e2 = H * (g(n + hh) - g(n - hh)) / (2 * hh)
    return eps, e1, e2, H

def coefs(n, m2):
    e0, e1, e2, H = slow(n)
    if VARIANT == 'gam':
        e0 = e1 = e2 = 0.0
    if VARIANT == 'lo':
        e1 = e2 = 0.0
    m = np.sqrt(m2)
    gam = 1 + 2 * H * H / m2
    K1 = 4*H**3*(-2*H**2*e1 + 3*H*e2 - e1*m**2)/(m**2*(2*H**2 + m**2)**2)
    A = H**2*(-12*H**3*e1 + 8*H**2*e2 + 3*H*e1*m**2 + e2*m**2)/(m**2*(2*H**2 + m**2))
    B = 4*H**2*(6*H**3*e1 + 2*H**2*e0*m**2 - 5*H**2*e2 + 3*H*e1*m**2 + e0*m**4)/(m**2*(2*H**2 + m**2)**2)
    CM2 = 2*H**2*(-8*H**4*e0 - 4*H**3*e1 - 2*H**2*e0*m**2 - 4*H**2*e2 + 7*H*e1*m**2 + e0*m**4 + e2*m**2)/(m**2*(2*H**2 + m**2))
    return gam + K1, A, gam - B, CM2, gam

def spectrum_T(lnk, m2, n_in, n_eval):
    k = np.exp(lnk)
    hh = 1e-4
    def rhs(n, y):
        u = y[0] + 1j * y[1]; up = y[2] + 1j * y[3]
        eps, H2 = state(n)
        K, A, G, _, _ = coefs(n, m2)
        dK = (coefs(n + hh, m2)[0] - coefs(n - hh, m2)[0]) / (2 * hh)
        q = k * k / np.exp(2 * n)
        upp = -(3 - eps + dK / K) * up - ((q * G - A) / (K * H2)) * u
        return [up.real, up.imag, upp.real, upp.imag]
    eps, H2 = state(n_in)
    K, A, G, _, _ = coefs(n_in, m2)
    W = K / 4                                   # per polarisation, h = 2u normalisation (GR: W = 1/4)
    a = np.exp(n_in)
    cs = np.sqrt(G / K)                         # sound speed at the start
    u = 1 / (a * np.sqrt(2 * k * cs * W))
    dK = (coefs(n_in + hh, m2)[0] - coefs(n_in - hh, m2)[0]) / (2 * hh)
    up = u * (-1 - dK / (2 * K)) - 1j * cs * k / (a * np.sqrt(H2)) * u
    r = solve_ivp(rhs, [n_in, n_eval], [u.real, u.imag, up.real, up.imag], rtol=RTOL, atol=1e-80,
                  method='DOP853', dense_output=True)
    _, _, _, CM2, gam = coefs(n_eval, m2)
    conv = 1 - CM2 / (2 * m2 * gam * gam)
    U = lambda n: r.sol(n)[0] + 1j * r.sol(n)[1]
    P = 2 * k ** 3 * abs(U(n_eval) * conv) ** 2 / (2 * np.pi ** 2)   # two polarisations
    # super-horizon conservation of u, 8 e-folds earlier
    n8 = n_eval - 6
    _, _, _, CM8, g8 = coefs(n8, m2)
    drift = abs(U(n8) * (1 - CM8 / (2 * m2 * g8 * g8))) / abs(U(n_eval) * conv) - 1
    return P, drift

def spectrum_S(lnk, n_in, n_eval):
    k = np.exp(lnk)
    def rhs(n, y):
        u = y[0] + 1j * y[1]; up = y[2] + 1j * y[3]
        eps, H2 = state(n)
        d = deps(n)
        upp = -(3 - eps + d / eps) * up - (k * k / (np.exp(2 * n) * H2)) * u
        return [up.real, up.imag, upp.real, upp.imag]
    eps, H2 = state(n_in)
    W = 2 * eps
    a = np.exp(n_in)
    u = 1 / (a * np.sqrt(2 * k * W))
    up = u * (-1 - deps(n_in) / (2 * eps)) - 1j * k / (a * np.sqrt(H2)) * u
    r = solve_ivp(rhs, [n_in, n_eval], [u.real, u.imag, up.real, up.imag], rtol=RTOL, atol=1e-80, method='DOP853')
    return k ** 3 * abs(r.y[0, -1] + 1j * r.y[1, -1]) ** 2 / (2 * np.pi ** 2)

def run(rho, N=60.0):
    nstar = nend - N
    eps_s, H2s = state(nstar)
    lnks = nstar + 0.5 * np.log(H2s)
    m2 = rho / (2 * (1 - rho)) if rho < 1 else 1e12
    ds = np.linspace(-1, 1, NPTS)
    n_eval = nstar + 14
    PT, PS, dr = [], [], []
    for d in ds:
        lk = lnks + d
        n_in = lk - 0.5 * np.log(H2s) - np.log(KIN)
        p, dd = spectrum_T(lk, m2, n_in, n_eval)
        PT.append(p); dr.append(dd)
        PS.append(spectrum_S(lk, n_in, n_eval))
    cT = np.polyfit(ds, np.log(PT), 2); cS = np.polyfit(ds, np.log(PS), 2)
    r = np.exp(cT[2] - cS[2]); nT = cT[1]
    e0, e1, e2, H = slow(nstar)
    eps2 = e1 / (H * e0)
    return dict(variant=VARIANT, rho=rho, eps=e0, eps2=eps2, r=r, nT=nT, ns=1 + cS[1], cons=r / (-8 * nT),
                N2r=N * N * r, drift=max(abs(x) for x in dr), runT=cT[0])

for rho in [float(x) for x in sys.argv[5:]]:
    print(KIN, RTOL, NPTS, run(rho), flush=True)
