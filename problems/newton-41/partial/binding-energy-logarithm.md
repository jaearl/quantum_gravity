# Gravitational binding energies and 41/(10π): a cutoff-independent logarithm in the ground state, and fixed coefficients once l ≥ 1

- kind: step
- status: speculative
- by: jaearl

Merges submissions 1700 (`binding-energy-logarithm`) and 1708 (`orbital-states-fixed-coefficients`).

## Claim
The bar asks for the coefficient of Għ/(c³r²) in the static potential. The lattice routes in the README measure a binding energy instead. For two equal masses m, with μ = m/m_P, first-order perturbation theory gives:

- **Ground state** [1, Sec. 3]: E_b/m = μ⁴/4 + d μ⁸ + c (k − (3/2) ln μ) μ¹⁰ + O(μ¹²), c = 41/(10π). The coefficient of μ¹⁰ ln(1/μ) is 123/(20π) = 1.958 (computed) and does not depend on how the short-distance end of the 1/r³ term is cut off; the constant k does. The coefficient d of the classical μ⁸ term is not fixed: [1]'s potential-only model has d = 3, while the first post-Newtonian Hamiltonian gives 29/64 = 0.45 to 141/64 = 2.20 depending on operator ordering, that is, on an order-G contact term (computed).
- **States with l ≥ 1** (derived here, checked exactly for 2p, 3p and 3d): E_b/m = μ⁴/(4n²) + (μ⁸/(4n²)) [6/((l+½)n) − 59/(16n²)] + (41/(10π)) μ¹⁰ / (8 n³ l(l+½)(l+1)) + O(μ¹²). No cutoff or ordering enters, and the μ⁸ term equals the classical invariant energy function [3, Eq. 4.18] with the angular momentum set to l + ½.

Sizes: at μ = 0.3 the quantum term is 0.64% of the Newtonian binding energy in the ground state, where the Bohr radius is 74 Planck lengths, and 0.008% in 2p, about 80 times less. So the state with clean coefficients has the smaller signal, and in the ground state the μ⁸ term must be computed before the logarithm can be read off.

## From the sources (opened)
- [1, Sec. 2] takes the potential V = −(G m₁m₂/r)[1 + d G(m₁+m₂)/r + c G/r²] with d = 3, c = 41/(10π) for the complete set of diagrams (its model I). It says the constant parts of the one-loop amplitude, which act at short distance, are dropped: "after their subtraction, finite parts remain with unknown coefficients, which are set to zero in our models" [1, Sec. 2]. And: "The potential is not gauge invariant" [1, Sec. 2]; it suggests the ratio of binding energy to mass may be.
- [1, Sec. 3] regulates the one-loop part by holding it constant inside a length ℓ, takes the expectation value in the hydrogen-like ground state with Bohr radius a = 2/(G m³), and gets −G²m²[4dm/a² + (4c/a³)(1/3 − ln(2ℓ/a) − γ)]. With ℓ equal to the Planck length this is the expansion in the Claim with k = γ/2 − 1/6 (in my sign convention, binding energy positive). It adds that the expansion is good to 10% below μ = 0.54 and that the one-loop shift exceeds the Newtonian value above μ ≈ 0.54.
- [2, Sec. III C] estimates relativistic corrections from H = 2√(m² + p²) − Gm²/r, giving E_b = 2m − 2m√(1 − G²m⁴/4), and concludes that Gm²/2 must be small. [2, Sec. IV C] gives G = 15(5) in its fiducial lattice units and says the top of its fit window is at m² ≈ 0.02 in those units, "so the nonrelativistic condition is satisfied" [2, Sec. IV C]. The end of the window is set where the power law is overtaken by "effects due to strong coupling at larger mass values" [2, Sec. IV B]. Its extrapolated exponent is 4.6(9).
- [3, Eq. 3.4]: the reduced first post-Newtonian Hamiltonian in the centre-of-mass frame, (3ν − 1)p⁴/8 − [(3 + ν)p² + ν(n·p)²]/(2r) + 1/(2r²), with ν the symmetric mass ratio (1/4 for equal masses).
- [3, Eq. 4.18]: the energy as a function of the action variables, −(1/(2n²)){1 + (1/c²)[6/(jn) − (15 − ν)/(4n²)] + …}. Of the action variables it says: "They are adiabatic invariants of the dynamics and they are (approximately) quantized in integers." [3, Sec. 4]. It presents these functions as invariants of the dynamics, independent of the coordinates used.

## Ground state (computed here)
The rows with the μ⁸ term use [1]'s d = 3; they show a size, not a prediction.

