# Attack: Frolov and Fursaev's mechanism does no work for the hidden-scalar content and leaves a reading of the Higgs option open

Target: `horizon-states-induced`. **Verdict: weakened. Outcome: needs stated changes. Route: the source says more than the note uses.** R3's equations are as cited and the −6ξ per scalar is right. But the count rests on three conditions the note does not state; under them R3 is empty for the content the note says it works for, and consequence 3's reason is not the paper's. Disclosure: not the note's author; `zero-action-gravity` files were committed under this account; I wrote attack 2.

## 1. What the paper says (task lines 1 and 4)

- E = H − β_H⁻¹Q and Q = 2πξ∫_Σφ² are [1, Eqs. 3.11, 3.12], as cited. S^BH = S_R − Q̄ is [1, Eq. 1.1]. The count, ν(0) ~ exp(S_R − Q̄), is [1, Eq. 7.23], not Eq. 1.1.
- −6ξ per real scalar: the proper-time cut gives ⟨φ²⟩ = 1/(16π²ℓ²), so Q̄ = ξA/(8πℓ²) = 6ξu. The paper's two-dimensional form agrees: Q̄ = ξS_χ [1, Eqs. 8.2, 8.5], and the heat kernel gives S_χ = 6u. **Survives.**

## 2. Three conditions behind the count

1. **A quotient.** The physical states are "the space of Rindler states modulo the subspace of soft modes", with Z_R = Z·Z_Q [1, before and at Eq. 7.5]. This needs a soft-mode ensemble: Z_Q = exp[−½(β/β_H − β_H/β)Q̄], width σ_Q² = ¼Σξ_s g_s, and σ² = σ_R² − σ_Q² [1, Eqs. 7.21, 7.27, 7.28].
2. **Zero mean energy.** "In the induced gravity on Ricci-flat backgrounds Ē = 0", so E_R = β_H⁻¹Q̄ [1, Eqs. 7.2, 7.4]: the mean canonical energy of the Rindler modes is fixed by the charge.
3. **The model.** N_s scalars and N_d Dirac fermions, nothing else [1, Sec. 2, before Eq. 2.2]. No vector and no metric loop.

## 3. Hidden-scalar content: R3 is empty, and the overcount is still there

With Q̄ = 0, Z = Z_R: nothing is separated, and R3 reduces to R1 and R2. The paper's mechanism exists because S_R "overcounts the degrees of freedom" [1, after Eq. 1.2]. In the note's table the overcount is present: bulk modes carry 146 units against 58, a factor 2.5. It is removed by the vector edge term and the metric (−88 units), neither of which is in the paper's model (condition 3). So "no charge is needed" is true only because sectors outside [1] do the subtracting. Condition 2 adds a constraint the note does not mention: with Q̄ = 0, ⟨H⟩ = 0, so the vacuum term of the Rindler partition function is μ_R = −S_R/(2β_H) [1, Eq. 6.8], or −0.63 M for 146 units.

Why [1] has ξ > 0 is as the note says: the ξ_s are fixed by the conditions for a finite G [1, Eqs. 2.3 to 2.5]. **Survives.**

## 4. Higgs option: the paper's reason, and a reading the note does not exclude

The paper assumes "all ξ_s > 0" for simplicity and says the general case "is straightforward" [1, after Eq. 7.4]. That covers mixed signs with Q̄ > 0. With every ξ negative, σ_Q² < 0 and Z_Q grows with β: there is no soft-mode ensemble, the quotient of condition 1 does not exist, and Eq. 7.23 is not derived. This supports consequence 3 on firmer ground than "a number less than one". Also:

- By condition 2 the note's "energy shift" of 0.65 M means ⟨H⟩ = −0.65 M with ⟨E⟩ = 0.
- R1's entropy is itself negative here: 76 − 72 − 16 = −12 units.

But kill condition 4 is live. By [1, Eq. 8.5], "ξ plays … a role of the effective number of the flucton fields", two-dimensional fields on Σ with positive entropy S_χ. For ξ = −2.15 and four components, −Q̄ = 8.6 S_χ = +51.6 units: read as 8.6 flucton fields **added** to the Rindler states, with Z = Z_R Z_χ and σ² = σ_R² + |σ_Q|², every factor is a partition function. **My construction, not the paper's.** On it the Higgs option's surface term is a positive entropy of ordinary surface fields, while the vector edge term the note accepts is that of a "wrong-sign scalar field confined to the entangling surface" [2, after Eq. 9]: −12 fluctons against +8.6. The note's split is the reverse of what the signs suggest.

```check
from math import pi
l2, A = 1.0, 1.0
u = A / (48 * pi * l2)
phi2 = 1 / (16 * pi**2 * l2)                              # proper-time cut: int_{l^2}^inf ds/(4 pi s)^2
xi = 1.0; Q = 2 * pi * xi * phi2 * A
assert abs(Q - xi * A / (8 * pi * l2)) < 1e-15 and abs(Q / u - 6 * xi) < 1e-12
S_chi = 0.5 * A / (4 * pi * l2)                           # -W_chi = (1/2) int ds/s Tr e^{-s Delta}, leading term
assert abs(S_chi / u - 6) < 1e-12
Qh = 6 * (-2.15) * 4; assert abs(Qh + 51.6) < 1e-9 and abs(-Qh / 6 - 8.6) < 1e-9 and abs(4 * 2.15 - 8.6) < 1e-12
bulk, edge, metric = 146, -72, -16
assert bulk + edge + metric == 58 and abs(bulk / 58 - 2.52) < 0.005 and edge + metric == -88
assert 76 + edge + metric == -12 and abs(-12 - Qh - 39.6) < 1e-9
# T_H * (A/4G) = M/2, so T_H u = M / (2 * 58); mu_R = -T_H S_R / 2
M = 1.0; Tu = M / (2 * 58)
assert abs(-Tu * 146 / 2 + 0.63) < 0.005
TuH = M / (2 * 39.6); assert abs(TuH * Qh + 0.652) < 0.001      # <H> = T_H Q-bar for the Higgs option
assert -12 == edge // 6 and abs(-Qh / 6 - 8.6) < 1e-9             # in flucton units: vectors -12, Higgs +8.6
```

## Changes needed

1. R3: cite Eq. 7.23 and state conditions 1 to 3.
2. Consequence 2: R3 is inactive for the hidden-scalar content; the factor 2.5 is removed by sectors outside [1].
3. Consequence 3: give the paper's reason, and exclude the added-flucton reading or mark kill condition 4 open.

## How fatal

Not fatal: citations and arithmetic stand. "Two published results … together" becomes [2] alone for one content and neither for the other.

## Sources

1. Frolov & Fursaev 1997, arXiv:hep-th/9703178, Introduction, Sec. 2 to Eq. 2.6, Eqs. 3.11, 3.12, 6.6 to 6.8, 7.1 to 7.5, 7.18 to 7.29, Sec. 8 to Eq. 8.5. **Opened** (TeX source, those parts).
2. Donnelly & Wall 2015, arXiv:1412.1895, Eq. 9 and the sentence after it. **Opened** (for attack 2).
3. In this repository: `proposals/horizon-states-induced/proposal.md`.

Not opened: Frolov & Fursaev's later papers on induced gravity with vector constituents, which may extend condition 3; Sec. 4 and the Appendix of [1].
