# Sen's coefficient for pure gravity and for the Standard Model, by the size of the hole

- kind: literature
- status: speculative
- by: codinhood

## Claim
For a Schwarzschild hole of size a (A_H ∝ a²), the Euclidean method gives ln Z a term C_local ln a, with C_local = (1/90)(2n_S − 26n_V + 7n_F − (233/2)n_{3/2} + 424) [1, Eq. 1.2]. Pure gravity gives 212/45. With every Standard Model field counted as massless and free, and one graviton, it is 16/5 if the neutrinos have right-handed partners [3] and 37/12 if not (computed). Which fields count is disputed. By [1] and [2], massive fields do not contribute, so the fields that count are those light compared with 1/a and the number depends on the hole's mass: 199/45 for any astrophysical hole (graviton and photon), and the all-massless value only below about 8 × 10⁸ kg. [3] says instead that a mass leaves the logarithmic term unchanged, which would give the all-massless value at every size. The coefficient is positive in every window computed. The entropy's coefficient is C_local − k, with k = 1, 0 or 3 by ensemble [1, Eqs. 3.12, 3.16, 3.21]. The step from massless to light compared with 1/a is argued, not derived.

## The formula (from [1], opened)
- n_S, n_V, n_F, n_{3/2} are massless scalars, vectors, **Dirac** fields and spin-3/2 fields, "all minimally coupled to gravity without any other interactions"; "The last term 424 is the contribution from the graviton loop." [1, after Eq. 1.2]
- The same formula holds for a rotating hole [1, after Eq. 2.35], which counts one Maxwell field with gravity: 398 = 424 − 26.
- Entropy, defined as states per unit mass: S = S_BH + (C_local − k) ln a, with k = 1 at fixed J₃ (microcanonical), 0 summed over angular momenta, 3 for rotationally invariant states [1, Eqs. 3.12, 3.16, 3.21, at D = 4]. Since ln a = ½ ln A_H + constant, the coefficient of ln A_H is (C_local − k)/2.
- [3, Eq. 4] gives the same field weights as s₀ = (1/45)(N₀ + (7/2)N_{1/2} − 13N₁ − (233/4)N_{3/2} + 212N₂ + …), the coefficient of ln r₊; s₀ is C_local, without the ensemble term k.

## Which fields count (argued)
[1, Sec. 1] cites [2] for the statement that "neither massive fields nor higher derivative corrections to the action can affect the logarithmic correction to the entropy". [2, Sec. 2] shows why, for a scalar on an extremal hole's near-horizon geometry: the mass inserts e^{−m²s} into the heat-kernel integral [2, Eq. 2.25], so "a massive scalar whose mass is of the order of string scale does not give any contribution to the entropy proportional to" ln a², while for m² = c/a² "the actual contribution will depend on the mass of the scalar". I carry this over to Schwarzschild as a rule: a field of mass m counts as massless when m ≪ ħ/(c r_s) and not at all when m ≫ ħ/(c r_s); between the two the coefficient is not a pure number. [2] did the calculation for an extremal hole, so the transfer is my step, and [3] takes the opposite view (see "What is disputed"). In terms of the hole: a field's window opens below M = M_Pl²/(2m), where the Hawking temperature is mc²/(4πk_B) (computed).

## The table (computed from Eq. 1.2)
A Weyl or Majorana field is counted as half a Dirac field. That is my conversion; [1] gives no such weight, and [3]'s count of 48 Weyl fields as "24 fermions" agrees with it.

| Window (hole mass) | Massless fields counted | C_local | k = 1 | k = 0 | k = 3 |
|---|---|---|---|---|---|
| pure gravity | graviton | 212/45 = 4.711 | 3.711 | 4.711 | 1.711 |
| M ≫ 3 × 10²¹ kg (every astrophysical hole) | graviton, photon | 199/45 = 4.422 | 3.422 | 4.422 | 1.422 |
| the same, if the lightest neutrino is massless | + 1 Weyl | 803/180 = 4.461 | 3.461 | 4.461 | 1.461 |
| 3 × 10¹⁴ kg ≪ M ≪ 3 × 10²¹ kg | + 3 Majorana neutrinos | 817/180 = 4.539 | 3.539 | 4.539 | 1.539 |
| the same, Dirac neutrinos | + 3 Dirac neutrinos | 419/90 = 4.656 | 3.656 | 4.656 | 1.656 |
| M ≪ 8 × 10⁸ kg, no right-handed neutrinos | 4 scalars, 12 vectors, 45 Weyl | 37/12 = 3.083 | 2.083 | 3.083 | 0.083 |
| M ≪ 8 × 10⁸ kg, with right-handed neutrinos | 4 scalars, 12 vectors, 48 Weyl | 16/5 = 3.200 | 2.200 | 3.200 | 0.200 |

