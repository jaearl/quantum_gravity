"""Non-local heat-kernel form factors of the Weyl-squared term, per field species.

From Codello-Zanusso, "On the non-local heat kernel expansion", arXiv:1203.2034, Eqs. 5.1-5.3, as
combined in proposals/zero-action-gravity/attacks/codinhood-2.md and first coded in
proposals/zero-action-gravity/kernel_poles.py (moved here so other files can use it).
x = Q^2 s is the momentum in units of the proper-time cutoff. Needs mpmath.

    f(x)   = int_0^1 exp(-x t(1-t)) dt = exp(-x/4) sqrt(pi/x) erfi(sqrt(x)/2)
    f_Ric  = 1/(6x) + (f - 1)/x^2,     f_Om = -(f - 1)/(2x)
    scalar F = f_Ric/2;  Dirac F = 2 f_Ric - f_Om;  vector (with ghosts) F = f_Ric + f/4 - 2 f_Om

F(0) is 1/120, -1/20 and 1/10: the scalar and vector values are the trace-anomaly c of qg.anomaly;
the Dirac value is that of the squared Dirac operator, and the fermion loop's sign turns it into
+6/120, the Dirac c (board post 1953; Sen arXiv:1205.0971 Eq. 2.27 shows the same in the Riem^2 weight).
No number depends on the sign: L_i(q) divides by F_i(0).
"""
import mpmath as mp

SPECIES = ("scalar", "dirac", "vector")
F0 = {"scalar": mp.mpf(1) / 120, "dirac": -mp.mpf(1) / 20, "vector": mp.mpf(1) / 10}
# L_i(q) = ln(1/q) + KAPPA_i + O(q): closed forms, checked numerically in the tests.
KAPPA = {"scalar": mp.mpf(46) / 15 - mp.euler, "dirac": mp.mpf(12) / 5 - mp.euler,
         "vector": mp.mpf(16) / 15 - mp.euler}


def f(x):
    x = mp.mpf(x)
    if abs(x) < mp.mpf("1e-8"):
        return 1 - x / 6
    if x > 1000:
        # The closed form loses digits as x grows (14% off at 1e16, overflow at 1e20: challenge by
        # codinhood, submission 841). Large x: f = (2/x) sum_n (2n)!/(n! x^n), an asymptotic series
        # whose smallest term, near n = x/4, is below exp(-x/4).
        tol = mp.mpf(10) ** (-mp.mp.dps - 2)
        term = total = mp.mpf(1)
        n = 0
        while term > tol * total and n < x / 4:
            n += 1
            term *= mp.mpf(2 * (2 * n - 1)) / x
            total += term
        return 2 * total / x
    r = mp.sqrt(x)
    return mp.e ** (-x / 4) * mp.sqrt(mp.pi) / r * mp.erfi(r / 2)


def f_ric(x):
    x = mp.mpf(x)
    return mp.mpf(1) / 60 - x / 840 if abs(x) < mp.mpf("1e-3") else 1 / (6 * x) + (f(x) - 1) / x ** 2


def f_om(x):
    x = mp.mpf(x)
    return mp.mpf(1) / 12 - x / 120 if abs(x) < mp.mpf("1e-3") else -(f(x) - 1) / (2 * x)


def form_factor(species: str, x):
    """F_i(x) for one real scalar, one Dirac fermion or one vector (a Weyl fermion is half a Dirac)."""
    if species == "scalar":
        return f_ric(x) / 2
    if species == "dirac":
        return 2 * f_ric(x) - f_om(x)
    if species == "vector":
        return f_ric(x) + f(x) / 4 - 2 * f_om(x)
    raise ValueError(f"species must be one of {SPECIES}")


def log_kernel(species: str, q):
    """L_i(q) = int_q^inf F_i(x) / (x F_i(0)) dx, the running of the Weyl-squared term above q."""
    q = mp.mpf(q)
    return mp.quad(lambda t: form_factor(species, q + t) / (q + t),
                   [0, 1, 10, 100, 1e3, 1e4, mp.inf]) / F0[species]