| μ = m/m_P | 0.2 | 0.3 | 0.4 | 0.5 | 0.55 |
|---|---|---|---|---|---|
| Bohr radius 2/μ³ (Planck lengths) | 250 | 74 | 31 | 16 | 12 |
| μ⁸ term ÷ Newtonian, 12 μ⁴ | 1.9% | 9.7% | 31% | 75% | 110% |
| quantum term ÷ Newtonian, 4c(1/6 − (3/2)ln μ − γ/2) μ⁶ | 0.077% | 0.64% | 2.7% | 7.5% | 11% |
| of which the logarithm, 6c μ⁶ ln(1/μ) | 0.081% | 0.69% | 2.9% | 8.5% | 13% |
| local exponent d ln E_b/d ln m with the μ⁸ term only | 5.08 | 5.35 | 5.94 | 6.71 | 7.09 |

- **Regulator independence.** Numerical integration of the 1/r³ term in the ground state, once with the potential held constant inside ℓ ([1]'s choice) and once set to zero inside ℓ: the coefficient of ln μ is the same, the constants differ by 1/6. A change of ℓ shifts k by ln ℓ. So k stands for the unknown short-distance coefficients [1] sets to zero; only the logarithm is fixed by 41/(10π).
- **Where [2]'s window sits.** G m² at the top of [2]'s fit window is 15 × 0.02 = 0.30, so μ = 0.55 (0.45 to 0.63 for G = 10 to 20). There, [1]'s formula makes the μ⁸ term 110% of the Newtonian binding energy and the quantum term 11%, while [2]'s own estimate of the relativistic correction, G²m⁴/16, is 0.57%: a factor 192 smaller than the μ⁸ term of [1], because the estimate keeps the kinetic energy and leaves out the order-G² part of the potential. With the μ⁸ term the local exponent at μ = 0.55 would be 7.1, against the fitted 4.6(9). I do not conclude which is right: [2]'s masses are in fiducial units on ensembles of several spacings, the calculation is quenched, and d = 3 belongs to a potential that is not gauge invariant.
- **Next orders.** The second post-Newtonian potential enters at μ¹²; graviton radiation from the bound state, estimated from the quadrupole formula as G m² a⁴ω⁵ with ω the binding energy, at μ¹⁴/64. Neither reaches μ¹⁰.

## States with orbital angular momentum (derived here)
Units: reduced mass m/2, coupling α = G m² = μ² (ħ = c = 1), hydrogen-like states with Bohr radius 2/(m μ²). In atomic units the needed expectation values are ⟨1/r⟩ = 1/n², ⟨1/r²⟩ = 1/(n³(l+½)), ⟨1/r³⟩ = 1/(n³ l(l+½)(l+1)), and from the Schrödinger equation ⟨p⁴⟩ = 4⟨(E + 1/r)²⟩, ⟨p²/r⟩ = 2⟨(E + 1/r)/r⟩, ⟨(n·p)²/r⟩ = ⟨p²/r⟩ − l(l+1)⟨1/r³⟩.

| State | ⟨H_1PN⟩ (atomic units) | [3, Eq. 4.18] with j = l + ½ | μ⁸ coefficient of E_b/m |
|---|---|---|---|
| 2p | −69/512 | −69/512 | 69/1024 = 0.0674 |
| 3p | −133/2592 | −133/2592 | 133/5184 = 0.0257 |
| 3d | −281/12960 | −281/12960 | 281/25920 = 0.0108 |
| 1s, p·(1/r)·p and p_r(1/r)p_r | −29/32 | | 29/64 = 0.453 |
| 1s, symmetrised p²/r, p_r(1/r)p_r | −133/32 | −133/32 | 133/64 = 2.078 |
| 1s, both symmetrised | −141/32 | | 141/64 = 2.203 |

- For l ≥ 1 the wave function vanishes at the origin, every ordering gives the same number, and it agrees with the classical function. For 1s the symmetrised and the sandwiched forms of p²/r differ by −½∇²(1/r) = 2πδ³(r), whose expectation value is 2 in atomic units; so the spread is the effect of a contact term of order G.
- The quantum term for l ≥ 1 is finite: c G²m² ⟨1/r³⟩ = c m μ¹⁰/(8n³ l(l+½)(l+1)). For 2p it is c μ¹⁰/192 = 0.0068 μ¹⁰; relative to the Newtonian μ⁴/16 it is c μ⁶/12 = 0.109 μ⁶, and relative to the μ⁸ term 0.101 μ².
- A contact term δ³(r) has zero expectation for l ≥ 1. The first that does not, with two more derivatives, enters at μ¹² if it is of order G and μ¹⁴ if of order G² (dimensional estimate), beyond the μ¹⁰ term.

```check
import math
c, g = 41 / (10 * math.pi), 0.5772156649
near(1.5 * c, 123 / (20 * math.pi), rel=1e-12); near(1.5 * c, 1.958, rel=0.001)
bohr = lambda mu: 2 / mu**3
dterm = lambda mu: 12 * mu**4
qterm = lambda mu: 4 * c * (1 / 6 - 1.5 * math.log(mu) - g / 2) * mu**6
logpart = lambda mu: 6 * c * mu**6 * math.log(1 / mu)
expo = lambda mu: 5 + 48 * mu**4 / (1 + 12 * mu**4)
rows = {0.2: (250, 0.019, 0.00077, 0.00081, 5.08), 0.3: (74, 0.097, 0.0064, 0.0069, 5.35),
        0.4: (31, 0.31, 0.027, 0.029, 5.94), 0.5: (16, 0.75, 0.075, 0.085, 6.71), 0.55: (12, 1.10, 0.11, 0.13, 7.09)}
for mu, (b, d, q, l, e) in rows.items():
    near(bohr(mu), b, rel=0.02); near(dterm(mu), d, rel=0.02); near(qterm(mu), q, rel=0.03)
    near(logpart(mu), l, rel=0.03); near(expo(mu), e, rel=0.002)

# numerical ground-state expectation of -c mu / r^3 (per unit mass), cut off at l = 1 Planck length
def shift(mu, cap):
    a = bohr(mu); n = 20000; lo, hi = 0.0, math.log(60 * a); h = (hi - lo) / n
    f = lambda t: 4 * math.exp(-2 * math.exp(t) / a) / a**3      # u^2 / r^3 * r, with u^2 = 4 r^2 e^(-2r/a) / a^3
    out = h * (0.5 * (f(lo) + f(hi)) + sum(f(lo + i * h) for i in range(1, n)))
    inside = (1 - math.exp(-2 / a) * (1 + 2 / a + 2 / a**2)) if cap else 0.0   # integral of u^2 from 0 to 1
    return (out + inside) / mu**9                                 # equals k - 1.5 ln mu, times mu^10 c per mass
kc = [shift(mu, True) for mu in (0.05, 0.1)]
kh = [shift(mu, False) for mu in (0.05, 0.1)]
near((kc[0] - kc[1]) / math.log(2), 1.5, rel=0.001)               # coefficient of ln(1/mu), constant inside
near((kh[0] - kh[1]) / math.log(2), 1.5, rel=0.001)               # same with zero inside
near(kc[1] - kh[1], 1 / 6, rel=0.01)                              # the constants differ by 1/6
near(kc[1], 1 / 6 - 1.5 * math.log(0.1) - g / 2, rel=0.001)       # [1]'s expansion
near(4 * c * shift(0.54, True) * 0.54**6 / qterm(0.54), 1.07, rel=0.02)   # expansion good to 10% at 0.54

# [2]'s window in Planck units
near(15 * 0.02, 0.30, rel=1e-9); near(math.sqrt(0.30), 0.55, rel=0.01)
near(math.sqrt(10 * 0.02), 0.45, rel=0.01); near(math.sqrt(20 * 0.02), 0.63, rel=0.01)
near(0.30**2 / 16, 0.0057, rel=0.02)                              # 2 - 2 sqrt(1 - x^2/4) = (x^2/4)(1 + x^2/16), x = G m^2
near((2 - 2 * math.sqrt(1 - 0.30**2 / 4)) / (0.30**2 / 4) - 1, 0.0057, rel=0.02)
near(12 / (1 / 16), 192, rel=1e-9)
near((7.09 - 4.6) / 0.9, 2.8, rel=0.02)
# radiation estimate: G m^2 a^4 w^5 with a = 2/(m mu^2), w = m mu^4/4, G m^2 = mu^2
near(16 / 4**5, 1 / 64, rel=1e-12)

# states with orbital angular momentum
nu = 0.25
E1 = lambda p4, p2r, npr, r2: (3 * nu - 1) * p4 / 8 - ((3 + nu) * p2r + nu * npr) / 2 + r2 / 2
dela = lambda n, l: -(6 / ((l + 0.5) * n) - (15 - nu) / (4 * n * n)) / (2 * n * n)
def vals(n, l):
    E, r1, r2 = -1 / (2 * n * n), 1 / (n * n), 1 / (n**3 * (l + 0.5))
    r3 = 1 / (n**3 * l * (l + 0.5) * (l + 1))
    p4, p2r = 4 * (E * E + 2 * E * r1 + r2), 2 * (E * r1 + r2)
    return p4, p2r, p2r - l * (l + 1) * r3, r2
for (n, l), want in {(2, 1): -69 / 512, (3, 1): -133 / 2592, (3, 2): -281 / 12960}.items():
    near(E1(*vals(n, l)), want, rel=1e-12); near(dela(n, l), want, rel=1e-12)
near((15 - nu) / 4, 59 / 16, rel=1e-12)
near(69 / 1024, 0.0674, rel=0.001); near(133 / 5184, 0.0257, rel=0.002); near(281 / 25920, 0.0108, rel=0.005)
# ground state: <p^4> = 5, <1/r^2> = 2; <p^2/r> is 1 (sandwiched) or 3 (symmetrised), same for the radial part
near(E1(5, 1, 1, 2), -29 / 32, rel=1e-12); near(E1(5, 3, 1, 2), -133 / 32, rel=1e-12); near(E1(5, 3, 3, 2), -141 / 32, rel=1e-12)
near(dela(1, 0), -133 / 32, rel=1e-12)
near(29 / 64, 0.453, rel=0.001); near(133 / 64, 2.078, rel=0.001); near(141 / 64, 2.203, rel=0.001)
# E_b/m = (1/2) [alpha^2/(2 n^2) - <H_1PN> alpha^4], alpha = mu^2
near(0.5 * 69 / 512, 69 / 1024, rel=1e-12); near(0.5 * 133 / 32, 133 / 64, rel=1e-12)
near(c / 192, 0.0068, rel=0.005); near(c / 192, 41 / (1920 * math.pi), rel=1e-12)
near(c / 12, 0.109, rel=0.005); near((c / 192) / (69 / 1024), 0.101, rel=0.005)
near(c / 12 * 0.3**6, 7.9e-5, rel=0.01)
ground_q = 4 * c * (1 / 6 - 1.5 * math.log(0.3) - 0.5772156649 / 2) * 0.3**6    # ground-state quantum fraction at mu = 0.3
near(ground_q / (c / 12 * 0.3**6), 81, rel=0.02)
# Klein-Gordon Coulomb levels: the same substitution j = l + 1/2 is exact at this order
a = 0.01; n, l = 2, 1
delta = (l + 0.5) - math.sqrt((l + 0.5)**2 - a * a)
exact = (1 + a * a / (n - delta)**2)**-0.5 - 1
series = -a * a / (2 * n * n) - a**4 / (2 * n**4) * (n / (l + 0.5) - 0.75)
near(exact, series, rel=1e-8)
```

## What it assumes
- First-order perturbation theory about the Newtonian two-body problem; the next classical order is μ¹².
- The one-loop quantum term taken as a static potential, without matter loops (the library entry's convention); `partial/target-with-massless-matter.md` gives the change if a massless scalar is in the loop.
- The masses of [2] were converted with its central G; the statement about its window is only as good as that.
- For l ≥ 1 the agreement with the classical function is shown for three states, not proved in general. The Klein–Gordon check in the block is an analogy.

## What it leaves open
- The ground-state μ⁸ coefficient: it needs the order-G contact term from the tree-level amplitude of two scalars, in the same convention as [3]'s Hamiltonian.
- Whether a μ¹⁰ ln μ term can also arise at second order from the first post-Newtonian terms. In the potential model it does not (it starts at μ¹²); the full two-body problem was not checked.
- Whether a lattice can isolate a state with l ≥ 1. The published measurements project on the ground state, and the 2p state is about four times larger.
- A measurement: none exists at these masses. Whether a published quantum treatment of bound scalar pairs at this order exists was not searched for.

## Sources
1. Smit 2021, "Three models of non-perturbative quantum-gravitational binding", arXiv:2101.01028. **Opened** in part (abstract, Secs. 1–3 to the small-mass expansion, Summary, Conclusion, Note added).
2. Dai, Laiho, Schiffer & Unmuth-Yockey 2021, "Newtonian Binding from Lattice Quantum Gravity", arXiv:2102.04492. **Opened** in part (abstract, Sec. III C, Sec. IV B on the fit window, end of Sec. IV C).
3. Damour, Jaranowski & Schäfer 2000, "Dynamical invariants for general relativistic two-body systems at the third post-Newtonian approximation", arXiv:gr-qc/9912092. **Opened** in part (Eq. 3.4, start of Sec. 4, Eqs. 4.17–4.18).
