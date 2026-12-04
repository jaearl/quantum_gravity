# Newton's potential in causal dynamical triangulations from a correlator of two particle lines

- id: cdt-line-correlator
- kind: note
- status: speculative

## The idea
`cdt-newton-binding` proposes to measure a two-particle binding energy; its attacks show this needs a time plateau longer than the simulated universe lasts. This note proposes a different observable from the same propagators, used at short times and large separations, where it measures the potential itself. Start two particles a distance d apart in one time slice and sum over where they end. On any geometry with uniform slices, including the de Sitter background, the result does not depend on d. Any dependence on d comes from fluctuations of the geometry the particles share: gravity between them. Not a repeat: `proposals/README.md` has one proposal on this question, with a different observable; the Dead ends list in the `state` doc has nothing related.

## Assumptions
1. Quenched scalar particles of mass m, as in `cdt-newton-binding`.
2. Units ħ = c = G = 1. Lattice numbers from [5]: G ≈ 0.22a², ℓ_P ≈ 0.47a, so a = 2.13 ℓ_P.
3. The background is a round four-sphere of radius R with S³ slices [5, Eqs. 1–3]. V₄ = (√5/96)N₄a⁴ = 8π²R⁴/3 gives R = 9.00 ℓ_P at N₄ = 362,000; one time step is (R/B)a = 0.62 ℓ_P, B = 0.59 N₄^{1/4} (computed in `line_signal.py`; agrees with attack `jaearl-2`).
4. Newtonian, non-relativistic exchange: needs mT ≫ 1 and 3G(2m)/d ≪ 1, the classical correction in `constraints/newton-quantum-correction.md`.

## Mathematical structure
On one triangulation let G(x, y) be the scalar propagator, Σ_t the slice at step t, and

g_T(x) = Σ_{y ∈ Σ_{t+T}} G(x, y), for x ∈ Σ_t.

This is the amplitude to arrive anywhere in the later slice. The observable is its two-point function within the slice,

**W(d, T) = ⟨ g_T(x₁) g_T(x₂) ⟩_d / ⟨ g_T ⟩²,**

where ⟨·⟩_d averages over pairs x₁, x₂ ∈ Σ_t at link distance d within the slice, then over geometries, and t is taken near the centre of the blob. No point of one slice has to be matched to a point of another, and no factorised control is needed (attack `jaearl-1` showed that control is trivial).

**Background.** On a fixed geometry whose slices are homogeneous, g_T(x) is the same for every x in a slice, so W = 1 for all d. The round four-sphere sliced into three-spheres is such a geometry. So the de Sitter background contributes no d-dependence at zeroth order: exact by symmetry, not an estimate.

**Signal.** If the fluctuations act as a potential V(r) = −m²/r between the particles, Feynman–Kac gives W = E[exp(−∫₀ᵀ V(r(τ)) dτ)], with r(τ) a free Brownian motion from separation d with variance 2τ/m per component (reduced mass m/2). To first order in G, on flat space,

**ln W(d, T) = c(T) + (m²/d) ∫₀ᵀ erf( d / (2√(τ/m)) ) dτ,**

using ⟨1/|d + ξ|⟩ = erf(d/(√2 s))/d for a Gaussian ξ of width s (Monte Carlo check in the script: 0.2887 against 0.2888). For T ≪ md² this is m²T/d: linear in T from T = 0, with no plateau. c(T) absorbs d-independent correlations, for example through the fluctuating slice volume.

**Sizes** (computed, `line_signal.py`; d = 4.3, 6.4, 8.5, 12.8 ℓ_P are 2, 3, 4, 6 lattice spacings; T = 10 ℓ_P is 16 time steps):

| m | T | mT | ln W − c at d = 4.3 | 6.4 | 8.5 | 12.8 | 6m/d at 6.4 |
|---|---|---|---|---|---|---|---|
| 0.2 | 10 | 2.0 | 0.049 | 0.043 | 0.037 | 0.029 | 0.19 |
| 0.3 | 10 | 3.0 | 0.126 | 0.107 | 0.091 | 0.068 | 0.28 |
| 0.5 | 10 | 5.0 | 0.410 | 0.333 | 0.274 | 0.193 | 0.47 |

