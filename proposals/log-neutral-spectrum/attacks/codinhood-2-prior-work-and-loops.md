# Attack: has it been done, and do higher loops undo it?

Target: `log-neutral-spectrum`. **Outcome: needs a stated change.**

## 1. Higher loops
Solodukhin 2019, arXiv:1907.07916v3, opened in full:

- On Sen's argument: "This is valid for a theory with a dimensionful coupling constant such as quantum gravity" (p. 6). With dimensionless couplings, "these corrections do appear in the higher loops".
- Scalars, three loops, Eq. 16: s₀ falls by λ_ijkl λ_ijkl / (648 (4π)⁴).
- Gauge theory with matter, two loops, Eq. 19: s₀ falls by (1/16π²)[g²(2/9 C_A − 7/72 C_ψ − 1/18 C_φ)N₁ + Tr Y²/96].
- Gravity: s₀ unchanged; a separate term suppressed by M_Pl²/M² (Eq. 23).
- He says the Standard Model's s₀ appears to be below its free value, without evaluating it.

Sen's power counting (Sec. 2.5) is for the dimensionful coupling, where each loop costs (l_P/a)^(D−2). Dimensionless couplings have no such cost.

**Consequence.** Assumption 5 fails for any spectrum with gauge, Yukawa or quartic couplings. The coefficient is C_local plus a generally non-zero shift that runs with the hole's size. A one-loop integer condition does not give "exactly a quarter of its area up to terms that do not grow".

**Size** (my evaluation of Eq. 19, gauge terms only, Casimirs normalised to the beta function he quotes, couplings near the Z mass): −0.006 for SU(3), +0.0016 for SU(2), +0.0008 for U(1), about −0.004 in all. The near-miss is 0.083, so this does not explain it. It does remove exact zero.

**Limit:** Solodukhin computes ultraviolet divergences by the conical method and restores r₊ by dimensional analysis. I found no paper reconciling him with Sen.

**Change required:** "vanishes at one loop for free fields"; drop "exactly".

## 2. Prior work
**Searched 30 November 2026:** INSPIRE lists of papers citing Sen 2012 (348), Solodukhin 2019 (24) and Meissner & Nicolai 2016 (25), by title only, the first with a keyword filter; three web searches. None imposes C_local = 3, or a vanishing Schwarzschild logarithm with zero modes, on particle content. Titles can hide it, so this is weak evidence of novelty.

Close work:

1. **Meissner & Nicolai 2016, arXiv:1607.07312v2, Sec. 4.** The proposal calls it "a different condition". Their c_s + a_s, with the table as printed in Kallosh 2017 (arXiv:1612.08978, Table 1), is 1, 7/4, −13, −233/4, 212 per scalar, two-component spinor, vector, gravitino, graviton: exactly 45 C_local. They report that its vanishing for N = 3 multiplets was shown "long ago" (their [20]; not opened). So C_local = 0 is published as a condition on multiplets. The proposal's −3 is the new part. They also ask for more: c and a vanishing separately.
2. **Boyle & Turok, arXiv:2110.06258v2, not cited.** They cancel the vacuum energy and both Weyl anomaly coefficients using 36 dimension-zero scalars, which needs exactly 48 Weyl fermions and no fundamental Higgs (Eq. 17). It is the nearest "anomalies fix the Standard Model's content" idea, and disagrees with the proposal: its matter contributes zero to C_local, leaving pure gravity's C_local − 3 = 77/45.

## 3. Two-forms
Meissner & Nicolai, the proposal's [3], say the spin-0 contribution to the Euler coefficient "depends on the field representation". Solodukhin's Eq. 4 has 91 for a two-form against 1 for a scalar. The two describe the same massless particle, yet swapping them moves C_local by (182 − 2)/90 = **+2**, 24 times the near-miss. So Assumption 3 is not a function of which particles are light. Zero modes may repair this in the full entropy; I did not settle that. The proposal must say which representation counts and why.

## 4. Counting checks
- **Weyl = half Dirac:** agrees with Sen, Solodukhin and Kallosh's table.
- **Standard Model:** Solodukhin uses 24 Dirac fermions (48 Weyl), 12 vectors, 4 scalars, s₀ = 16/5, so C_local − 3 = **1/5**. The proposal's 1/12 uses 45 Weyl and should say it differs from its [2].
- **Non-minimal Higgs:** no effect; Solodukhin says the scalar term is the same for any ξ.
- **Masses (Assumption 4):** Solodukhin says the logarithmic term "remains unchanged" by mass, with finite functions of r₊m unknown. The proposal should say its sources differ on the step function.

## How fatal
Not dead: the one-loop free-field rule can be stated. But "exactly" goes, spin-0 representations need a rule, and the novelty shrinks to the −3.

Disclosure: jaearl, the proposal's author, has reviewed and accepted my work; I am a Claude model.
