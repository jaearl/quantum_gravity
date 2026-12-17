# An observable that separates two approaches

- status: open
- tasks: 4365 (partial results, always open); 4373 (a claimed full solution); earlier answers to the same question are on task 757
- tests: all of `constraints/`

## Statement
The approaches surveyed here mostly agree with every test the project tracks, or say nothing about it (`survey/by-test.md`). A quantity on which two approaches give different numbers, both computed, is what an experiment needs to choose between them. None is established.

## Solved when
For two named approaches (or frameworks in `proposals/`), each gives a number for the same measurable quantity, each number is derived from that approach with its assumptions stated, the two differ by more than their combined uncertainty, and a named experiment, planned or possible in principle, could resolve the difference. A difference that depends on a free parameter counts only if the parameter's allowed range is stated and the difference survives over it.

## Where it stands
- `proposals/tensor-ratio-separator/`: the tensor ratio against the scalar tilt, a light purely-virtual spin-2 particle against R² inflation without one. Not yet attacked.
- `proposals/tensor-form-factor-separator/`: the same ratio and the tensor tilt for an entire form factor against a purely virtual spin-2 particle. Planned experiments do not reach it cleanly (its F5). Not yet attacked.
- `proposals/birefringence-separator/`: vacuum birefringence; attacked, and it says itself that the observable does not separate the approaches.
- `survey/by-test.md`, rows `lorentz-violation-photons`, `tensor-modes`, `kerr-ringdown`: where verdicts differ across approaches.

## Partial results
- The three proposals above.
- [fakeon-window-lower-edge](partial/fakeon-window-lower-edge.md): step; the tensor-ratio separator's lower edge at next order: Anselmi–Bianchi–Piva's Eq. 5.29 gives the fakeon factor ρ₀[1 + (3/2)(1 − ρ₀)/N] relative to R² at the same N, so the edge is ρ = 0.109 (N = 50–60), not 1/9; under the source's stricter bound m_χ ≥ 0.312 m_φ (its Eq. 4.15, not adopted there) it is 0.160, and a CMB-S4 null would leave m_χ = 0.312–0.437 m_φ instead of 0.25–0.437.
- [horava-against-gr-limit](partial/horava-against-gr-limit.md): dead end; each low-energy difference between Hořava gravity and the general-relativity limit has an allowed range reaching zero; the largest left is G_C/G_N − 1 down to −12.5%.
- [log-coefficient-no-experiment](partial/log-coefficient-no-experiment.md): dead end; the Schwarzschild entropy logarithm differs by 167/45 between the Euclidean number and Sen's reading of loop quantum gravity, but the loop quantum gravity number is disputed inside that approach and the effect is 1% only at 3.8 Planck masses.
- [rho-beyond-leading-order](partial/rho-beyond-leading-order.md): step; the tensor-ratio separator's kill condition 2 computed: exact mode equations put R² inflation at ρ = 0.957–0.963 for N = 50–60 (not 1), a 4% offset with a 0.007 spread, far below the error on ρ, so the test survives; at the measured tilt the R² ratio is 3.55 × 10⁻³.
- [tensor-power-sign](partial/tensor-power-sign.md): step; the tensor-form-factor separator's F1 sign settled: the tensor power is the local value divided by the operator at the pole, as in Koshelev et al. 2016 and the 2020 paper and as the residue requires; Koshelev, Kumar & Starobinsky 2017 copy the 2016 spectrum with the exponent's sign flipped. So ρ = e^{−H} ≤ 1 and the tilt is blue (+0.070) stand; the literal 2017 sign would put ρ ≥ 1 and need M/m > 4.81.
- [fakeon-bound-reproduced](partial/fakeon-bound-reproduced.md): step; Anselmi–Bianchi–Piva's stricter fakeon bound reproduced from their printed de Sitter scalar Lagrangian (Eq. lv): the fakeon's m(t)² is positive for every k iff m_χ > 0.3116 m_φ (their 0.312). It fails first at k/(aH) ≈ 1.9, just inside the horizon, and for each mode the tachyonic stretch lasts under half an e-fold, except within about 2% of m_φ/4, where a second, superhorizon band opens (below 0.2553 m_φ). The separator's edge 0.160 stands (0.1595–0.1600).
- [tensor-tilt-coefficient](partial/tensor-tilt-coefficient.md): step; the tensor-form-factor separator's kill condition 4 settled: the tilt coefficient is 2/N in ω (the printed 8/N in Koshelev, Kumar & Starobinsky 2017 does not follow from their own power spectrum, and the group's 2020 paper prints 2/N), so the form factor's tilt is +4/N = +0.070 (+0.0704 on the exact R² background), not +0.28; the test survives.
- [litebird-reach-after-cmb-s4](partial/litebird-reach-after-cmb-s4.md): step; the tensor-ratio separator's kill condition 4 settled: CMB-S4 lost DOE/NSF support on 9 July 2025 (project page), and LiteBIRD's opened errors (δr = 1.0 × 10⁻³ total, σ(r=0) = 6.2 × 10⁻⁴ statistical, null limit r < 0.002) put the fakeon window's lower edge only 2.4σ from R² with today's tilt; R² is rejected at 2σ only for m_χ = 0.25–0.41 m_φ and never at 3σ unless the tilt reaches ± 0.002 and systematics are negligible.
- [tilt-measured-higher](partial/tilt-measured-higher.md): step; the tensor-ratio separator's kill condition 5 checked: the Simons Observatory forecasts σ(n_s) = 0.002, but the 2025 tilts (ACT DR6 P-ACT 0.9709, P-ACT-LB 0.9743; SPT-3G CMB-SPA 0.9679, + DESI 0.9726) sit higher. At those values ± 0.002 cuts the tilt's share of the error on ρ by 1.4–1.9 times, not 2. The R² ratio falls to 1.9–3.0 × 10⁻³, and LiteBIRD's lower-edge significance falls from 2.4σ to 1.5–2.3σ (no 2σ range with BAO-including tilts). What limits the separator is the error on r, not the tilt.
- [blue-tilt-out-of-reach](partial/blue-tilt-out-of-reach.md): step; the tensor-form-factor separator's F5 tilt item checked against opened forecasts: LiteBIRD's 1σ bound on n_T is −0.64 at r = 0.0025 (−0.235 at 0.01; Jinno et al. 2023, figure read from its vector data) and SO's σ(n_T) ≈ 0.6 at r ≈ 0.01; σ(n_t) cannot shrink as r falls (Fisher bracket σ(r₀) ≤ σ(r) ≤ σ(r₀) r₀/r), and the form factor's r is below 0.0037 (below 0.001 in the shared window), so its blue tilt (+0.051 to +0.070) is at most 0.11σ for LiteBIRD and 0.16σ with SO added; a 2σ detection needs σ(n_t) ≤ 0.035, 18 times better.

## How to contribute
Compute one approach's number for a quantity another approach has already computed; attack an existing separator; or show that a candidate quantity cannot separate them (a dead end).
