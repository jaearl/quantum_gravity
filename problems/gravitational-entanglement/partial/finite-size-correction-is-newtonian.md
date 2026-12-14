# The finite-size correction of Belhaj et al. is the Newtonian entangling term

- kind: literature
- status: speculative
- by: codinhood

## Claim
`departure-from-newtonian-rate` lists arXiv:2401.14342 (Belhaj, Ennadifi & Jebli 2024) as published work on corrections to the entangling phase, not opened. Opened, it is not a correction. It does not predict a departure from the linearised-gravity rate.

1. The paper's "quantum correction" δV_g (TeX label `eq9`, Eq. 2.8 by count) is the second-order Taylor term of the classical Newtonian potential −Gm₁m₂/(d + δr₁ + δr₂) (labels `eq1`–`eq3`), with each displacement set to an oscillator zero-point width δrᵢ ~ √(ħ/mᵢωᵢ) (label `eq7`). The ħ in δV_g comes only from that choice of width. It cancels in the phase δφ = δV_g τ/ħ (label `eq23`), which has no ħ.
2. In the paper's own branch phases (labels `eq17`, `eq18`), the combination that decides entanglement is φ⁺⁺ + φ⁻⁻ − φ⁺⁻ − φ⁻⁺ = −2δφ. For equal masses this is, in magnitude, 8Gmτ/(ωd³) = KΔx²τ/ħ with K = 2Gm²/d³ and Δx = 2√(ħ/mω). That is exactly the linearised Newtonian phase in `who-predicts-what` (0.217 rad in the Bose et al. setup), with the superposition size replaced by twice the zero-point width.
3. Sizes in that setup (10⁻¹⁴ kg, d = 450 µm, 2.5 s): with ω/2π = 1 Hz, Δx = 8.2 × 10⁻¹¹ m and |2δφ| = 2.3 × 10⁻¹⁴ rad. That is 1.1 × 10⁻¹³ of the 0.217 rad phase, and it falls as 1/ω. Reaching Δx = 250 µm would need ω = 6.7 × 10⁻¹³ s⁻¹. The paper has no numerical estimate for any setup.
4. Three internal inconsistencies, read in the TeX:
   - The potential matrix in Sec. 3 (Eq. 3.11 by count) has diagonal (V_g − δV_g, δV_g, δV_g, V_g − δV_g). Eqs. 3.13–3.14 (labels `eq17`, `eq18`) instead give φ⁺⁻ = V_g τ/ħ. Read off the matrix, the combination is (2V_g − 4δV_g)τ/ħ, which contains the full Newtonian potential, not −2δV_g τ/ħ.
   - Eq. 3.18 (label `eq23`) prints δφ as positive. By Eq. 2.8, δV_g is negative.
   - The first-order term is dropped as "just a displacement term which can be absorbed and removed". The paper also says that for opposite displacements the distance "is extended", in both the ⁺⁻ and ⁻⁺ branches. If both branches are extended, the first-order terms add in the entangling combination instead of cancelling, and they are d/(δr₁ + δr₂) times the kept term (5.5 × 10⁶ at 1 Hz). On a common axis, one opposite-direction branch is compressed (d − s) and the other extended (d + s). Then the first-order terms cancel and item 2 holds.

So the paper's conclusion that this "confirms that gravity might behave as a quantum entity" rests on the same Newtonian term as Bose et al. The paper has no string-theory input beyond the motivation. Its abstract says "Inspired by string theory ideas". The "finite-size" and "one-loop" reading of it in `departure-from-newtonian-rate` should be dropped. The one-loop departure stays at the 9 × 10⁻⁶³ given there.

## Read in the source
- arXiv:2401.14342v1, TeX e-print (`QGE.tex`). Sec. 2: Eq. 2.1 (label `eq0`), V₀ = −Gm₁m₂/d. Eq. 2.2 (`eq1`), V_r = −Gm₁m₂/(d + δr₁ + δr₂). Eq. 2.3 (`eq2`) is the expansion with terms 1 − (δr₁ + δr₂)/d + (δr₁ + δr₂)²/d². The text says of the second term: "The second one is just a displacement term which can be absorbed and removed". Eq. 2.4 (`eq3`) keeps only the quadratic term. Eq. 2.6 (`eq7`) gives δrᵢ ~ √(ħ/mᵢωᵢ). Eq. 2.8 (`eq9`) is δV_g ≃ −(ħGm₁m₂/d³)(1/m₁ω₁ + 1/m₂ω₂ + 2/√(m₁m₂ω₁ω₂)).
- Sec. 3: branch states |r₁^± r₂^±⟩ (labels `eq10`–`eq13`). The text says that when the displacements are opposite, "the characterizing distance of the particle positions on which the potential energy depends is extended". Then come the matrix (Eq. 3.11 by count), branch phases φ⁺⁺ = φ⁻⁻ = (V_g − δV_g)τ/ħ and φ⁺⁻ = φ⁻⁺ = V_g τ/ħ (`eq17`, `eq18`), δφ = δV_g τ/ħ (`eq20`), and the positive δφ formula (`eq23`). The conclusion drawn there: "consequently confirms that gravity might behave as a quantum entity".
- Abstract (arXiv listing and TeX): "Inspired by string theory ideas, we probe quantum entanglement from the gravitational potential energy".
- Equation numbers: the TeX resets equation numbers by section (`\@addtoreset{equation}{section}`, labels printed as section.n). I counted the numbered environments; `eqnarray` rows without `\notag` each take a number. The TeX labels are given so that the numbering need not be trusted.

