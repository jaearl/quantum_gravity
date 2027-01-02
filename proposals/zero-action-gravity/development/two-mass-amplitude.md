# zero-action-gravity: the two-mass amplitude at leading order in 1/N: the logarithm is (N₂/15)A₂ + (S/18)T₁T₂, there is no 1/√(−t) term at this order, and the metric's loop would add 41/5

- framework: zero-action-gravity, revision 6
- constraint cells: `one-loop-gravity`, `newton-quantum-correction`
- task: 3772
- author: jaearl, 6 December 2026

## Result

1. **The amplitude.** For two scalars of masses m₁, m₂ exchanging the induced propagator (matter loops resummed), with t the momentum transfer squared,

   ℳ(s, t) = (8πG/t) [A₂(s, t)/D₂(t) + A₀(t)/D₀(t)],  A₂ = T₁·T₂ − ⅓T₁T₂,  A₀ = −⅙T₁T₂,

   T₁·T₂ = ½(s − Σ)² + ½(s + t − Σ)² + tΣ, T_i = 2m_i² + t, Σ = m₁² + m₂². Dividing by 4m₁m₂ gives the amplitude in the normalisation of [1].
2. **Its non-analytic part** at small |t|:

   ℳ ⊃ G² [(N₂/15) A₂ + (S/18) T₁T₂] ln(−t).

   In the static limit this is G²m₁m₂ (2N₂/45 + S/18) ln q², and the potential is V = −(Gm₁m₂/r)[1 + c Għ/(r²c³)] with c = N₂/(45π) + S/(36π).
3. **For the two contents:**

   | | N₂ | S | coefficient of G²m₁m₂ ln q² | c | general relativity [1] |
   |---|---|---|---|---|---|
   | 70 hidden scalars | 362 | 74 | 20.2 | 3.21 | all graviton diagrams: 41/5 = 8.2, c = 41/(10π) = 1.305 |
   | Higgs ξ = −2.15 | 292 | 772.8 | 55.9 | 8.90 | of which vacuum polarisation: 43/15, c = 43/(30π) |

   Per species: a minimal scalar gives c = 1/(20π), a Weyl fermion 1/(15π), a vector 4/(15π). The graviton's own vacuum polarisation is worth 28.7 minimal scalars.
4. **No 1/√(−t) term at this order.** The leading order in 1/N is one exchange; its only non-analytic terms are powers of t ln(−t). The classical term of general relativity, 3G(m₁ + m₂)/r, comes from diagrams with two exchanges. It is of order 1/N², but it is classical and not small: for two solar masses at 1 AU it is 5.9 × 10⁻⁸, the logarithm 3.7 × 10⁻⁹². The 1/N counting does not order the terms by size.
5. **What the metric's own loop would add.** If the induced action's low-momentum vertices are Einstein's, the diagrams of [1] apply and add 41/5 to the coefficient of G²m₁m₂ ln q²: c becomes 4.52 or 10.2. That is 41% and 15% of the matter term, so the 1/N correction to this coefficient is not small for either content. Not computed here.
6. **Verdict.** This is the calculation named in `scorecard/one-loop-gravity.md` under "Up to partial". I recommend the cell's reviewers consider consistent → partial; I do not move it. `newton-quantum-correction`: the framework's value of the 1/r³ coefficient at leading order is 3.21 or 8.90, not 1.305; no measurement distinguishes them.

## Conventions

