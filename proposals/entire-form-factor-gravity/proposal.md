# Gravity with an entire form factor: a metric action with no cutoff, no new pole and no prescription

- id: entire-form-factor-gravity
- kind: framework
- status: speculative
- task: 3343 (a further framework)

## The idea
**Step 1: the weakest assumption.** For `zero-action-gravity` it is still rule 2, the proper-time cutoff standing for a structure "not given" (argued in `proposals/quadratic-gravity-fakeon/proposal.md`, Step 1, with files). `quadratic-gravity-fakeon` removed the cutoff by giving the metric a local action with four derivatives; its own weakest assumption is then the purely-virtual rule for the second spin-2 pole: unitarity is shown for Λ = 0 only, the Ward identities under the rule are claimed with an argument (`development/ward-identities.md`), and microcausality is given up.

**Step 2: do without both.** Keep a metric action, and soften the graviton's propagator by a function with no zeros, so that no pole is added and nothing needs a prescription. This is the non-local, "infinite-derivative" gravity of Tomboulis, Modesto and Biswas, Gerwick, Koivisto and Mazumdar [1, 2]; the repository does not use it. The proposal adds the framework entry: the rule, three numbers computed here, the requirement table and what would kill it. Its price is stated at once: a function in place of a number, and a tree-level argument for unitarity.

## The framework
1. **What is fundamental.** A four-dimensional manifold with a Lorentzian metric and the Standard Model fields. Assumed: the manifold, diffeomorphism invariance, minimal coupling. Not assumed: a cutoff, new particles, a rule for extra poles. Given up: locality of the action below the length 1/M.
2. **The rule.** The action is Einstein's plus terms quadratic in curvature with functions of □ between the curvatures [1, Eq. 27], chosen so that the quadratic action for the fluctuation is Einstein's with □ replaced by a(□)□, the same a in the spin-2 and spin-0 parts [1, Eqs. 11, 13]:

$$ \Pi(k)=\frac{1}{a(-k^2)}\,\Pi_{\rm GR}(k),\qquad a(\Box)=e^{H(-\Box/M^2)},\quad H \text{ entire},\ H(0)=0 . $$

"As long as a(□) has no zeroes, these theories contain no new states as compared to GR, and only modify the graviton propagator" [1, after Eq. 13]. Two choices are used below: the exponential, H(z) = z [1, Eq. 19], and Modesto's H with e^{H(z)} growing as z^{γ+1} on the real axis [2, Eq. 41], γ ≥ 3. Amplitudes are defined in Euclidean momenta and continued.
3. **How general relativity comes out.** For k² ≪ M², a → 1: every tree-level result of Einstein's theory, exactly, with corrections of order k²/M². **Derived** from the rule. That a classical space-time dominates is **assumed**.
4. **Where quantum theory enters.** Perturbation theory about a background; states: gravitons and matter only. Time is the background's. Non-perturbative definition: **not done**.

## Assumptions
1. The continuation from Euclidean momenta defines unitary amplitudes at every loop order. **From [4], abstract only**: proved for a scalar theory and "exported to nonlocal gauge and gravity theories".
2. The form factor is not changed by loops in a way that adds poles. **Disputed**: [5] (kill condition 1).
3. Matter: the Standard Model, minimally coupled. **Assumed.**
4. ħ = c = 1; G = 1/M_Pl².

## Mathematical structure
**The static potential (from [1, Eq. 21]; recomputed).** For a point mass m and H(z) = z,

$$ \Phi(r)=-\frac{Gm}{r}\,\mathrm{erf}\!\Big(\frac{Mr}{2}\Big),\qquad \Phi(0)=-\frac{GmM}{\sqrt\pi}, $$

with Φ = Ψ: no Yukawa term and γ_PPN = 1 at every distance. For Modesto's form factor with γ = 3 the potential is again finite at the origin, Φ(0) = −0.689 GmM (my quadrature); [3] shows finiteness for the class.

**The laboratory bound.** [3] quotes M > 0.004 eV from the inverse-square test at 5.6 × 10⁻⁵ m. With the erf form the departure there is erfc(Mr/2): 42 per cent at M = 0.004 eV, and below one per cent only for M > 0.013 eV (my arithmetic). So the published figure is an order of magnitude, and the range of M allowed is 0.013 eV to M_Pl: 30 orders.

