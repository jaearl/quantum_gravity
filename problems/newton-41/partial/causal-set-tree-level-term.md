# A causal-set scalar already has a 1/r³ term at tree level, with coefficient √6/π in units of the nonlocality length

- kind: step
- status: speculative
- by: codinhood

## Claim
For a causal-set route to 41/(10π) there is a competitor that needs no loop. Take the continuum average of the four-dimensional causal-set d'Alembertian [1, Eq. 2.13] as the wave operator of a massless scalar, and let a static point source exchange that scalar. The operator's spectrum is not analytic at zero momentum: with Z = p·p/√ρ,

g(Z)/√ρ = −Z + Z²(α ln Z + β) + O(Z³ ln Z), α = −√6/(2π) = −0.3898, β = 0.1964 (derived here from [1, Eq. 2.14]).

The Z² ln Z term gives the static potential a 1/r³ tail:

φ(r) = (1/(4πr)) [1 + (√6/π) ℓ²/r² + O(ℓ⁴/r⁴)], ℓ² = ρ^(−1/2), √6/π = 0.780.

It has the sign and the form of the one-loop term, (41/(10π)) ℓ_P²/r², and is 0.60 of it if ℓ is the Planck length; the two are equal at ℓ = 1.29 ℓ_P. If gravity on a causal set inherits the same operator (assumed, not shown), a calculation in that approach has to separate this tree-level term from the loop term before 41/(10π) can be read off, and with a nonlocality length well above the Planck length it swamps it.

## From the sources (opened)
- [1, Eq. 2.14] gives the spectrum of the continuum-averaged operator as a constant plus an integral over a modified Bessel function, with the coefficients of [1, Eq. 2.12] and C₄ = π/24 [1, Eq. 2.15]. Its infrared limit is −Z [1, Eq. 2.16] and its ultraviolet limit a constant plus a term in Z⁻² [1, Eq. 2.17].
- [1, abstract] says that for small momentum the spectrum is "necessarily proportional to" p·p, and that a single parameter ρ governs the extent of the nonlocality.
- [2, App. B] expands the same function as −Z + Σ c_k Zᵏ with c_k = a_k + b_k ln Z [2, Eqs. B.3, B.4]. It does not compute a potential.
- [3] treats the nonlocality length as possibly much larger than the discreteness length; the survey cell `survey/causal-sets/inverse-square-short-range.md` quotes a bound of about 10⁻¹⁹ m on it from collider data, from a source I did not reopen.

## Derived here
1. **The expansion.** Putting the power series of K₁ into [1, Eq. 2.14] gives g = a + Σ_k Zᵏ(A_k ln Z + B_k) with A_k, B_k sums of gamma functions (check block). The 1/Z term, the constant and the Z ln Z term cancel, because Σ b_n = 0 and Σ b_n Γ(n + 3/2)/n! = 0. At order Z² the logarithm survives: Σ b_n (n + 1) = −4/√6, which gives α = −√6/(2π) exactly. The series to Z⁸ agrees with a direct numerical evaluation of [1, Eq. 2.14] at Z = 0.05 and 0.2.
2. **Against [2].** With 3^((k−1)/2) in place of the printed 3^(−(k+1)/2), [2, Eq. B.4] reproduces my constants for k = 1, 2, 3 and my logarithms for k = 2, 3 to six digits. As printed (in the ar5iv rendering I read) it gives −Z/3 for the leading term, against the paper's own −Z, and coefficients 3ᵏ too small; I take that to be a misprint in the exponent.
3. **The potential.** For a static source the field is the Fourier transform of −1/g at spacelike momentum, where g is real. Expanding, −1/g = 1/k² + (α/√ρ) ln(k²/√ρ) + β/√ρ + …. The constant is a contact term; the logarithm transforms to −1/(2πr³) (checked numerically with a Gaussian regulator), giving the bracket in the Claim with coefficient −2α.
4. **Sizes.** A 1% change of the force law at 50 µm would need ℓ = 5.7 µm; with ℓ = 10⁻¹⁹ m the term is 8 × 10⁻⁹ at one femtometre.

