# The 1/r³ term in the form-factor amplitude: what the vertex and four-scalar form factors must supply

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Draper, Knorr, Ripken & Saueressig 2020 [1] write the gauge-independent amplitude for two distinct scalars exchanging a graviton in terms of the effective action's form factors. Their amplitude is crossed into the static channel and expanded at small momentum transfer t. At t⁰ the logarithm of −t enters only through one combination of two- and three-point form factors, plus the four-scalar form factor:

X = 4 f_CC − f_RR − 3 (f_Ricφφ + f_Ricχχ) − 6 (f_Rφφ / m_φ² + f_Rχχ / m_χ²).

Here each f stands for its coefficient of ln(−t). Relative to the Newtonian term, the 1/r³ coefficient (in V = −(Gm₁m₂/r)[1 + c G/(π r²)]) is c = −(2π/3) X/G, plus the part from f_φ²χ².

The propagator part, 4 f_CC − f_RR, is the rule already in `form-factor-static-combination.md`, rewritten in [1]'s Weyl/R² basis. With [1]'s printed pure-gravity coefficients c₁ = 1/4 and c₂ = 7/20, which are Satz, Codello & Mazzitelli's [2] k = 0 values in that basis, it gives 43/30. The new part is the vertex and contact weights. A flow that computes only f_RR and f_CC can therefore supply only 43/(30π). The other 41/10 − 43/30 = **8/3** must come from the gravity–scalar vertex form factors (weights −3 and −6/m²) and the four-scalar form factor. [1] says the flows had not computed these to the level needed (Sec. 5.4). A footnote in [1] says the one-loop matter terms do not contribute in flat space. If that footnote holds, all 8/3 sits in f_φ²χ².

## Read in the source
- [1], Sec. 2.1, Eq. Gammagrav: Γ_grav = (1/16πG)∫√−g[−R − (1/6) R f_RR(Δ) R + (1/2) C f_CC(Δ) C]; Eq. gamma_scal adds f_Rφφ R φφ and f_Ricφφ R^μν(D_μD_νφ)φ; Eq. gammafc adds the four-point f_φ²χ². The text says the matter action "is one-loop complete, in the sense that it contains all interaction monomials that appear in the one-loop effective action". So the 1PI box, triangle and seagull loops belong to f_φ²χ², and vertex loops belong to f_Rφφ and f_Ricφφ.
- [1], footnote in Sec. 2.1: recasting the one-loop matter interactions of [2] and Ohta 2020 "gives rise to non-minimal couplings of order $\mathcal R^2$ and higher". It adds that "these terms do not contribute to the scattering amplitude in a flat Minkowski background".
- [1], Sec. 3.1, Eq. mixed_amp: the s-channel amplitude (4π/3)[−(1 + s f_Ricφφ)(1 + s f_Ricχχ) G_CC(s){t² − 4tu + u² + 2(m_φ² − m_χ²)²} + ((s + 2m_φ²)(1 + s f_Ricφφ) − 12 s f_Rφφ)((s + 2m_χ²)(1 + s f_Ricχχ) − 12 s f_Rχχ) G_RR(s)], with G_XX(p²) = 1/(p²(1 + p² f_XX)) (App. A). The text says "$\mathcal A^{\phi\chi}_\mans$ does not depend on the gauge fixing parameters". The φχ → φχ amplitude follows by s ↔ t. The contact amplitude A₄ is f_φ²χ² at on-shell arguments (Eq. 4mixed). Conventions (App. B): mostly-minus metric, all momenta ingoing.
- [1], Sec. 5.1, Eq. 1loopgrav: Γ^non-local = (1/32π²)∫√−g[c₁ R ln(Δ/Λ²) R + c₂ C ln(Δ/Λ²) C]. The text says "For pure gravity one has $c_1 = 1/4$ and $c_2 = 7/20$"; with N_s minimal scalars these become 1/4 + N_s/72 and 7/20 + N_s/120.
- [1], Sec. 5.4 (last two paragraphs): flow computations "have not reached the level where the gauge-invariant scattering amplitudes investigated in this work can be studied in detail". Three- and four-point functions have been studied only for "partial momentum dependences".
- [2] (local TeX), Eq. 15: the k = 0 constants of the two form-factor flows are g₁ = 1/60 (R²) and g₂ = 7/10 (Ricci²). These are the values that `form-factor-static-combination.md` reads at [2, Eq. 21].