- Signature (+, −, −, −); ħ = c = 1; t = (p₁ − p₁′)² < 0, s = (p₁ + p₂)²; q² = −t in the static limit.
- T_μν(p, p′) = p_μp′_ν + p_νp′_μ − η_μν(p·p′ − m²) for each scalar (minimal coupling of the external particles).
- D₂ = 1 − (N₂Gq²/120π) L, L = ln(1/q²ℓ²) + κ̄ (proposal, "The propagator"); D₀ = 1 − (SGq²/24π) ln(q²ℓ²) + …, S = Σ(1 − 6ξ)² over scalars (`development/static-potential.md`, Conventions, with G = 12πℓ²/(N₁ − g)). The spin-0 factor is conditional on that mode propagating under the unimodular rule, as there.
- N₂ = N_s + 3N_w + 12N_v. Contents: (74, 48, 12) with ξ = 0, N₁ − g = 58; (4, 48, 12) with ξ = −2.15, N₁ − g = 39.6.
- Potential from the amplitude as in [1]: V(r) = ∫d³q/(2π)³ e^{iq·r} ℳ/(4m₁m₂), with ∫d³q/(2π)³ e^{iq·r} ln q² = −1/(2πr³).
- All species are taken massless in the loops (the logarithm of a species of mass m stops at q ≈ m).

## Calculation

**Step 1: one exchange between conserved sources.** The dressed propagator between conserved sources is (8πG/q²) times the spin-2 projection over D₂ plus the spin-0 projection over D₀; for D₂ = D₀ = 1 the bracket is T₁·T₂ − ½T₁T₂, Einstein's. The contractions follow from p₁·p₁′ = m₁² − t/2, p₁·p₂ = (s − Σ)/2, p₁·p₂′ = (s + t − Σ)/2. The check block builds the tensors for on-shell momenta and confirms the closed forms, and the static weights 4/3 and −1/3 used in `static-potential.md`.

**Step 2: the logarithm.** 1/D₂ − 1 = (N₂Gq²/120π)(ln(1/q²ℓ²) + κ̄) + O(G²q⁴ln²). Multiplying by 8πG A₂/t with t = −q² gives (N₂G²/15) A₂ ln(q²ℓ²) plus a constant, which is a contact term. For spin 0, 1/D₀ − 1 = (SGq²/24π) ln(q²ℓ²), and A₀ = −⅙T₁T₂ gives (SG²/18) T₁T₂ ln(q²ℓ²). The check block evaluates the exact factors at q² = 10⁻⁶ and 10⁻⁷ and recovers both coefficients to 10⁻³. The cutoff ℓ enters only the constant.

**Step 3: static limit.** A₂ → (8/3)m₁²m₂², T₁T₂ → 4m₁²m₂². Dividing by 4m₁m₂: G²m₁m₂ ln q² [(N₂/15)(2/3) + S/18]. The Fourier transform gives c = (2N₂/45 + S/18)/(2π). In units of ℓ this is 2(2N₂/15 + S/6)/(N₁ − g) = 2.09 and 8.47, the leading terms of `static-potential.md`; in units of G it is the 3.21 of the proposal's `newton-quantum-correction` line. So the static files are the t → 0, s → (m₁ + m₂)² corner of Result 1.

**Step 4: against general relativity.** [1] finds for the vacuum-polarisation diagrams 43/15 G²m₁m₂ log q², that is −(43/30) m₁m₂G²/(πr³) in the potential, and for the sum of all diagrams the potential with 3G(m₁ + m₂)/r and (41/10π) Għ/r² [1, Secs. 3.6, 4]. The same normalisation is used here, so matter's 2N₂/45 + S/18 stands beside the graviton's 43/15 for the same diagram, and beside 41/5 for all of them.

**Step 5: what is of which order.** With G ∝ 1/N: one exchange is of order 1/N; each matter bubble on it costs GN, of order one, and is summed in D₂, D₀; a second exchange between the two masses costs another 1/N. The classical term and the 41/5 are both of that second order. The first is enhanced by m/√(−t) and dominates at any macroscopic separation.