**A mass below which the linear solution has no horizon (derived).** The linear potential stays below ½ in magnitude everywhere if m < (√π/2) M_Pl²/M = 0.89 M_Pl²/M. For M = M_Pl that is 19 micrograms; for M = 10¹³ GeV, 23 g. (The same scale as the 16 g of `proposals/fakeon-black-hole`, from a different mechanism.) Above it the non-linear equations are needed: **not done**.

**Power counting (from [2, Eq. 32]).** With e^{H} ~ z^{γ+1}, D = 4 − 2γ(L − 1): "if γ ≥ 3, only 1-loop divergences exist and the theory is super-renormalizable". The one-loop counterterms are R, R², R_μν² and Λ [2, after Eq. 32]. For the pure exponential the propagator falls as e^{−k²/M²} and the vertices grow as fast: that case is the one `proposals/proper-time-all-orders` reaches from the other side (its lines are e^{−ℓ²k²}/k², the same as here with M = 1/ℓ), with the vertices now fixed by a covariant action.

```check
from math import erf, erfc, exp, log, pi, sin, sqrt
def simpson(f, a, b, n):
    h = (b - a) / n; s = f(a) + f(b)
    for i in range(1, n): s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3
# [1, Eq. 21]: (2/pi) int dp/p exp(-p^2) sin(p r) = erf(r/2), M = 1
for r in (1.0, 3.0):
    v = (2 / pi) * simpson(lambda p: exp(-p * p) * (sin(p * r) / p if p else r), 0, 8, 4000)
    assert abs(v - erf(r / 2)) < 1e-9
assert abs((2 / pi) * simpson(lambda p: exp(-p * p), 0, 8, 4000) - 1 / sqrt(pi)) < 1e-9
# Modesto's form factor [2, Eq. 41]: H = [gamma_E + E1(w) + ln w]/2, w = z^(2 gamma + 2), z = k^2
gE = 0.5772156649015329
def E1(w):
    if w < 1.0:
        s, t = 0.0, 1.0
        for n in range(1, 60):
            t *= -w / n; s -= t / n
        return -gE - log(w) + s
    b = w + 1.0; c = 1e300; d = 1.0 / b; h = d
    for i in range(1, 200):
        an = -i * i; b += 2.0
        d = 1.0 / (an * d + b); c = b + an / c; dl = c * d; h *= dl
        if abs(dl - 1.0) < 1e-15: break
    return h * exp(-w)
def V(k, g=3):
    w = k ** (4 * g + 4)
    return exp(-0.5 * (gE + log(w) + E1(w))) if w > 0 else 1.0
assert abs(V(0.5) - 1) < 1e-5 and abs(V(2) * 2 ** 8 - exp(-gE / 2)) < 1e-9     # 1 at small k, k^-8 at large k
c3 = (2 / pi) * (simpson(V, 0, 3, 6000) + exp(-gE / 2) * 3 ** -7 / 7)
assert abs(c3 - 0.689) < 0.001
# laboratory figures
hc = 1.9733e-7                                           # eV m
assert abs(erfc(0.004 * 5.6e-5 / hc / 2) - 0.42) < 0.005
x = 1.8214; assert abs(erfc(x) - 0.01) < 1e-4 and abs(2 * x * hc / 5.6e-5 - 0.0128) < 1e-4
assert 29 < log(1.22e28 / 0.013) / log(10) < 31          # decades between 0.013 eV and M_Pl
# no-horizon mass: G m M / sqrt(pi) < 1/2
MPl_g = 2.1764e-5
assert abs(sqrt(pi) / 2 - 0.886) < 1e-3 and abs(0.886 * MPl_g / 1.93e-5 - 1) < 0.01
assert abs(0.886 * MPl_g * 1.2209e19 / 1e13 / 23.5 - 1) < 0.01
# power counting [2, Eq. 32]
D = lambda L, g: 4 - 2 * g * (L - 1)
assert D(1, 3) == 4 and D(2, 3) == -2 and all(D(L, 3) < 0 for L in range(2, 9))
```