## Computed here
1. **Static limit of Eq. mixed_amp.** I crossed s ↔ t, set s = (m_φ + m_χ)² (threshold; u from s + t + u = 2m_φ² + 2m_χ²) and gave each form factor a ln(−t) term with its own coefficient. Expanding in t (sympy, `calc.py`):
   - t⁻¹: −16π m_φ²m_χ²/t, the Newtonian term (the brace is 16 m_φ²m_χ² and the R² bracket is 4 m_φ²m_χ², so the weights are −4 G_CC + G_RR);
   - t⁰ ln(−t): (16π/3) m_φ²m_χ² X, with X as in the Claim.

   So A = A_tree[1 − (t/3) X ln(−t) + analytic]. With t = −q², V(q) = V_N(q)[1 + (q²/3) X ln q²], and the Fourier transform of ln q² is −1/(2πr³). This gives the 1/r³ term (2/3) G m₁m₂ X/r³, that is c = −(2π/3) X/G. The sign is fixed relative to the attractive tree term and does not depend on [1]'s overall amplitude convention.
2. **Propagator part = the known rule.** Rewrite [1]'s action in the Ricci²/R² basis, using C² = 2 Ric² − (2/3) R² + Gauss–Bonnet: b_R + b_Ric = (4 f_CC − f_RR)/(96πG). Then 64π G (b_R + b_Ric) = (2/3)(4 f_CC − f_RR), which is `form-factor-static-combination.md`'s combination.
3. **The printed c₁, c₂.** Eq. 1loopgrav against Eq. Gammagrav gives |f_CC| = (c₂/π) ln and |f_RR| = (3c₁/π) ln, with G = 1. The relative sign of the two follows from the normalisations, so |c| = (2/3)(4c₂ + 3c₁) = (120c₂ + 90c₁)/45, the rule of `gravitino-term-needs-off-shell-data.md`. For c₁ = 1/4 and c₂ = 7/20 this is 43/30. These are [2]'s values: 1/60 + (7/10)/3 = 1/4 and (7/10)/2 = 7/20. One minimal scalar adds (2/3)(4/120 + 3/72) = 1/20 = (9/4)/45, the weight in `target-with-massless-matter.md`.
4. **What is left.** 41/10 − 43/30 = 8/3. In the harmonic-gauge table of `proposals/frg-newton-41/proposal.md` the same 8/3 (−8/3 in its sign convention) is split as vertex +7 and box, triangles and seagulls −29/3. In [1]'s variables these sit in f_Ric, f_R (weights −3 and −6/m²) and f_φ²χ². For the coefficient to be mass-independent, f_Ricφφ's log coefficient must be mass-independent and f_Rφφ's must scale as m_φ². The log term of A₄ must scale as m_φ²m_χ².

```check
import math

def amp(t, M, m, kC, kR, rp, rc, sp, sc, Lg):
    # Draper et al. Eq. mixed_amp with s <-> t; each form factor = coefficient * Lg
    s = (M + m) ** 2
    u = 2 * M**2 + 2 * m**2 - s - t
    G = lambda x, f: 1.0 / (x * (1 + x * f))
    fCC, fRR, fRp, fRc, fRP, fRC = kC*Lg, kR*Lg, rp*Lg, rc*Lg, sp*Lg, sc*Lg
    cc = -(1 + t*fRp) * (1 + t*fRc) * G(t, fCC) * (s**2 - 4*s*u + u**2 + 2*(M**2 - m**2)**2)
    rr = ((t + 2*M**2)*(1 + t*fRp) - 12*t*fRP) * ((t + 2*m**2)*(1 + t*fRc) - 12*t*fRC) * G(t, fRR)
    return 4 * math.pi / 3 * (cc + rr)

M, m, t = 3.0, 2.0, -1e-7
pars = dict(kC=0.7, kR=-0.4, rp=0.3, rc=-0.2, sp=1.1, sc=0.5)
# tree term
near(amp(t, M, m, 0, 0, 0, 0, 0, 0, 0) * t, -16 * math.pi * M**2 * m**2, rel=1e-5)
# linear-in-log coefficient at t^0: (A(L=1) - A(L=-1))/2 removes the even-in-L pieces
d = (amp(t, M, m, **pars, Lg=1.0) - amp(t, M, m, **pars, Lg=-1.0)) / 2
X = 4*0.7 - (-0.4) - 3*(0.3 - 0.2) - 6*(1.1/M**2 + 0.5/m**2)
near(d, 16 * math.pi / 3 * M**2 * m**2 * X, rel=1e-4)

# Draper basis -> 64 pi (b_R + b_Ric) = (2/3)(4 kC - kR)
kC, kR = 0.7, -0.4
bR = (-kR / 6 - kC / 3) / (16 * math.pi)
bRic = kC / (16 * math.pi)
near(64 * math.pi * (bR + bRic), (2 / 3) * (4*kC - kR), rel=1e-12)

# printed c1, c2 and the 43/30 piece; SCM basis conversion
from fractions import Fraction as F
c1, c2 = F(1, 4), F(7, 20)
assert F(2, 3) * (4*c2 + 3*c1) == F(43, 30)
assert (120*c2 + 90*c1) / 45 == F(43, 30)
assert F(1, 60) + F(7, 10) / 3 == c1 and F(7, 10) / 2 == c2
assert F(2, 3) * (4*F(1, 120) + 3*F(1, 72)) == F(9, 4) / 45
assert F(41, 10) - F(43, 30) == F(8, 3)
assert F(-47, 3) + 28 - 22 == F(-29, 3) and F(-5, 3) + F(26, 3) == 7 and F(-29, 3) + 7 == F(-8, 3)
```