```check
import numpy as np
from math import pi, log, gamma, sqrt
eta = np.diag([1.0, -1, -1, -1]); dot = lambda a, b: a @ eta @ b
def T(p, pp, m): return np.outer(p, pp) + np.outer(pp, p) - eta * (dot(p, pp) - m * m)          # T_{mu nu}, indices down via eta below
def kin(m1, m2, pcm, th):                          # centre-of-mass momenta, scattering angle th
    E1, E2 = sqrt(m1 * m1 + pcm * pcm), sqrt(m2 * m2 + pcm * pcm); n = np.array([np.sin(th), 0, np.cos(th)])
    p1, p2 = np.array([E1, 0, 0, pcm]), np.array([E2, 0, 0, -pcm]); q1, q2 = np.array([E1, *(pcm * n)]), np.array([E2, *(-pcm * n)])
    return p1, q1, p2, q2
def A20(m1, m2, pcm, th):
    p1, q1, p2, q2 = kin(m1, m2, pcm, th); T1, T2 = T(p1, q1, m1), T(p2, q2, m2)
    lo = lambda X: eta @ X @ eta; TT = np.einsum('ab,ab->', lo(T1), T2); t1, t2 = np.einsum('ab,ab->', eta, T1), np.einsum('ab,ab->', eta, T2)
    s, t = dot(p1 + p2, p1 + p2), dot(p1 - q1, p1 - q1)
    return TT - t1 * t2 / 3, -t1 * t2 / 6, s, t, TT, t1, t2
# Step 1: the contractions in closed form
for m1, m2, pcm, th in ((1.0, 2.5, 0.7, 0.9), (0.3, 0.3, 2.0, 2.4)):
    A2, A0, s, t, TT, t1, t2 = A20(m1, m2, pcm, th); Sg = m1 * m1 + m2 * m2
    assert near(TT, 0.5 * (s - Sg)**2 + 0.5 * (s + t - Sg)**2 + t * Sg, rel=1e-12) and near(t1, 2 * m1 * m1 + t, rel=1e-12) and near(t2, 2 * m2 * m2 + t, rel=1e-12)
A2, A0, s, t, TT, t1, t2 = A20(1.0, 2.5, 1e-6, 0.5)        # static limit: weights 4/3 and -1/3 of 4 pi G m1 m2 / Q^2
assert near(2 * A2 / (4 * 1.0 * 2.5)**1 / (1.0 * 2.5), 4 / 3, rel=1e-9) and near(2 * A0 / (4 * 2.5) / 2.5, -1 / 3, rel=1e-9)
# Step 2: the logarithm's coefficient from the dressed factors
def coeffs(N2, S, N1g):
    c2, c0 = N2 / 15, S / 18                       # M contains G^2 [c2 A2 + c0 T1 T2] ln(-t), relativistic normalisation
    static = c2 * (2 / 3) + c0                     # coefficient of G^2 m1 m2 ln Q^2 after dividing by 4 m1 m2
    return static, static / (2 * pi), 2 * (2 * N2 / 15 + S / 6) / N1g
# check of c2 against D2 = 1 - (N2 G Q^2 / 120 pi) L, L = ln(1/q) + kappa: (8 pi G / t) A2 (1/D2 - 1) at small |t|
G, N2, kap, ell = 1e-3, 362, 2.0, 1.0
for Q2 in (1e-6, 1e-7):
    D2 = 1 - N2 * G * Q2 / (120 * pi) * (log(1 / (Q2 * ell**2)) + kap)
    lead = (8 * pi * G / (-Q2)) * (1 / D2 - 1)     # per unit A2
    assert near(lead, (N2 * G * G / 15) * (log(Q2) - kap), rel=1e-3)
for Q2 in (1e-6, 1e-7):                            # spin 0: D0 = 1 - (S G Q^2 / 24 pi) ln q + ...
    S_ = 74; D0 = 1 - S_ * G * Q2 / (24 * pi) * log(Q2 * ell**2)
    lead = (8 * pi * G / (-Q2)) * (1 / D0 - 1)     # per unit A0 = -T1 T2 / 6
    assert near(lead * (-1 / 6), (S_ * G * G / 18) * log(Q2), rel=1e-3)
# Fourier transform of ln q^2 in three dimensions: -1/(2 pi r^3), from that of q^{2 nu}
ft = lambda nu: 4**nu * gamma(1.5 + nu) / (pi**1.5 * gamma(-nu))
assert near((ft(1e-6) - ft(-1e-6)) / 2e-6, -1 / (2 * pi), rel=1e-5)
# Step 3: the contents and general relativity
SA, VA, lA = coeffs(74 + 3 * 48 + 12 * 12, 74, 58); SB, VB, lB = coeffs(4 + 3 * 48 + 12 * 12, 4 * (1 + 6 * 2.15)**2, 39.6)
assert near(SA, 20.2, rel=0.005) and near(VA, 3.21, rel=0.005) and near(lA, 2.09, rel=0.005)
assert near(SB, 55.9, rel=0.005) and near(VB, 8.90, rel=0.005) and near(lB, 8.47, rel=0.005)
assert near(coeffs(1, 1, 1)[0], 1 / 10, rel=1e-12) and near(coeffs(1, 1, 1)[1], 1 / (20 * pi), rel=1e-12) and near(coeffs(12, 0, 1)[1], 4 / (15 * pi), rel=1e-12)
assert near(coeffs(3, 0, 1)[1], 1 / (15 * pi), rel=1e-12)
gr_total, gr_vp = 41 / 5, 43 / 15                   # coefficients of G^2 m1 m2 ln q^2 in general relativity: all diagrams; vacuum polarisation alone
assert near(gr_total / (2 * pi), 41 / (10 * pi), rel=1e-12) and near(41 / (10 * pi), 1.305, rel=1e-3) and near(gr_vp / (2 * pi), 43 / (30 * pi), rel=1e-12)
assert near(gr_vp / 0.1, 28.7, rel=0.005) and near(gr_total / SA, 0.41, abs=0.005) and near(gr_total / SB, 0.147, abs=0.002)
assert near(VA + 41 / (10 * pi), 4.52, abs=0.01) and near(VB + 41 / (10 * pi), 10.2, abs=0.05)
assert near(362 / (45 * pi), 2.56, abs=0.005) and near(74 / (36 * pi), 0.65, abs=0.005) and near(292 / (45 * pi), 2.07, abs=0.005) and near(772.84 / (36 * pi), 6.83, abs=0.005)
# sizes: the logarithm against the classical term for two solar masses at 1 AU, and at 1 fm for two protons
lP, GM_c2, AU = 1.616e-35, 1477.0, 1.496e11
assert near(VA * (lP / AU)**2, 3.7e-92, rel=0.05) and near(3 * 2 * GM_c2 / AU, 5.9e-8, rel=0.02)
```