- The last row is [3]'s value: the Standard Model "contains 24 fermions, 12 gauge bosons and 4 scalars (a complex doublet)", giving 16/5 with one graviton; "Note that without the graviton this value would be negative", −68/45 [3, after Eq. 12]. Recomputed below.
- The neutrino edge uses m = 0.05 eV; the electron edge 0.511 MeV; the last edge the top quark, 172.7 GeV. These masses are standard values I did not open a source for. They set where the edges are, not any coefficient. A lightest neutrino lighter than 7 × 10⁻¹¹ eV counts as massless for a hole of one solar mass (computed).
- Not computed: the windows between 8 × 10⁸ kg and 3 × 10¹⁴ kg. There the electron, muon, pions and then quarks and gluons enter, charged or strongly coupled, and Eq. 1.2's condition of no other interactions fails.
- The Higgs field's coupling ξφ²R does not matter: the scalar's term "is the same for any value of non-minimal coupling" [3, after Eq. 4].
- Counting the fields that are massless in the Lagrangian of the minimal Standard Model (photon, 8 gluons, 3 Weyl neutrinos) gives 401/180 = 2.228. No hole sees this content: gluons are confined at any size above about 10⁻¹⁵ m.

## What is disputed
**Do massive fields count?** [3], around its Eqs. 11–12, says a mass adds terms to the entanglement entropy that are absorbed in the renormalised Newton constant, and then: "However, the logarithmic term in the entropy remains unchanged." Its reason is that in the logarithmically divergent terms the mass can enter only through m²R, which renormalises G. It allows finite terms f(r₊m) "which grow slower than logarithm" and adds: "Exact form of those terms is not yet known and is to be determined." On this reading every field counts whatever its mass, the windows above do not exist, and the coefficient is 16/5 or 37/12 for every hole. The two statements are not about quite the same quantity (my reading): [3]'s logarithm is the divergent ln ε, whose coefficient cannot depend on m, and its ln r₊ "is then restored by the dimensionality arguments", which presumes no other length; with a mass, ln ε could pair with ln m instead. [2]'s Eq. 2.25 computes the dependence on a directly, for an extremal hole. I found no calculation that settles it for Schwarzschild. The table follows [1] and [2]; if [3] is right, only its last two rows apply.

**Higher loops.** [1, Sec. 2.5] argues that higher loops do not change the coefficient "as long as the massless fields are kept massless and minimally coupled to gravity". [3] accepts this for gravity ("This is valid for a theory with a dimensionful coupling constant such as quantum gravity.") and finds corrections from dimensionless couplings: at two loops s₀ = s₀^free − (1/16π²)[g²((2/9)C₂^A − (7/72)C₂^ψ − (1/18)C₂^φ)N₁ + (1/96)Tr Y²] [3, Eq. 19]. For the QCD sector alone with six flavours the bracket is g² × 8/12; at α_s = 0.118 (a standard value, not opened) the shift is −0.006 (computed), against 16/5. [3] does not evaluate the whole Standard Model: that "requires a more careful analysis including the actual values of all couplings involved". So the two small-hole rows hold for free fields and carry an uncomputed correction; the two astrophysical rows contain only a graviton and a photon with nothing light to couple to.

One web search (6 December 2026) for criticism of [1]'s Schwarzschild result found none beyond [3]; it found a 2023 paper by Anupam, Athira, Chowdhury and Sen (arXiv:2306.07322) described as a test of the procedure, not opened.

