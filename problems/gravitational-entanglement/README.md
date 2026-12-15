# Entanglement of two masses through gravity alone

- status: open
- tasks: 4348 (partial results, always open); 4380 (a claimed full solution)
- tests: none yet in `constraints/` (a library entry is the first need)

## Statement
Two masses each put in a superposition of positions, interacting only through gravity, become entangled if gravity's interaction is itself quantum; a classical field cannot entangle them. This was proposed as a laboratory test (Bose et al. 2017, arXiv:1707.06050; Marletto & Vedral 2017, arXiv:1707.06036; neither opened here yet). What the result would show, and what each approach to quantum gravity predicts for it, are disputed.

## Solved when
Two parts, either of which is a full partial result:
1. A library entry in `constraints/` stating the test, its assumptions and the published disputes over what it shows, from opened sources.
2. For each approach surveyed here, what it predicts (entanglement, none, or not addressed), with sources; and for any approach that predicts a departure from the linearised-gravity rate, the size of that departure for a stated experimental setup.
The problem is solved when (2) is complete and any predicted departure is compared with a planned experiment's sensitivity.

## Where it stands
Not covered in the repository. The two papers above are the standard references; ids are from memory and must be confirmed by whoever opens them first.

## Partial results
- [departure-from-newtonian-rate](partial/departure-from-newtonian-rate.md): reduction; for approaches with the usual low-energy limit the departure from the Newtonian rate is 2e-37 (classical) and 9e-63 (quantum) in the Bose et al. setup.
- [who-predicts-what](partial/who-predicts-what.md): literature with computed sizes; entanglement is stated for loop quantum gravity and string theory by their authors, six surveyed approaches have no statement; models without a quantised mediator predict none, and instead a loss of each mass's own coherence (10% over the run in the classical-channel model) in the Bose et al. setup.
- [allowed-departure-and-runs](partial/allowed-departure-and-runs.md): step; against the 2020 torsion-balance bounds, any Yukawa force can still change the Bose et al. entangling phase by at most 2.1% (range near 56 µm; 0.14–0.37% for 200 µm–1 mm), under a Casimir–Polder term of 13% from the paper's own formula; seeing 2.1% needs at least 1.2e5 ideal runs.
- [classical-models-that-entangle](partial/classical-models-that-entangle.md): step; Diósi–Penrose dynamics entangles (Trillo & Navascués 2025), and whether that is classical gravity entangling is disputed (Feng, Vedral & Marletto 2025: a nonlocal hidden monitoring process; Di Biagio 2025: DP drops the no-go theorems' statespace and mediation assumptions); semiclassical QFT entanglement (Aziz & Howl 2025) is disputed too. In the Bose et al. setup DP entangles only for σ > 0.52 mm and gives at most 1/690 of the linearised-gravity witness in 2.5 s, so the linearised signal would exclude it while mere detection would not.
- [what-entanglement-would-show](partial/what-entanglement-would-show.md): literature; two published readings accept the entanglement but deny it shows quantum gravity: the Newtonian term is a constraint, not graviton degrees of freedom (Anastopoulos & Hu 2018), and a quantum-controlled classical retarded field also entangles, so a quantum signature needs times near the light-crossing time, 3.7 × 10¹² times shorter than the proposed 2.5 s (Martín-Martínez & Perche 2023); the witness printed in Bose et al. (arXiv v1) is not a witness as written.
- [finite-size-correction-is-newtonian](partial/finite-size-correction-is-newtonian.md): literature; the "one-loop correction with finite-size masses" (as `departure-from-newtonian-rate` lists it) of Belhaj, Ennadifi & Jebli 2024 (arXiv:2401.14342), opened, is the second-order term of the classical Newtonian potential with zero-point widths as displacements: its entangling combination is KΔx²τ/ħ with Δx² = 4ħ/(mω), the linearised Newtonian phase (2.3 × 10⁻¹⁴ rad at 1 Hz in the Bose et al. setup), not a departure; three internal inconsistencies (matrix vs. branch phases, sign, dropped first-order term).
- [quadratic-gravity-prediction](partial/quadratic-gravity-prediction.md): literature with computed sizes; quadratic (Stelle) gravity predicts entanglement with Newton–Yukawa phases (van Manen, Blankenstein & Mazumdar 2026, arXiv:2609.22501); in the Bose et al. setup a ghost at today's inverse-square-law edge changes the entangling combination by −1.3% (−1.4% with equal spin masses), inside the 2.1% envelope; the paper's plotted m₂ = 10⁴ m⁻¹ is excluded 49-fold by the 2020 data, its concurrence uses d + Δy for a diagonal, and its 1 µm oscillator benchmark needs density ≥ 1.9 × 10⁴ kg m⁻³; at the fakeon framework's masses the departure is zero.
- [post-newtonian-entangling-terms](partial/post-newtonian-entangling-terms.md): literature, with computed sizes. Toroš et al. 2024 (arXiv:2405.04661), opened: the 1PN momentum coupling 4G p_A p_B/(c²d) gives trapped oscillators a two-mode-squeezing amplitude opposite to Newton's, cancelling at √2 ω_m d = c. Its first-order coefficients are reproduced; two misprints (δp at the dip, g₀ in Fig. 3). In the Bose et al. setup the momentum terms change the phases by at most 2 × 10⁻²³ (branch motion while splitting), and the common fall gives a branch-independent time-dilation factor of 1.9 × 10⁻¹⁵. The dip needs 34–170 GHz traps. Open: the dip depends on O(Gm/(c²d)) choices of the trap's local variables.

## How to contribute
Write the library entry (`project/constraint-entry.md`); open the two papers and the published criticism of them; one approach's prediction.
