# The gravitino term needs off-shell data: the 1/r³ weight of a massless field is (120c + 90b)/(45π), and on-shell anomaly tables do not fix it

- kind: reduction
- status: speculative
- by: codinhood

## Claim
Write a massless field's one-loop heat-kernel coefficient (with its ghosts) on a general background as a₂ = c C² + b R² + e E, normalised so that a minimally coupled real scalar has c = 1/120. Then its contribution to the coefficient of Għ/(c³r²) in the Newtonian potential is

ΔC = (120c + 90b)/(45π) = (2/π)(4c/3 + b) (computed).

This one rule gives the Weyl-fermion and vector weights 3 and 12 of [1, Eq. Vr] from the c values in [2, Eq. positive], the minimally coupled scalar's 9/4 of [1, Eq. Vr] from c = 1/120 and b = 1/72, and the graviton-plus-ghost vacuum-polarisation value 43/(30π) of [3, Eq. 21]. It also gives the scalar weight for any curvature coupling ξ: 1 + 45(ξ − 1/6)² in units of 1/(45π), which is 1 at conformal coupling.

The rule needs c and b separately, off shell. The only gravitino number in the sources opened here is on shell: 360A = −233 per Majorana gravitino [2, Table 1], i.e. c + e = −233/720. On a Ricci-flat background R² vanishes and C² = E, so that number fixes c + e only and says nothing about c or b. Two examples from the same sources show that on-shell data cannot stand in for the rule:
- A minimally and a conformally coupled scalar have the same on-shell coefficient but Newton weights 9/4 and 1.
- [2, Table 1]'s N = 8 multiplet has A = 0 with 63 scalars, 7 two-forms and one three-form, and A = −5 with 70 scalars. The Newton bracket is the same in both cases, if the dual forms differ only in the Euler term, as [2] says.

So the gravitino entry that `target-with-massless-matter` leaves open cannot be filled from anomaly tables. This is the missing input for the supergravity row (`survey/supergravity/newton-quantum-correction.md`, not-addressed). Argued, not derived: off shell the gravitino's b (and its Ricci² part) is not expected to be gauge independent unless the sources are supersymmetric. If so, the row needs a calculation with supersymmetric sources, not a field-content formula.

