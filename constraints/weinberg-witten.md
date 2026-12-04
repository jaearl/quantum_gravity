# The Weinberg–Witten theorem

- id: weinberg-witten
- kind: theorem
- status: reviewed

## Statement
In a theory with a conserved stress tensor T_{μν} whose matrix elements between one-particle states are Lorentz covariant, massless particles of helicity ±2 obey

**lim_{p'→p} ⟨p'|T_{μν}|p⟩ = 0** [2, Eq. 4],

while carrying energy-momentum requires the limit to be p_μp_ν (relativistic normalisation) [1, Eq. 11]. So **such a theory has no massless particle of spin s > 1 that carries observable energy-momentum** [1, Eq. 14]. A graviton made from its ordinary fields, with that T_{μν}, is excluded.

The companion charge theorem applies to a conserved Lorentz-covariant four-vector current. Every massless particle of spin above ½ must have zero charge under that current [4, Theorem 1, p. 59].

## Why it constrains quantum gravity
A proposal in which the graviton is a bound state or collective mode of a Lorentz-invariant, flat-space field theory must say which assumption it drops.

## Sources
1. Porrati 2008, arXiv:0804.4672v3, Sec. 2, Eqs. 10–15. Re-derives the theorem. **Opened.**
2. Jenkins 2009, "Constraints on emergent gravity", arXiv:0904.0453v2, Secs. III–VI. Essay. **Opened.**
3. McGady & Rodina 2014, arXiv:1311.2938v2, Sec. 5.2: an S-matrix analogue. **Opened** in part.
4. Weinberg & Witten 1980, [“Limits on massless particles”](https://hep.physics.uoc.gr/Erasmus-IP-2013/files/lectures/chiral-symmetry/Weinberg-Witten.pdf), Phys. Lett. B 96, 59–62. **Opened.** Theorems 1–2, Eqs. (1)–(7), and footnote 3.

## Assumptions and scope
1. Flat space with exact Poincaré invariance, and one-particle states of definite helicity.
2. A local T_{μν} exists and is conserved.
3. Its matrix elements between **physical** states are Lorentz tensors. [1] calls this the crucial assumption.
4. The momentum is ∫T_{0μ}, so the forward limit is nonzero.

**Proof idea** [1]: in the frame where p' = −p in space, rotating by θ about p gives the states a phase e^{±2isθ}, but T_{μν} has only components with |m| ≤ 2. For s > 1, 2s > 2, so every matrix element vanishes (computed check).

```check
# About the momentum axis, the two transverse circular components carry
# opposite weights. The time and longitudinal components are invariant.
vector_weights = (-1, 0, 0, 1)
tensor_weights = {a + b for a in vector_weights for b in vector_weights}
max_weight = max(abs(m) for m in tensor_weights)
near(max_weight, 2, rel=0)

# Eq. (13): opposite momenta give opposite rotation weights.
# Eq. (14): a nonzero matrix element needs their difference in tensor_weights.
weight_gap_per_unit_spin = abs(1 - (-1))
near(max_weight / weight_gap_per_unit_spin, 1, rel=0)
for helicity in (-2, 2):
    assert helicity - (-helicity) not in tensor_weights
assert 1 - (-1) in tensor_weights  # The selection rule permits the boundary.
```

## How a theory is tested against it
Ask which of these holds, after [2]'s list:

- **(a) No stress tensor** in the underlying theory.
- **(b) Fundamental gauge invariance**, under which T_{μν} is not invariant, as in general relativity.
- **(c) Emergent space-time**, different from the one the underlying theory lives in, with emergent gauge invariance there.
- **(d) Non-relativistic gravitons:** Lorentz invariance broken in the graviton sector.

- **Pass:** it names one and shows that its T_{μν} behaves that way.
- **Fail:** it keeps all four assumptions and claims a massless spin-2 state.
- **Escape with a cost:** (d) must also pass `gw-speed`, `equivalence-principle` and Lorentz tests. [2] argues that the violation in gravity sets the size of equivalence-principle violation.
- **Not enough:** showing that a spin-2 pole appears in some approximation, without addressing T_{μν}.

## Caveats
- **General relativity is not excluded:** its graviton stress tensor is not gauge invariant, so assumption 3 fails [1].
- **What "emergent" covers:** the theorem limits gravitons emerging in the *same* space-time. [2] files some known examples under (a) and (c); whether a given theory belongs there is for the Survey.
- **Massive or infrared-regulated gravitons:** the proof uses exactly massless helicity states. A tiny mass is not covered, and then `graviton-mass` applies (judgment).
- **Curved backgrounds:** not covered directly. [2] expects a de Sitter analogue to face the same choice.
- **Extensions:** [1] extends the argument to theories without a gauge-invariant stress tensor and concludes that massless particles interacting with gravity in Minkowski space have spin at most two.
- **Essay:** [2] is an essay. Its size estimates for (d), and its use of cosmic-ray limits, are arguments rather than theorems.
- **Forward limit:** [4, p. 60, footnote 3] defines the charge and momentum through a limit from nonzero spacelike momentum transfer. Using the matrix element evaluated at exactly zero transfer instead would require an additional continuity assumption.
