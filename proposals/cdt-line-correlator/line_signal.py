"""First-order signal for the line correlator of proposals/cdt-line-correlator.

Units: hbar = c = G = 1 (Planck units). Flat space, Newtonian potential -m^2/r,
two equal masses m, reduced mass m/2. Both particles start at separation d and
their end points are summed freely over the later slice, so the relative
coordinate is a free Brownian motion with per-component variance 2*tau/m.
Then  ln W(d,T) = (m^2/d) * integral_0^T erf( d / (2 sqrt(tau/m)) ) dtau
to first order in G (Feynman-Kac), since <1/|d+xi|> = erf(d/(sqrt2 s))/d for an
isotropic Gaussian xi of per-component standard deviation s.

Run: python line_signal.py     (needs numpy and scipy; seed fixed)
"""
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import erf

A_LAT = 1 / 0.47          # lattice spacing in Planck lengths (0712.2485: l_P = 0.47 a)
C4 = math.sqrt(5) / 96    # four-simplex volume factor (0712.2485, Eq. 3)
S0 = 0.59                 # 0712.2485, Eq. 1


def lattice(n4):
    r = (3 * C4 * n4 / (8 * math.pi ** 2)) ** 0.25    # V4 = 8 pi^2 R^4 / 3, in units of a
    b = S0 * n4 ** 0.25                               # time steps per radian
    return r * A_LAT, r / b * A_LAT                   # R and proper time per step, in l_P


def lnw(m, d, t):
    f = lambda tau: erf(d / (2 * math.sqrt(tau / m))) if tau > 0 else 1.0
    return m * m / d * quad(f, 0, t)[0]


def check_erf(d=3.0, s=2.0, n=2_000_000):
    rng = np.random.default_rng(1)
    xi = rng.normal(0, s, (n, 3))
    xi[:, 0] += d
    return (1 / np.linalg.norm(xi, axis=1)).mean(), erf(d / (math.sqrt(2) * s)) / d


if __name__ == "__main__":
    for n4 in (45500, 362000):
        print("N4 = %d: R = %.2f l_P, time step = %.3f l_P, a = %.3f l_P" % ((n4,) + lattice(n4) + (A_LAT,)))
    print("Monte Carlo <1/r> = %.4f, erf formula = %.4f" % check_erf())
    print("  m    T   mT   | lnW at d = 4.3, 6.4, 8.5, 12.8 | lnW(4.3)-lnW(12.8) | 6m/d at 6.4")
    for m in (0.2, 0.3, 0.5):
        for t in (5.0, 10.0):
            v = [lnw(m, d, t) for d in (4.3, 6.4, 8.5, 12.8)]
            print("%4.1f %4.0f %4.1f  | %.3f %.3f %.3f %.3f | %.3f | %.2f"
                  % (m, t, m * t, *v, v[0] - v[3], 6 * m / 6.4))
    print("bare m^2 T/d for m=0.3, T=10, d=6.4: %.3f" % (0.09 * 10 / 6.4))