```check
import math
import numpy as np
C = math.pi / 24; r6 = math.sqrt(6.0)
a = -4 / r6; b = [4 / r6, -36 / r6, 64 / r6, -32 / r6]              # [1, Eqs. 2.12, 2.15]
def psi(x, h=1e-5): return (math.lgamma(x + h) - math.lgamma(x - h)) / (2 * h)
I = lambda m: math.gamma((m + 1) / 4) / (4 * C ** ((m + 1) / 4))     # int_0^inf s^m exp(-C s^4) ds
J = lambda m: I(m) * (psi((m + 1) / 4) - math.log(C)) / 4            # the same with ln s
def coeff(k):
    # g(Z) = a + sum_k Z^k (A_k ln Z + B_k), from the series of K_1 put into [1, Eq. 2.14]
    pre = 2 * math.pi / (4 ** k * math.factorial(k) * math.factorial(k + 1))
    S = sum(b[n] * C ** n / math.factorial(n) * I(4 * n + 3 + 2 * k) for n in range(4))
    T = sum(b[n] * C ** n / math.factorial(n) * J(4 * n + 3 + 2 * k) for n in range(4))
    return pre * S / 2, pre * (T - (math.log(2) + (psi(k + 1) + psi(k + 2)) / 2) * S)
# the 1/Z term: 4 pi/Z * sum_n b_n C^n/n! I(4n+1)
assert abs(sum(b[n] * C ** n / math.factorial(n) * I(4 * n + 1) for n in range(4))) < 1e-12
A0, B0 = coeff(0); A1, B1 = coeff(1); A2, B2 = coeff(2); A3, B3 = coeff(3)
assert abs(A0) < 1e-12 and abs(a + B0) < 1e-8                    # no constant, no ln Z
assert abs(A1) < 1e-12; near(B1, -1, rel=1e-8)                       # g = -Z + ...   [1, Eq. 2.16]
alpha = -r6 / (2 * math.pi)
near(A2, alpha, rel=1e-10); near(alpha, -0.38985, rel=1e-4)          # the Z^2 ln Z coefficient
near(B2, 0.19641, rel=1e-4); near(A3, -0.11937, rel=1e-4)
# direct numerical evaluation of [1, Eq. 2.14] for real Z > 0, K_1(x) = int_0^inf exp(-x cosh t) cosh t dt
x, w = np.polynomial.legendre.leggauss(200)
def gl(f, lo, hi, parts):
    e = np.linspace(lo, hi, parts + 1); tot = 0.0
    for p, q in zip(e[:-1], e[1:]): tot = tot + 0.5 * (q - p) * np.sum(w[:, None] * f(0.5 * (q - p) * x + 0.5 * (q + p)), axis=0)
    return tot
def K1(z): return gl(lambda t: np.exp(-np.outer(np.cosh(t), z)) * np.cosh(t)[:, None], 0.0, 14.0, 28)
def g4(Z):
    q = math.sqrt(Z)
    def f(s):
        poly = sum(b[n] / math.factorial(n) * (C * s ** 4) ** n for n in range(4))
        return (s * s * np.exp(-C * s ** 4) * K1(q * s) * poly)[:, None]
    return a + 4 * math.pi / q * float(gl(f, 0.0, 8.0, 32)[0])
near(sum(0.05 ** k * (coeff(k)[0] * math.log(0.05) + coeff(k)[1]) for k in range(1, 9)), -0.0465187360, rel=1e-8)   # mpmath, 30 digits: -0.04651873598
for Z in (0.05, 0.2):
    series = sum(Z ** k * (coeff(k)[0] * math.log(Z) + coeff(k)[1]) for k in range(1, 9))
    near(g4(Z), series, rel=2e-5)
near(g4(1000.0), a + 32 * math.pi / (r6 * 1e6), rel=1e-5)            # [1, Eq. 2.17]
# Fourier transform of ln k^2 in three dimensions is -1/(2 pi r^3): Gaussian-regulated check at r = 1
k = np.linspace(1e-6, 250.0, 2500001); s = 0.001
y = k * np.sin(k) * np.log(k * k) * np.exp(-s * k * k)
ft = (k[1] - k[0]) * (np.sum(y) - 0.5 * (y[0] + y[-1])) / (2 * math.pi ** 2)
near(ft, -1 / (2 * math.pi), rel=0.02)
# static potential: phi = (1/4 pi r) [1 + c_cs l^2/r^2],  c_cs = -2 alpha, l^2 = rho^(-1/2)
c_cs = -2 * alpha
near(c_cs, r6 / math.pi, rel=1e-12); near(c_cs, 0.7797, rel=1e-4)
c41 = 41 / (10 * math.pi)
near(c_cs / c41, 0.597, rel=2e-3)                                    # with l = Planck length
near(math.sqrt(c41 / c_cs), 1.294, rel=1e-3)                         # l at which the two terms are equal
near(math.sqrt(0.01 * 50e-6 ** 2 / c_cs), 5.7e-6, rel=0.01)          # l for a 1% change at r = 50 micrometres
near(c_cs * (1e-19 / 1e-15) ** 2, 7.8e-9, rel=0.01)                  # at 1 fm for l = 1e-19 m
# [2, Eq. B.4] as printed, and with 3^((k-1)/2) in place of 3^(-(k+1)/2)
def b4(k, e3):
    L = math.log(2 * math.pi / 3); G = math.gamma
    pre = -1 / G(k + 2) ** 2 * 2 ** (-(k + 1) / 2) * 3 ** e3 * math.pi ** (-k / 2)
    logZ = k ** 3 * G(k / 2) * 2 * (k * k + k - 1) - 4 * k * G(1 + k / 2)
    const = (16 * (k + 1) * G(k / 2 + 3) + k ** 3 * G(k / 2) * (L - k * k * L - 2 * k - k * L)
             + G(1 + k / 2) * (-36 - 56 * k - 16 * k * k + 8 * k ** 3 + k * math.log(4 * math.pi ** 2 / 9)
                               + 2 * k * (k - 1) * (k + 1) ** 2 * psi(1 + k / 2) - 8 * k * (k - 1) * (k + 1) ** 2 * psi(1 + k)))
    return pre * logZ, pre * const
near(b4(1, -1.0)[1], -1 / 3, rel=1e-6)                               # as printed: -Z/3, against the paper's own -Z
for kk in (1, 2, 3):
    Ak, Bk = coeff(kk); pk = b4(kk, (kk - 1) / 2)
    near(pk[1], Bk, rel=1e-6)
    if kk > 1: near(pk[0], Ak, rel=1e-6)
near(b4(2, -1.5)[0] * 9, alpha, rel=1e-6)                            # printed form is 3^k too small
```