## What it changes

- **`scorecard/one-loop-gravity.md`**: see Result 6. The cell's remark that the metric's logarithm is "about 12%" of matter's refers to the C² divergence; for the two-mass amplitude the ratio is 41% or 15% (Result 5).
- **`scorecard/newton-quantum-correction.md`** and the proposal's line on it: the number 3.21 is confirmed and now has its relativistic form and its split into spin 2 (2.56) and spin 0 (0.65); for the Higgs option 2.07 and 6.83.
- **`development/static-potential.md`**: unchanged; its leading terms are reproduced.
- No requirement row moves. No kill condition is touched.

## What was tried and not done

- Not done: the diagrams with two exchanges in this framework (the classical term and the metric's 41/5). They need the induced three-point vertex; that it equals Einstein's at low momentum is expected from the induced action and is not computed here.
- Not done: massive species in the loops; the top quark, W, Z and Higgs stop contributing below their masses, so at laboratory distances N₂ and S are those of the light species only. The table is the all-massless value the proposal quotes.
- Not done: external particles other than minimal scalars; spin-dependent terms.
- The O(G³q²ln²q²) terms of 1/D are not extracted.
- The individual box, triangle and vertex results of [1] were not re-derived; only the vacuum-polarisation value and the total are used.

## Sources

1. Bjerrum-Bohr, Donoghue & Holstein 2002, "Quantum gravitational corrections to the nonrelativistic scattering potential of two masses", arXiv:hep-th/0211072. **Opened** (TeX source): Sec. 2 (definition of the potential), Sec. 3.6 (vacuum polarisation), Sec. 4 (the result).
2. `proposals/zero-action-gravity/proposal.md` ("The propagator"; the cell lines); `development/static-potential.md` (codinhood); `scorecard/one-loop-gravity.md`.
