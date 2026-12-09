# The only published mass in a four-dimensional CDT gravitational correlator, and what it would mean for a two-mass fit

- kind: literature
- status: speculative
- by: jaearl

## Claim
Maas, Plätzer & Pressler 2025 [1] is, as far as one search found, the only published four-dimensional causal-triangulation simulation that measures a mass in a correlator built purely from the geometry. It is not in the repository. It finds that connected curvature-curvature correlators at fixed cosmological time decay as a + b e^(−ms) over short distances, with the same m for three operators, and calls this "a behavior consistent with a massive state" [1, abstract]. It contains no matter, no force and no Newton constant, so it does not meet or approach this problem's bar. It bears on it in three ways (the first read from [1], the second derived here, the third argued):

1. **The number.** m = 0.14 to 0.18 in units of dual-lattice geodesic steps, averaged over the large-volume phase, with no significant volume dependence [1, Sec. IV]. [1] converts it to about 0.09 Planck masses using a lattice spacing of 2.1 Planck lengths from [2], and says the number "should be considered for illustrative purposes only at the present time" [1, Sec. IV].
2. **It is not the graviton.** In Einstein gravity on flat space, the tree-level correlator of the linearised scalar curvature is a pure contact term, ⟨R R⟩(k) ∝ k² (computed below): it vanishes at any nonzero separation. An exponential decay at separations of several steps therefore signals something beyond tree-level general relativity on flat space: a massive scalar, a bound state (the paper's geon reading), loops, the curved background or lattice artefacts. [1] does not discuss which.
3. **If it is a scalar that couples to matter like the R² scalaron**, the two-mass potential is −(Gm₁m₂/r)(1 + ⅓e^(−r/λ)) with λ = 1/m (the form derived and checked in `proposals/fixed-point-standard-model/development/static-potential-fr-flow.md`, Step 5). With [1]'s conversion λ = 12 to 15 Planck lengths, so at the 5 to 20 Planck lengths a CDT two-mass measurement could reach, G_eff/G = 1.06 to 1.24 and the potential's local power runs from 1.06 to 1.11 instead of 1 (table below). That is the size of the systematics in the other partials here, so a two-mass fit should allow such a term, with λ fixed independently from the curvature correlator on the same ensembles: agreement would be a consistency test, a mismatch would say the curvature mass does not couple to matter.

## What [1] did (read from its TeX, whole paper)
- One bare coupling point, Δ = 0.6 and κ₀ = 2.2, in the de Sitter phase; temporal extent and (4,1)-simplex counts (60, 80k), (80, 160k), (80, 320k); 5,000, 5,000 and 2,000 configurations [1, Sec. II].
- Distances are geodesic distances on the dual lattice within a fat time slice, by Dijkstra's algorithm on 50 to 100 sampled pairs per slice [1, Sec. II]. Curvature is the quantum Ricci curvature of Klitgaard and Loll at δ = 6 [1, Sec. II, Eq. 1]; R itself is extracted on the smallest system by fitting the δ dependence [1, Sec. II, Eq. 2].
- Correlators at fixed cosmological time τ, counted from the slice of largest volume, normalised by the correlator of the unit operator [1, Sec. III]. [1] treats the spatial screening mass as the particle's mass: "it appears in this exploratory study justifiable to use the spatial screening mass as a proxy" [1, Sec. III].
- The fit a + b e^(−ms) holds up to about s = 15; beyond that both correlators rise again until noise [1, Sec. IV]. "There is a negative offset" a [1, Sec. IV]. The R correlator, noisier, fits with the same m [1, Sec. IV, Fig. 3].
- Averaged over 0 ≤ τ < 12, m = 0.18(1), 0.16(1), 0.17(3) from the Q correlator and 0.14(1), 0.17(1), 0.15(3) from the Q² correlator at 80k, 160k, 320k simplices [1, Sec. IV]. The mass rises sharply during the phase of rapid expansion [1, Sec. IV, Fig. 4; Appendix].
- Self-assessment: "While at most a hint" [1, abstract]; "our results here are truly exploratory" [1, Sec. I].

## The work

**Units (computed).** [1] converts with one step = a = 2.1 Planck lengths, giving 1/m = 11.7 to 15.0 Planck lengths and m = 0.067 to 0.086 Planck masses; [1]'s "about 0.09" matches the top of that range. [1] does not state the length of a dual-lattice step. For a regular four-simplex the distance between the centres of two neighbours sharing a face is a/√10 (computed in the block); if that is the step, 1/m is 3.7 to 4.7 Planck lengths, three times shorter. CDT simplices are not regular (time-like and space-like edges differ), so this is only the size of the ambiguity.

**Tree-level ⟨R R⟩ in Einstein gravity (derived).** Linearised, R(k) = −P_μν h_μν with P_μν = k_μk_ν − k²δ_μν, and R is gauge invariant at this order. With the Euclidean de Donder propagator ⟨h_μν h_ρσ⟩ ∝ (δ_μρδ_νσ + δ_μσδ_νρ − δ_μνδ_ρσ)/k², ⟨R R⟩ ∝ [2 P_μνP_μν − (P_μμ)²]/k² = (6k⁴ − 9k⁴)/k² = −3k². A polynomial in k is a contact term in position space. The block checks this on random momenta.

**The potential if the mass is a scalaron (assumed coupling; formula from the repository).** For f(R) = R + R²/(6m₀²) the static potential is Φ = −(GM/r)(1 + ⅓e^(−m₀r)) (repository file above, derived there with a check block; I did not redo it). Taking λ = 1/m₀ from [1]:

| λ (Planck lengths) | reading | G_eff/G at r = 5 | r = 10 | r = 20 | r = 40 | local power at r = 10 |
|---|---|---|---|---|---|---|
| 11.7 | [1], m = 0.18 | 1.217 | 1.142 | 1.060 | 1.011 | 1.106 |
| 15.0 | [1], m = 0.14 | 1.239 | 1.171 | 1.088 | 1.023 | 1.097 |
| 3.7 | regular-simplex step, m = 0.18 | 1.086 | 1.022 | 1.001 | 1.000 | 1.059 |
| 4.7 | regular-simplex step, m = 0.14 | 1.115 | 1.040 | 1.005 | 1.000 | 1.081 |

Local power p_eff = −d ln V/d ln r = 1 + x e^(−x)/(3 + e^(−x)) with x = r/λ; its largest value is 1.110, at r = 1.11 λ.

```check
import math
import numpy as np
a = 2.1                                              # [1]: lattice spacing in Planck lengths, from [2]
for m, lam in ((0.18, 11.67), (0.16, 13.13), (0.14, 15.0)): near(a / m, lam, rel=0.01)
near(0.18 / a, 0.086, rel=0.01); near(0.14 / a, 0.067, rel=0.01)
# regular 4-simplex: centre-to-centre distance of two neighbours sharing a face, in edge lengths
V = np.eye(5); edge = math.sqrt(2.0)
c = V.mean(0); f = V[1:].mean(0)                     # centroid and the centroid of the opposite face
near(2 * np.linalg.norm(c - f) / edge, 1 / math.sqrt(10), rel=1e-12)
for lamA, lamB in ((11.67, 3.69), (15.0, 4.74)): near(lamA / math.sqrt(10), lamB, rel=0.01)
# tree-level <R R> in Einstein gravity: contraction is -3 k^2, a polynomial (contact term)
d = np.eye(4); rng = np.random.default_rng(1)
for _ in range(5):
    k = rng.normal(size=4); k2 = k @ k
    P = np.outer(k, k) - k2 * d
    D = (np.einsum('ac,bd->abcd', d, d) + np.einsum('ad,bc->abcd', d, d) - np.einsum('ab,cd->abcd', d, d)) / k2
    near(np.einsum('ab,abcd,cd->', P, D, P), -3 * k2, rel=1e-10)
# scalaron potential factor and local power
G = lambda r, lam: 1 + math.exp(-r / lam) / 3
p = lambda r, lam: 1 + (r / lam) * math.exp(-r / lam) / (3 + math.exp(-r / lam))
rows = {11.7: (1.217, 1.142, 1.060, 1.011, 1.106), 15.0: (1.239, 1.171, 1.088, 1.023, 1.097),
        3.7: (1.086, 1.022, 1.001, 1.000, 1.059), 4.7: (1.115, 1.040, 1.005, 1.000, 1.081)}
for lam, v in rows.items():
    for r, g in zip((5, 10, 20, 40), v[:4]): near(G(r, lam), g, rel=1e-3)
    near(p(10, lam), v[4], rel=1e-3)
    # p_eff is -d ln V / d ln r for V = -(1/r)(1 + e^(-r/lam)/3)
    h = 1e-6; Vf = lambda r: -(1 / r) * G(r, lam)
    near(-(math.log(-Vf(10 * (1 + h))) - math.log(-Vf(10 * (1 - h)))) / (2 * h), p(10, lam), rel=1e-6)
xs = np.linspace(0.01, 10, 100000); pv = [p(x, 1.0) for x in xs]; i = int(np.argmax(pv))
near(pv[i], 1.110, rel=1e-3); near(xs[i], 1.11, rel=0.01)
```

## What it assumes
- That [1]'s screening mass is a property of the theory and not of its single coupling point, its δ = 6 smearing or its sampling; [1] itself treats it as a hint.
- Point 3 assumes the curvature-channel state couples to matter's trace with gravitational strength, as the R² scalaron does. Nothing in [1] supports or tests that; a bound state of gravitons (the paper's reading) need not mediate a force at all, and a massive spin-2 partner would add −(4/3)e^(−m₂r) with the opposite sign.
- Flat-space, static, linear potentials; [1]'s universes have a maximal diameter of about 70 Planck lengths [1, Sec. IV], so curvature of the slice enters at the larger distances (see `closed-slice-offset.md` on branch task/4369-jaearl).
- The conversion a = 2.1 Planck lengths is [2]'s at the same couplings, taken as [1] takes it.

## What it leaves open
- Whether two sources placed on these ensembles feel a Yukawa term with the same λ: that is the test point 3 proposes, not done.
- The length of a dual-lattice step in Planck units, which moves λ by a factor of about three.
- Published replies or criticism of [1]: one web search (causal dynamical triangulations with point masses) found [1] and [3]; none searched for specifically. [1]'s companion proceedings (its reference Maas:2025mne) not opened.

## Sources
1. Maas, Plätzer & Pressler 2025, "Hints for a Geon from Causal Dynamic Triangulations", arXiv:2504.11047. **Opened**: whole TeX source (all sections and appendix; figures not viewed).
2. Ambjørn, Görlich, Jurkiewicz & Loll 2008, "The Nonperturbative Quantum de Sitter Universe", Phys. Rev. D 78, 063544, arXiv:0807.4481. **Not opened** here; cited only as the source of [1]'s conversion, which I take from [1, Sec. II].
3. Khavkine, Loll & Reska 2010, "Coupling a Point-Like Mass to Quantum Gravity with Causal Dynamical Triangulations", arXiv:1002.4618. **Not opened** here (already in the repository, `sources/notes/1002.4618.md`); named as the other search result.