## What it has been checked against
From the rule and the sources; no scorecard cell exists.
- `inverse-square-short-range`: computed; M > 0.013 eV. `ppn-gamma` and the light-bending tests: Φ = Ψ.
- `graviton-spin2`, `graviton-mass`, `gw-speed`: one massless pole with Einstein's residue; a(−k²) = 1 on the light cone, so free gravitational waves are unchanged. **Derived** from the rule.
- `one-loop-gravity`, `two-loop-divergence`: [2, Eq. 32]; not recomputed.
- `tensor-modes`, `cosmological-constant`, black-hole cells: not addressed.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 1 | not met | inputs: M_Pl, Λ, M and a function H; nothing fixes H |
| 2 | partly | one massless helicity-2 pole and no other, at tree level [1]; loops disputed [5] |
| 3 | partly | the static potential, here; nothing else |
| 4 | partly | no light mode besides the graviton, by construction, at tree level |
| 5 | not met | Minkowski only here; linearisation about maximally symmetric backgrounds exists in the literature ([3], its ref. 17, not opened) |
| 6 | partly | the action is invariant; BRST symmetry set up in [2]; given up: locality below 1/M |
| 7 | not met | no account of a hole's states |
| 8 | not met | not derived |
| 9 | partly | no content condition; matter loops not examined |
| 10 | not met | minimal coupling put in |
| 11 | partly | divergences at one loop only [2]; but H is a function, not finitely many inputs |

Against the two frameworks: unlike `zero-action-gravity`, no cutoff, no content condition, and G is an input; unlike `quadratic-gravity-fakeon`, no second pole, so no prescription, no m_χ and no microcausality rule, and also no φ, so no inflation prediction. It is weaker than both on requirement 1.

## How it differs from existing approaches
It is the published theory of [1, 2]; not in `survey/` (no survey of it; the causal-set files that mention non-local operators use a different construction, the retarded d'Alembertian). From asymptotic safety: perturbative, no fixed point. From string theory, which also has exponential form factors [1, after Eq. 19]: no extra states. New here: the entry, the one-per-cent bound, Φ(0) for Modesto's form factor, the no-horizon mass, the link to `proper-time-all-orders`.

## What it predicts
1. The force between two masses falls below Newton's at separations under 2/M, by erfc(Mr/2), with no Yukawa stage and no sign change; a hint of a Yukawa-type departure would favour the other frameworks.
2. No new particle from gravity at any energy.
3. No mass below 0.89 M_Pl²/M has a horizon (linear theory).
With M free over 30 orders, 1 is a bound, not a number: the framework has no prediction at a fixed scale. That is its main weakness.

## What would kill it
1. Loops adding poles: [5] finds "at the quantum level this theory has an infinite amount of massive unphysical states, mostly corresponding to complex poles". If those are states, the framework's reason to exist is gone.
2. The continuation from Euclidean momenta failing to give unitary amplitudes in gravity ([4] is opened at its abstract only).
3. A measured Yukawa-type departure from the inverse-square law.
4. A demonstration that H cannot be fixed by any principle: requirement 1 stays not met.
5. Acausal effects at 1/M in conflict with a measurement, for M near its lower bound.
6. Non-linear solutions with singular horizons below the no-horizon mass.

## Derived, argued, assumed
Derived here: the check block (the erf identity, 0.689, the one-per-cent bound, the no-horizon mass). From sources: the rule, the propagator, power counting. Assumed: 1 to 3 above.

## Sources
1. Biswas, Gerwick, Koivisto & Mazumdar 2012, "Towards singularity and ghost free theories of gravity", arXiv:1110.5249. **Opened** (ar5iv): Eqs. 10, 11, 13, 19 to 21, 27 to 33.
2. Modesto 2012, "Super-renormalizable quantum gravity", arXiv:1107.2403. **Opened** in part: abstract, Eqs. 21, 31, 32, 41, 42.
3. Edholm, Koshelev & Mazumdar 2016, "Behavior of the Newtonian potential for ghost-free gravity and singularity free gravity", arXiv:1604.01989. **Opened** in part: abstract, Eqs. 7 to 10.
4. Briscese & Modesto 2018, arXiv:1803.08827. **Opened**: abstract only.
5. Shapiro 2015, "Counting ghosts in the 'ghost-free' non-local gravity", arXiv:1502.00106. **Opened**: abstract only.
6. In this repository: `proposals/zero-action-gravity/proposal.md`, `proposals/quadratic-gravity-fakeon/proposal.md`, `development/ward-identities.md`, `proposals/proper-time-all-orders/proposal.md`, `proposals/fakeon-black-hole/proposal.md`. Disclosure: I wrote all of them. The project checker and `scripts/trace.py` were not run.
7. Modesto & Rachwał 2014, arXiv:1407.8036. **Opened**: abstract only. Claims a finite extension; not used.