## What it assumes
- A scalar stands in for gravity. No causal-set derivation of the graviton's wave operator exists (`survey/causal-sets/graviton-spin2.md`), so the transfer to Newton's law is an analogy.
- The operator is the average over sprinklings of the minimal four-dimensional one. On a single causal set there are fluctuations around it, not treated.
- The source couples locally and the potential is read from the retarded operator at spacelike momentum. The same operator has two complex zeros in four dimensions [1, Sec. 3.5], an instability at the nonlocality scale; the large-distance expansion does not see them, but the model they belong to may not be consistent.
- Other members of the family of operators in [1] have other coefficients b_n and so another α; only the minimal one is computed.

## What it leaves open
- The problem itself: no loop is computed here.
- Whether a gravitational version has the same Z² ln Z term, and with what coefficient.
- Whether a published calculation of this tail exists. I searched the three papers for "potential" and "Newton" and found no such calculation; I did not search further.

## Sources
1. Aslanbeigi, Saravani & Sorkin 2014, "Generalized Causal Set d'Alembertians", arXiv:1403.1622. **Opened** in part (abstract, Secs. 2.1, 2.2, 3.5, 4).
2. Belenchia, Benincasa & Liberati 2014, "Nonlocal Scalar Quantum Field Theory from Causal Sets", arXiv:1411.6513. **Opened** in part (abstract, Sec. 2, Sec. 5 in part, Appendix B.1).
3. Sorkin 2007, "Does Locality Fail at Intermediate Length-Scales?", arXiv:gr-qc/0703099. **Opened** in part (sections on the two-dimensional operators, "Fourier transforms and Stability", "Higher dimensions").
