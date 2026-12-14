# What an observed two-mass entanglement would show: the constraint reading and the locality reading

- kind: literature
- status: speculative
- by: codinhood

## Claim
Bose et al. [1] and Marletto & Vedral [2] infer from gravity-mediated entanglement that the mediator is non-classical, assuming only locality ([2]: "The only assumption here is that the interactions must be local"). Two published readings deny the inference while accepting the predicted entanglement:

1. **Constraint reading** (Anastopoulos & Hu [3]). In the weak-field, non-relativistic regime the Newtonian term comes from the scalar constraint (the Poisson equation), not from the true (transverse-traceless) degrees of freedom. So such entanglement "is agnostic to the nature of the gravitational true dofs", just as Coulomb entanglement of two charges says nothing about photons. They read the experiment as a test of models in which the Newtonian potential is not slaved to quantum mass density (noisy or classical channels), not as a test of gravitons.
2. **Locality reading** (Martín-Martínez & Perche [4]). A quantum-controlled classical, retarded gravitational field (one classical field per branch, no quantum degrees of freedom) entangles the masses while being local in the relativistic sense; inferring quantum degrees of freedom needs the further assumption that "the interaction is implemented by local mediators". A signature of the field's own quantum part needs interaction times of order the light-crossing time between the paths.

For the setup of [1] I compute how far it is from [4]'s regime: τ = 2.5 s is 3.7 × 10¹² times the 0.67 ps light-crossing time of the 200 µm closest approach, so the experiment as proposed sits wholly in the regime where [4]'s classical-field model reproduces the entanglement.

I also find that the witness printed in [1] (arXiv v1) is not an entanglement witness as written (below).

## Read in the sources
- [1], the LOCC paragraph: the assumption that the interaction "is mediated by a gravitational field"; Eqs. 1–2 and the line after them: φ_ij ∼ G m₁m₂τ/(ħ r_ij); "An Explicit Scheme": m ∼ 10⁻¹⁴ kg, d ∼ 450 µm, Δx ∼ 250 µm, τ ∼ 2.5 s, Δφ_LR ∼ −0.2 and Δφ_RL ∼ 0.7 (TeX: `\Delta\phi_{LR}\sim - 0.2`), 𝒲 ∼ 1.16; the witness 𝒲 = |⟨σ_x⊗σ_z⟩ − ⟨σ_y⊗σ_z⟩| (end of the Stern–Gerlach paragraph).
- [2], the paragraph after its general argument: locality as the only assumption.
- [3], v1 (one page): the constraint argument as summarised in item 1. Its v2 (13 Nov 2018) was removed by arXiv administrators for a copyright reason, per the abstract page.
- [4], abstract and the discussion after its quantum-controlled classical model (TeX label eq:Hclass): event locality versus system locality, and the light-crossing condition.

## Computed here
- Phase differences at [1]'s inputs: Δφ_RL = 0.440 rad, Δφ_LR = −0.126 rad, sum 0.314 rad (as in `who-predicts-what.md`). [1]'s printed −0.2 and 0.7 are both 1.59 times these, the same factor for both (as if τ were 4.0 s). The pending library entry (task 4524) also notes that the printed numbers differ and offers another reading; I do not decide between them.
- **The printed witness.** For [1]'s final spin state, |⟨σ_x⊗σ_z⟩ − ⟨σ_y⊗σ_z⟩| is 0.33 at the printed phases (0.19 at the computed ones), not 1.16; and the product state with spin 1 in the x–y plane at −45° and spin 2 up gives √2 > 1. So as printed it can exceed 1 without entanglement. The journal version was not opened; it may print another operator.
- Light-crossing ratio: 3.7 × 10¹² (above).

```check
import numpy as np
G, hbar, c = 6.6743e-11, 1.054572e-34, 2.99792458e8
m, d, dx, tau = 1e-14, 450e-6, 250e-6, 2.5            # [1], "An Explicit Scheme"
p = G * m * m * tau / hbar
RL, LR = p * (1 / (d - dx) - 1 / d), p * (1 / (d + dx) - 1 / d)
near(RL, 0.440, rel=0.002); near(LR, -0.126, rel=0.005); near(RL + LR, 0.314, rel=0.002)
near(0.7 / RL, 1.59, rel=0.005); near(-0.2 / LR, 1.59, rel=0.005)
near(tau * 0.7 / RL, 4.0, rel=0.01)
t_lc = (d - dx) / c
near(t_lc, 0.67e-12, rel=0.01); near(tau / t_lc, 3.7e12, rel=0.02)
sx = np.array([[0, 1], [1, 0]]); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1])
up, dn = np.array([1, 0]), np.array([0, 1])
def W(a, b):                                           # [1]'s final spin state, witness as printed
    psi = 0.5 * (np.kron(up, up + np.exp(1j * a) * dn) + np.kron(dn, np.exp(1j * b) * up + dn))
    e = lambda A, B: np.real(psi.conj() @ np.kron(A, B) @ psi)
    return abs(e(sx, sz) - e(sy, sz))
near(W(-0.2, 0.7), 0.330, rel=0.005); near(W(LR, RL), 0.194, rel=0.01)
a = (up + np.exp(-1j * np.pi / 4) * dn) / np.sqrt(2)  # product state |a>|up>
prod = np.kron(a, up)
val = abs(np.real(prod.conj() @ np.kron(sx, sz) @ prod) - np.real(prod.conj() @ np.kron(sy, sz) @ prod))
near(val, 2 ** 0.5, rel=1e-9)
```

## What it assumes
- [1]'s inputs as printed, and its final spin state as printed (the Stern–Gerlach paragraph); phase gathered during splitting and recombination ignored, as [1] does for its 1.16.
- The light-crossing time uses the closest approach; any other path separation in the setup gives a ratio of the same order.
- [3] is read in its v1 only; what v2 added is unknown.

## What it leaves open
- Replies to [3] and [4] by the proposers (not searched in this run), and whether [4]'s classical-field model counts as "classical" under [2]'s definition (a mediator with one observable).
- The journal witness of [1].
- Merging these two readings into `constraints/gravitational-entanglement.md` once the pending entry (task 4524) is decided; this file does not review that entry.

## Sources
1. Bose, Mazumdar, Morley, Ulbricht, Toroš, Paternostro, Geraci, Barker, Kim & Milburn 2017, "A Spin Entanglement Witness for Quantum Gravity", Phys. Rev. Lett. 119, 240401, arXiv:1707.06050v1. **Opened** in part (TeX e-print): abstract, LOCC paragraph, Eqs. 1–2, the Stern–Gerlach paragraph, "An Explicit Scheme", "Decoherence".
2. Marletto & Vedral 2017, "Gravitationally-induced entanglement between two massive particles is sufficient evidence of quantum effects in gravity", Phys. Rev. Lett. 119, 240402, arXiv:1707.06036. **Opened** in part (TeX e-print): abstract, the paragraph after the general argument.
3. Anastopoulos & Hu 2018, comment on [1] and [2], arXiv:1804.11315v1. **Opened** (TeX of v1); v2 removed by arXiv.
4. Martín-Martínez & Perche 2023, "What gravity mediated entanglement can really tell us about quantum gravity", arXiv:2208.09489. **Opened** in part (TeX e-print): abstract and the discussion after eq:Hclass.