On the largest 2007 lattice the signal is a 2–20% variation of W between 2 and 6 lattice spacings, at masses m·a of 0.4–1.1. The window is narrow: m = 0.5 has a 47% classical correction, and m = 0.2 has mT of only 2. The binding design needs T ≥ 8/m⁵ = 48 ℓ_P at m = 0.7 (attack `jaearl-1`), against πR = 28.

## What it has been checked against
- `gr-limit` (Newton's law): a design; nothing measured.
- `newton-quantum-correction`: the classical term limits the mass range (table). The 41/(10π) term is 1.3/d², 3% at d = 6.4: not separable (argued, not computed).
- `equivalence-principle`: the signal should scale as m²; a check, not a test. Others: not applicable.

## How it differs from existing approaches
- Modanese [1, Eqs. 23–24, 27–28] defines the static potential from two worldlines held at fixed invariant distance L, recovering −Gm₁m₂/L at lowest order. Hamber and Williams [2] measured such correlations in Regge gravity and report an attractive, Yukawa-like potential. Here the lines are propagators, the end points are summed, and the time slicing supplies the "same time" that Euclidean triangulations lack.
- de Bakker and Smit [3] and Dai et al. [4] measure binding from propagators with both particles at the same point; Smit [7] models the mass dependence. This note uses separated starting points and short times.
- In causal triangulations, [6] puts one particle worldline, wound once round periodic time, into the simulation (N₄ = 20,000) and measures its holonomy, not a potential. [5] names verifying G along the lines of [3] as a next step.
- Searched: one web search (causal dynamical triangulations, Newtonian potential, Wilson line correlator) and the papers below. No two-line correlator in causal triangulations found; not exhaustive.

## What it predicts
Nothing that differs from general relativity. If the approach contains Newton's law, ln W − c follows the integral above, scales as m², and its coefficient gives the G ≈ 0.22a² that [5] obtained from volume fluctuations.

## What would kill it
- **The approach fails** if, with slices at least 6 spacings across and the large-scale dimension 4: W − 1 is negative or flat in d beyond 2 spacings; or ln W falls exponentially in d with a range that stays fixed in lattice units as N₄ grows (the Yukawa form of [2]); or the fitted G disagrees with the volume-fluctuation G beyond errors after extrapolation in volume.
- **The design fails** if the d-dependence does not grow with T (then it is slice roughness, not exchange), does not scale as m², or if noise in g_T exceeds a few per cent at affordable sample sizes.

## Not done
No simulation. Noise not estimated. Curvature of the sphere is left out of the kernel: meridian separations scale as cos(τ/R), up to 15% for T = 10, and at d = 12.8 (d/R = 1.4) the S³ Green function should replace 1/d. First order in G only; relativistic corrections at mT ≈ 2 and the reduced short-distance spectral dimension ignored.

## Sources
1. Modanese 1994, "Potential Energy in Quantum Gravity", arXiv:hep-th/9408103. **Opened**: abstract, Secs. 1, 3, 4 to Eq. 38.
2. Hamber & Williams 1994, "Newtonian Potential in Quantum Regge Gravity", arXiv:hep-th/9406163. **Abstract only**; also as summarised in [1, Sec. 1].
3. de Bakker & Smit 1996, arXiv:hep-lat/9604023. **Abstract only.**
4. Dai, Laiho, Schiffer & Unmuth-Yockey 2021, arXiv:2102.04492. **Not opened** here; as described in `cdt-newton-binding`.
5. Ambjørn, Görlich, Jurkiewicz & Loll 2007, arXiv:0712.2485v2. **Opened in full**: Eqs. 1–6, Sec. 3 end, Sec. 4.
6. Ambjørn, Görlich, Jurkiewicz & Loll 2015, "Wilson loops in CDT quantum gravity", arXiv:1504.01065. **Opened in part**: abstract, passages on particle worldlines and measurements.
7. Smit 2021, arXiv:2101.01028. **Abstract only.**