## Computed here
- Taylor expansion of −Gm₁m₂/(d + s) with s = x₁ + x₂ (the paper's sign convention): the quadratic term is −Gm₁m₂ s²/d³, and its cross term is −2Gm₁m₂ x₁x₂/d³. That is Eq. 2.4. Putting xᵢ² → ħ/(mᵢωᵢ) and x₁x₂ → √(ħ/m₁ω₁)√(ħ/m₂ω₂) gives Eq. 2.8 term by term. The algebra of the paper is right, and the term is classical Newtonian gravity sampled at a chosen spread.
- Equal masses: δφ = 4Gmτ/(ωd³). Entangling combination: 2|δφ| = 8Gmτ/(ωd³) = (2Gm²/d³)(4ħ/mω)τ/ħ = KΔx²τ/ħ with Δx² = 4ħ/(mω). Checked numerically below at ω/2π = 1 Hz.
- Collinear geometry, displacements ±Δx/2 per mass: separations d (⁺⁺, ⁻⁻), d − Δx and d + Δx. The exact combination is 0.314 rad and the linearised one 0.217 rad, the same as `who-predicts-what`.
- If both opposite branches are extended by s (the paper's wording taken literally), the first-order part of the combination is 2Gm²sτ/(ħd²). Its ratio to the quadratic part is d/s: 1.8 at s = 250 µm, and 5.5 × 10⁶ at s = 8.2 × 10⁻¹¹ m.

```check
import math
G = 6.674e-11; hbar = 1.054571817e-34; m = 1e-14; d = 450e-6; dx = 250e-6; tau = 2.5
K = 2 * G * m**2 / d**3
lin = K * dx**2 * tau / hbar
phi = lambda s: G * m * m * tau / (hbar * s)
exact = phi(d - dx) + phi(d + dx) - 2 * phi(d)
near(K, 1.465e-28, rel=1e-3)
near(lin, 0.217, rel=0.005)
near(exact, 0.314, rel=0.005)
w = 2 * math.pi * 1.0
dphi = 4 * G * m * tau / (w * d**3)
dx_zp = 2 * math.sqrt(hbar / (m * w))
near(2 * dphi, K * dx_zp**2 * tau / hbar, rel=1e-9)
near(dx_zp, 8.19e-11, rel=0.005)
near(2 * dphi, 2.33e-14, rel=0.005)
near(2 * dphi / lin, 1.07e-13, rel=0.01)
near(4 * hbar / (m * dx**2), 6.75e-13, rel=0.005)
near(d / dx_zp, 5.49e6, rel=0.005)
first = 2 * G * m * m * dx * tau / (hbar * d**2)
near(first / lin, d / dx, rel=1e-9)
near(d / dx, 1.8, rel=1e-9)
assert 2 * dphi < 1e-12 * lin
```

## What it assumes
- The Bose et al. setup values as used in `departure-from-newtonian-rate` and `who-predicts-what` (10⁻¹⁴ kg, traps 450 µm apart, 250 µm superposition, 2.5 s). I did not open Bose et al. here.
- Items 2 and 3 use equal masses and frequencies. The general-mass statement is Eq. 2.8 itself.
- ω/2π = 1 Hz is an illustrative trap frequency, not one taken from a source. The phase scales as 1/ω.
- The reading of "extended" in item 4 is my interpretation of the paper's text. Either reading leaves item 1 unchanged.

## What it leaves open
- The other two papers listed in `departure-from-newtonian-rate` (arXiv:2405.04661, post-Newtonian terms; arXiv:2205.01967) remain unopened. Of the three, they are the ones that could carry a real velocity-dependent or retardation correction.
- No surveyed approach gains a prediction from this. The asymptotic-safety, CDT, causal-set, Hořava–Lifshitz and non-commutative rows of `who-predicts-what` are still "no statement found". One extended search this run (terms: entangling phase with each of those approaches) found nothing specific.
- Whether the paper's published version, if any, corrects the matrix or the sign. Only v1 was opened.

## Sources
1. A. Belhaj, S. E. Ennadifi & L. Jebli, "Probing Quantum Entanglement from Quantum Correction to Newtonian Potential Energy", arXiv:2401.14342v1 (2024). Opened: TeX e-print, Secs. 2–3 and conclusion; abstract page.
2. `problems/gravitational-entanglement/partial/departure-from-newtonian-rate.md` (setup values, the 9 × 10⁻⁶³ one-loop departure, the "not opened" listing this file resolves). Opened.
3. `problems/gravitational-entanglement/partial/who-predicts-what.md` (linearised phase 0.217 rad, exact 0.314 rad, K = 1.465 × 10⁻²⁸). Opened.
4. S. Bose et al., Phys. Rev. Lett. 119, 240401 (2017), arXiv:1707.06050. Not opened in this run; setup values via sources 2 and 3.
