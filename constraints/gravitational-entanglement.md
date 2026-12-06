# Entanglement of two masses through gravity alone

- id: gravitational-entanglement
- kind: widely-held-expectation
- status: speculative

## Statement
**Expected:** two masses, each in a superposition of two positions and interacting only through gravity, become entangled. Each pair of branches at separation r gains the phase G m₁m₂τ/(ħr) [1, Eqs. 1–3 and the estimate that follows]. For 10⁻¹⁴ kg masses, branches 250 µm apart, closest approach 200 µm and τ = 2.5 s, the largest phase is 0.79 rad.

**Not observed.** No experiment has entangled two masses gravitationally.

```check
G, hbar = 6.6743e-11, 1.054572e-34
m, tau = 1e-14, 2.5                 # [1]: masses and free-fall time
dx, close = 250e-6, 200e-6          # [1]: superposition size, closest approach
d = close + dx                      # centre-to-centre distance, 450 micrometres
phase = lambda r: G * m * m * tau / (hbar * r)
near(phase(close), 0.79, rel=0.01)                 # closest branches
near(phase(close) - phase(d), 0.44, rel=0.02)      # relative to equal branches
near(phase(d + dx) - phase(d), -0.13, rel=0.04)    # farthest branches
```

## Why it constrains quantum gravity
Any theory whose low-energy limit is Newtonian gravity acting on quantum matter gives this phase. A theory in which gravity is a classical channel gives decoherence without entanglement [5]. The experiment would separate the two classes, at energies far below the Planck scale.

## Sources
1. Bose et al. 2017, "A Spin Entanglement Witness for Quantum Gravity", Phys. Rev. Lett. 119, 240401, arXiv:1707.06050. **Opened** (whole letter; it has no sections).
2. Marletto & Vedral 2017, "Gravitationally-induced entanglement between two massive particles is sufficient evidence of quantum effects in gravity", Phys. Rev. Lett. 119, 240402, arXiv:1707.06036, abstract, the general argument, the proposal. **Opened** in part.
3. Hall & Reginatto 2018, "On two recent proposals for witnessing nonclassical gravity", J. Phys. A 51, 085303, arXiv:1707.07974, abstract, Sec. 5. **Opened** in part.
4. Fragkos, Kopp & Pikovski 2022, "On inference of quantization from gravitationally induced entanglement", arXiv:2206.00558, abstract, Sec. 4.2 opening. **Opened** in part.
5. Kafri, Taylor & Milburn 2014, "A classical channel model for gravitational decoherence", arXiv:1401.0946, abstract. **Abstract opened.**
6. `problems/gravitational-entanglement/partial/departure-from-newtonian-rate.md` (corrections to the phase).

## Assumptions and scope
**Proved (about what they assume):**
- Local operations and classical communication cannot create entanglement; [1] applies this assuming gravity is mediated by a field and is not a direct interaction at a distance, and concludes "the mediating gravitational field is necessarily quantum mechanical in nature".
- [2] argues that a mediator with a single observable cannot entangle two systems that each interact only with it. The argument "does not assume any specific dynamics"; its stated assumption is locality.

**Calculated:**
- The phases above, from the Newtonian potential [1]. [1] quotes relative phases of about 0.7 and −0.2; the differences computed here are 0.44 and −0.13 (the check), while 0.79 and 0.23 are the branch phases themselves.
- Corrections from general relativity as an effective field theory are below 10⁻³⁶ of the phase for this setup [6].
- A classical-channel model reproducing the Newtonian force between two resonators "cannot create entanglement" and decoheres them at a rate of order the gravitational coupling [5, abstract].

**Expected, not shown:** that the superpositions can be made and kept. [1] needs pressure 10⁻¹⁵ Pa and 0.15 K for the collisional decoherence time to match the 3.5 s fall, and keeps the Casimir–Polder interaction at a tenth of gravity by the 200 µm closest approach.

## How a theory is tested against it
- **Pass:** derives the entangling phase for two slow masses, or a stated departure with its size for a given setup.
- **Pass (no entanglement):** derives decoherence or another definite outcome for the same setup.
- **Partial:** states which outcome without a rate.
- **Fail:** says nothing about a mass in superposition as a source.

Say whether the theory's mediator is local and quantised; the dispute below turns on it.

## Caveats
**Who disagrees about what entanglement would show:**
- [3]: the no-go claim is supported only for a limited class of quantum-classical models; explicit counterexamples exist in the configuration-ensemble model, so "neither proposal provides a definitive test of nonclassical gravity" [3, abstract]. The counterexamples are not models of gravity; whether its gravitational model entangles is left undetermined [3, Sec. 5].
- [4]: the same entanglement can be described with mediators or with non-local processes; "relativity does not dictate a local channel" [4, abstract]; in a gauge fixed before quantising, no unphysical gravitons appear [4, Sec. 4.2]. It grants that the experiment probes how superposed matter sources gravity.

**Other limits:**
- The Newtonian phase does not involve gravitons on shell; inferring quantised radiation needs the locality assumption of [1, 2].
- Spontaneous-collapse models would destroy the coherence first [1].
- Published replies to [3, 4] were not searched for here.