```check
from fractions import Fraction as F
C = lambda nS=0, nV=0, nF=F(0), n32=0: F(1, 90) * (2*nS - 26*nV + 7*F(nF) - F(233, 2)*n32 + 424)
W = F(1, 2)                                   # a Weyl or Majorana field as half a Dirac field
rows = {
    "gravity":      (C(),                         F(212, 45)),
    "g+photon":     (C(nV=1),                     F(199, 45)),
    "g+ph+1Weyl":   (C(nV=1, nF=W),               F(803, 180)),
    "g+ph+3Maj":    (C(nV=1, nF=3*W),             F(817, 180)),
    "g+ph+3Dirac":  (C(nV=1, nF=3),               F(419, 90)),
    "SM no nuR":    (C(nS=4, nV=12, nF=45*W),     F(37, 12)),
    "SM with nuR":  (C(nS=4, nV=12, nF=48*W),     F(16, 5)),
    "Lagrangian":   (C(nV=9, nF=3*W),             F(401, 180)),
}
for name, (got, stated) in rows.items():
    assert got == stated, name
assert all(got > 0 for got, _ in rows.values())
# the table's decimals, and the three ensembles
for got, dec in [(F(212, 45), 4.711), (F(199, 45), 4.422), (F(803, 180), 4.461), (F(817, 180), 4.539),
                 (F(419, 90), 4.656), (F(37, 12), 3.083), (F(16, 5), 3.200), (F(401, 180), 2.228)]:
    near(float(got), dec, rel=2e-4)
near(float(F(212, 45) - 3), 1.711, rel=1e-3); near(float(F(16, 5) - 3), 0.200, rel=1e-3)
near(float(F(37, 12) - 3), 0.083, rel=1e-2)
# Solodukhin's Eq. 4 with 24 Dirac fermions, 12 vectors, 4 scalars
s0 = lambda N0, Nh, N1, N2: F(1, 45) * (N0 + F(7, 2)*Nh - 13*N1 + 212*N2)
assert s0(4, 24, 12, 1) == F(16, 5) and s0(4, 24, 12, 0) == F(-68, 45)
assert s0(0, 0, 0, 1) == C() and s0(1, 0, 0, 0) == F(2, 90) and s0(0, 1, 0, 0) == F(7, 90)
# edges: a field of mass m counts below M = M_Pl^2 / (2 m), i.e. r_s = hbar / (m c)
hbar, c, G, eV = 1.054572e-34, 2.997925e8, 6.6743e-11, 1.602177e-19
M_edge = lambda m_eV: hbar * c**3 / (2 * G * m_eV * eV)          # kg
near(M_edge(0.05), 2.7e21, rel=0.03)          # neutrino, 0.05 eV
near(M_edge(0.511e6), 2.6e14, rel=0.03)       # electron
near(M_edge(172.7e9), 7.7e8, rel=0.03)        # top quark
# Hawking temperature at the edge: k T = hbar c^3 / (8 pi G M) = m c^2 / (4 pi)
import math
kT = lambda M: hbar * c**3 / (8 * math.pi * G * M) / eV          # eV
near(kT(M_edge(0.511e6)), 0.511e6 / (4 * math.pi), rel=1e-6)
# lightest neutrino mass below which it is massless for one solar mass
Msun = 1.98841e30
near(hbar * c**3 / (2 * G * Msun) / eV, 6.7e-11, rel=0.02)
# QCD two-loop shift of s0 (Solodukhin Eq. 19), six flavours, alpha_s = 0.118
g2 = 4 * math.pi * 0.118
bracket = (F(2, 9) * 3 - F(7, 72) * 6) * 8
assert bracket == F(8, 12)
near(g2 * float(bracket) / (16 * math.pi**2), 0.006, rel=0.06)
```

## What it assumes
- The Euclidean saddle and contour rotation of [1]; no cosmological constant; fields free and minimally coupled.
- The size rule above for massive fields (argued from [2], which treats an extremal hole; [3] disagrees).
- A Weyl field as half a Dirac field.

## What it leaves open
- A microscopic count to compare with: none here. This file fixes the target such a count must hit: 199/45 − k for an astrophysical hole in pure Einstein–Maxwell terms on the size rule argued here; 16/5 − k or 37/12 − k on [3]'s reading.
- Whether massive fields count for a Schwarzschild hole ([1], [2] against [3]); a heat-kernel calculation with the mass kept on that background would decide it.
- The coefficient across a mass threshold, m ∼ ħ/(c r_s), and in the windows with charged or coloured fields.
- [3]'s correction for the full Standard Model couplings.
- Which k a given microscopic count corresponds to; [1, Sec. 4] discusses this for loop quantum gravity.

## Sources
1. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (Secs. 1–4; reading note `sources/notes/1205.0971.md`).
2. Banerjee, Gupta & Sen 2011, "Logarithmic Corrections to Extremal Black Hole Entropy from Quantum Entropy Function", arXiv:1005.3044. **Opened** (Sec. 1 outline; Sec. 2 around Eqs. 2.25–2.28 only).
3. Solodukhin 2019, "Logarithmic terms in entropy of Schwarzschild black holes in higher loops", arXiv:1907.07916. **Opened** (abstract to Eq. 12; the passages around Eqs. 16, 19 and 23).