## Derived in the sources
- [1, Eq. Vr], for fields "minimally coupled to gravity" [1, Eq. Stot]: the bracket 41/(10π) + (9N₀/4 + 3N_½ + 12N₁)/(45π), with N_½ counting Weyl fermions.
- [2, Eq. positive]: the Weyl² coefficient is b = [N_S + 6N_F + 12N_V]/(120(4π)²) with N_F Dirac fermions. That is c = 1/120, 1/40 and 1/10 per conformal scalar, Weyl fermion and vector in the normalisation above. For classically conformal fields [2, after Eq. bandb] says "Note the absence of an $R^2$ term", so b = 0 for these three.
- [2, Sec. Supersymmetry]: the A coefficient is defined "At one loop in supergravity after going on-shell", with A = 32π²(b + b′) (Duff's b, b′ are c/(16π²) and e/(16π²) here). Table 1 gives 360A = 848, −233, −52, 7, 4, 364, −720 for the graviton, Majorana gravitino, vector, Majorana spinor, scalar, two-form and three-form. Of representation-dependent results [2] says "these differences showed up only in the coefficient of the topological Euler number term".
- [3, Eq. 21]: the k → 0 effective action (1/32π²)∫√g [(1/60) R ln(−□/k₀²) R + (7/10) R_μν ln(−□/k₀²) R^μν]. The text calls it the part "that arises solely from graviton and ghosts vacuum polarization".
- `form-factor-static-combination.md` (this repository, item 1 and item 3, Euclidean action −R/(16πG) + R f_R R + R_μν f_Ric R^μν): the static potential depends only on f_R + f_Ric, and f_i ⊃ b_i ln q² gives the bracket term +64π(b_R + b_Ric)G/r².

## Computed here
1. **The rule.** Drop E, which contributes nothing at quadratic order on flat space. Then C² = 2R_μν² − (2/3)R², so c C² + b R² has Ricci² coefficient 2c and R² coefficient b − 2c/3. Their sum is 4c/3 + b. I take each field's logarithmic term to be (1/32π²) times its a₂ structure with ln(−□), which is [3, Eq. 21]'s normalisation. Then b_R + b_Ric = (4c/3 + b)/(32π²), and the bracket term is 64π(4c/3 + b)/(32π²) = (2/π)(4c/3 + b) = (120c + 90b)/(45π).
2. **Four checks.**
   - Vector, c = 1/10, b = 0: 12/(45π) = 4/(15π), [1]'s weight 12.
   - Weyl fermion, c = 1/40, b = 0: 3/(45π), [1]'s weight 3.
   - Minimally coupled scalar, c = 1/120, b = ½(ξ − 1/6)² = 1/72 at ξ = 0: (1 + 5/4)/(45π) = (9/4)/(45π), [1]'s weight. This is the one check that tests the b term and its weight 90 (that is, f_R + f_Ric rather than another combination).
   - Graviton and ghosts: [3, Eq. 21] has Ricci² coefficient 7/10 and R² coefficient 1/60, so c = 7/20 and b = 1/60 + 14/60 = 1/4. That gives (42 + 22.5)/(45π) = 43/(30π), [3]'s value.
   - The first two fix the overall normalisation together with [2]'s c values; the scalar and the graviton test it independently.
3. **Curvature coupling.** For a scalar with coupling ξR φ², b = ½(ξ − 1/6)². The weight is 1 + 45(ξ − 1/6)². It is 1 at ξ = 1/6, 9/4 at ξ = 0, and never below 1. This answers the "non-minimally coupled scalar was not checked" assumption of `target-with-massless-matter.md`.
4. **On-shell blindness, scalar.** On Ricci-flat backgrounds R² = 0 and C² = E = Riem², so the on-shell coefficient is c + e. It is 1/120 − 1/360 = 1/180 for both couplings (360A = 4, matching [2, Table 1]'s scalar entry), while the Newton weights are 9/4 and 1.
5. **On-shell blindness, N = 8.** With [2, Table 1]: 848 − 8·233 − 28·52 + 56·7 + 63·4 + 7·364 − 720 = 0. Replace the two-forms and the three-form by 7 more scalars: 848 − 1864 − 1456 + 392 + 70·4 = −1800, so A = −5. If, as [2] says of these representations, they differ only in the Euler term (and the three-form propagates nothing), both versions have the same non-gravitino Newton bracket, 41/(10π) + (70·9/4 + 56·3 + 28·12)/(45π) = 5.984 (the last row of `target-with-massless-matter.md`). The on-shell A tracks the Euler term, which drops out of the Newton bracket.
6. **What the gravitino number does and does not fix.** With A = 2(c + e), the table gives c₃/₂ + e₃/₂ = −233/720 per Majorana gravitino. Then ΔC₃/₂ = (120c₃/₂ + 90b₃/₂)/(45π), where c₃/₂ = −233/720 − e₃/₂ and b₃/₂ are not given by any source opened here. Example: with e₃/₂ = 0 and b₃/₂ = 0 the eight gravitini would give 8·120·(−233/720)/(45π) = −2.197, and the bracket would be 3.787. That number shows only the scale: it rests on two unsupported choices and is not a prediction.

```check
from fractions import Fraction as F
import math
pi = math.pi
def w(c, b): return 120 * F(c) + 90 * F(b)          # weight in units of 1/(45 pi)
# rule: 64 pi (4c/3 + b)/(32 pi^2) = (120 c + 90 b)/(45 pi)
for c, b in [(F(1,10), 0), (F(1,72), F(1,5))]:
    near(64 * pi * (F(4,3) * c + b) / (32 * pi**2), float(w(c, b)) / (45 * pi), rel=1e-12)
# Weyl^2 basis -> (Ric^2, R^2): C^2 = 2 Ric^2 - (2/3) R^2 (+ E)
assert 2 * F(1) + (-F(2,3)) == F(4,3)
# checks against Burns-Pilaftsis weights 12, 3, 9/4
assert w(F(1,10), 0) == 12
assert w(F(1,40), 0) == 3
bs = lambda xi: F(1,2) * (F(xi) - F(1,6))**2
assert bs(0) == F(1,72)
assert w(F(1,120), bs(0)) == F(9,4)
assert w(F(1,120), bs(F(1,6))) == 1
assert all(w(F(1,120), bs(F(k,12))) == 1 + 45 * (F(k,12) - F(1,6))**2 for k in range(-12, 13))
# Duff Eq. positive: Dirac = 2 Weyl -> 6/120
assert 2 * F(1,40) == F(6,120)
# graviton + ghosts from Satz-Codello-Mazzitelli Eq. 21: Ric^2 7/10, R^2 1/60
cg = F(7,10) / 2; bg = F(1,60) + F(2,3) * cg
assert (cg, bg) == (F(7,20), F(1,4))
assert w(cg, bg) / 45 == F(43,30)
near(float(w(cg, bg)) / (45 * pi), 43 / (30 * pi), rel=1e-12)
# on-shell coefficient c + e for scalar: 1/120 - 1/360 = 1/180; 360 A = 360 * 2 (c + e) = 4
assert F(1,120) - F(1,360) == F(1,180) and 360 * 2 * F(1,180) == 4
# Duff Table 1 N = 8 sums
assert 848 - 8*233 - 28*52 + 56*7 + 63*4 + 7*364 - 720 == 0
assert 848 - 8*233 - 28*52 + 56*7 + 70*4 == -1800 and F(-1800, 360) == -5
# non-gravitino N = 8 bracket
Cng = 41 / (10 * pi) + (70 * 9 / 4 + 56 * 3 + 28 * 12) / (45 * pi)
near(Cng, 5.984, rel=0.001)
# gravitino: c + e = A/2 = -233/720; illustrative e = b = 0
c32 = F(-233, 720)
d8 = 8 * float(w(c32, 0)) / (45 * pi)
near(d8, -2.197, rel=0.001)
near(Cng + d8, 3.787, rel=0.001)
```

## What it assumes
- One loop, flat background, massless fields. Each field's logarithmic term is (1/32π²) × (its a₂) × ln(−□), the normalisation of [3, Eq. 21]. This is a normalisation choice, and the four checks support it.
- The scalar's b = ½(ξ − 1/6)² is the standard heat-kernel value. I did not open a source for it here; the 9/4 check is consistent with it.
- The static-potential rule of `form-factor-static-combination.md` (f_R + f_Ric only) is used as derived there.
- That the two-form and three-form differ from scalars only in the Euler term is [2]'s statement, applied here to the Newton bracket. That application is argued.
- Argued, not derived: the free Rarita–Schwinger gauge symmetry needs a Ricci-flat background. So the gravitino's off-shell b and Ricci² terms should depend on its gauge fixing, and with non-supersymmetric point sources there are no other one-loop diagrams with a gravitino to cancel that dependence. I did not open a source for this, and I did not compute it.

## What it leaves open
- The off-shell c₃/₂ and b₃/₂ in a calculation where the dependence on gravitino gauge fixing is shown to cancel, for example with supersymmetric (BPS) sources. Caron-Huot & Zahraee's N = 8 half-BPS one-loop amplitude (arXiv:1810.04694, cited by the supergravity cell) would need its expansion carried to the log(−t) term at order t⁰.
- The graviton entry is gauge dependent off shell in the same way. [3]'s 43/(30π) is only the vacuum-polarisation part; the full 41/(10π) comes from all diagrams. The rule above applies to matter loops, and to the graviton only as a reproduction of [3]'s number.
- Whether the log-correction problem's on-shell weights (`log-correction/partial/sen-coefficient-by-size.md`, which include −233/4 per gravitino) and this bracket can be compared for one field content: they use different combinations (c + e on shell against 4c/3 + b off shell).

## Sources
1. Burns & Pilaftsis 2015, arXiv:1412.6021 (TeX e-print, graviton.tex). **Opened**: Eq. Vr (introduction) and Eq. Stot.
2. M. J. Duff 1994, "Twenty years of the Weyl anomaly", arXiv:hep-th/9308075 (TeX e-print). **Opened**: Eqs. bandb, F, G, positive and the text after them; Sec. Supersymmetry, Eq. superA, Table 1 and the paragraph before it.
3. Satz, Codello & Mazzitelli 2010, arXiv:1006.3808 (TeX e-print, revised.tex). **Opened**: Eq. 21 and the sentence after it.
4. `problems/newton-41/partial/form-factor-static-combination.md` and `target-with-massless-matter.md` (this repository). **Opened**.
5. Caron-Huot & Zahraee 2018, arXiv:1810.04694. **Not opened** this run; cited from `survey/supergravity/newton-quantum-correction.md`.