## What it assumes
- [1]'s amplitude (Eq. mixed_amp), its vertex (App. A) and its statement that the action is one-loop complete. I recomputed neither from the action.
- Form factors whose low-momentum non-analytic part is a single ln(−t) times a constant (or m²) coefficient. Square-root (classical) terms in the four-point function and the infrared-divergent iterated box are not treated; they do not enter the ln(−t) coefficient of the two- and three-point part.
- The static reading: threshold kinematics, heavy masses, Born Fourier transform. These are the same assumptions under which 41/(10π) is defined in the target.
- Argued, not computed: a metric field redefinition h_μν → h_μν + a(Δ)∂_μφ∂_νφ (or a φ²-dependent one) shifts the vertex form factors and the contact form factor together. So only X plus the contact log is scheme-independent, and the split between them (like the harmonic-gauge split) is not physical. A 2022 talk found in the web search (Knorr, CERN Indico) raises field redefinitions for this framework. I did not open it.

## What it leaves open
1. Whether [1]'s footnote holds: do the one-loop matter terms in a background-field computation really leave f_Ricφφ and f_Rφφ without ln(−t) terms in flat space? I did not open Ohta 2020 or [2]'s matter sector. If it holds, an asymptotic-safety calculation of 41/(10π) needs the four-scalar 1PI function with momentum dependence; propagator flows give exactly the 43/(30π) part.
2. Whether any flow after 2020 computes f_Rφφ, f_Ricφφ or f_φ²χ² with ln(−t) resolution. The review Knorr, Ripken & Saueressig 2022 (arXiv:2210.16072) was surfaced by the search but not opened.
3. The sign of [1]'s Eq. 1loopgrav after continuation to Lorentzian ln(−t). Only magnitudes are used in item 3; the relative weights in X do not depend on it.

## Sources
1. Draper, Knorr, Ripken & Saueressig 2020, "Graviton-Mediated Scattering Amplitudes from the Quantum Effective Action", arXiv:2007.04396v1 (JHEP 11 (2020) 136), Secs. 2.1, 3.1, 5.1, 5.4, Apps. A and B. **Opened** (arXiv TeX).
2. Satz, Codello & Mazzitelli 2010, "Low energy Quantum Gravity from the Effective Average Action", arXiv:1006.3808v2, Eq. 15. **Opened** (arXiv TeX, earlier run).
3. Knorr, Ripken & Saueressig 2022, arXiv:2210.16072. **Not opened.**
4. Pending, not on main: jaearl's reading note `sources/notes/2007.04396.md` (task 4697, submission 2197) and source check (task 3538, submission 1612) on [1]. **Not opened** (pending text not read); this file does not depend on them.
5. This repository: `problems/newton-41/partial/form-factor-static-combination.md`, `gravitino-term-needs-off-shell-data.md`, `target-with-massless-matter.md`, `proposals/frg-newton-41/proposal.md`. **Opened.**
