# How loop quantum gravity escapes the Weinberg–Witten theorem

- id: ww-loop-quantum-gravity
- kind: note
- status: speculative

Answers task 760 for loop quantum gravity. No opened source applies the theorem to this approach; the argument is my inference. `ww-asymptotic-safety` treats another approach.

## The idea
The theorem forbids a massless spin-2 particle whose energy is measured by a local, conserved, Lorentz-covariant stress tensor. Loop quantum gravity quantises general relativity with its constraints, and in the canonical theory the only observables its own literature has are the energy, momentum and angular momentum defined as surface integrals at spatial infinity. So no local stress tensor is among the known observables. The energy itself can still be written as a volume integral: classically, every local conservation law of vacuum general relativity is an exact form plus a topological term, and the exact part integrates to the ADM charges at infinity [3]. What fails is not the existence of a density but its gauge invariance and the Lorentz covariance of its matrix elements between physical states. This is general relativity's escape carried into the quantum theory. It holds only if the constraints survive quantisation and a graviton exists; both are disputed.

## Assumptions
1. The asymptotically flat canonical theory of [2], with physical states solving the constraints.
2. A Dirac observable commutes weakly with the constraints, as [2, Sec. 1] defines it.
3. A massless helicity-2 excitation exists at low energy. Not established: `graviton-spin2` is `contested`.
4. The classical structure found in [3] (local conserved currents are exact forms plus topological terms) has a quantum counterpart. Not shown.

## Mathematical structure: the theorem's assumptions in turn
Numbering from `constraints/weinberg-witten.md`.

**1. Flat space, exact Poincaré invariance, one-particle helicity states.** *Not available in the bulk; partly available at infinity.* The propagator literature says that in background-independent quantum gravity there is "no energy to minimize and no global Poincaré invariance" [4, Sec. 2.3]; flat space enters through a boundary state peaked on a boundary geometry [4, Introduction]. In the asymptotically flat theory, [2] quantises time translations, spatial translations and rotations at infinity and finds no anomaly [2, Sec. 4]. That is enough to define energy, momentum and helicity. [2] does "not address the more difficult problem of how to define a boost quantum operator", so "Lorentz tensor" in assumption 3 has no meaning yet. *Inference:* neither met nor refuted. The covariance shown in [5] is local SL(2,C) covariance; its text does not mention Poincaré or asymptotic symmetry.

**2. A local, conserved T_{μν} exists.** *Not shown to fail; what is missing is gauge invariance (see 3).* [2, Sec. 1]: no Dirac observables were known in classical or quantum gravity "except for the asymptotically flat case", where the Poincaré generators at spatial infinity form an algebra of them; that is a statement about what was known, not a no-go. The classical no-go of [3] is for a closed universe: there are no non-trivial observables for closed universes built as local functionals, because every local conservation law of the vacuum Einstein equations is an exact form dα plus a topological term [3, Eq. 4 and the paragraph after it], and with no boundary the integral of dα vanishes. In the asymptotically flat case [3] says the opposite for the charges: the energy, momentum and angular momentum "can be viewed as local functionals", the integral of dα becoming an integral of α over the sphere at infinity [3, paragraph after Eq. 4]. *Inference:* so a local conserved current whose integral is the graviton's momentum is not excluded classically. [3] restricts its form, in the vacuum, to dα plus a topological term (up to terms vanishing on shell); it says nothing about whether such a current can be gauge invariant or have Lorentz-tensor matrix elements, which is what the theorem needs. Those properties are assumption 3.

**3. Its matrix elements between physical states are Lorentz tensors.** *Fails, more strongly than in perturbative general relativity.* [1, Sec. 2] says the graviton fails this because diffeomorphisms are a gauge invariance and its "stress-energy tensor is not gauge invariant". In the canonical theory an operator that does not commute with the constraints does not leave the physical Hilbert space invariant [2, Sec. 1]. *Inference:* ⟨p′|T_{μν}(x)|p⟩ between physical states is then not defined without gauge fixing, and a gauge-fixed version depends on the gauge. The propagator calculation fixes a temporal gauge [4, Sec. 2.3].

**4. The momentum is ∫T_{0μ}.** *Not shown to fail.* [2, Sec. 3] says there are many classically weakly identical ways to write the ADM Hamiltonian and chooses to quantise "a form which is a pure surface integral", because that operator is nearly diagonal on spin networks. That is a choice of representation; by Stokes' theorem the same charge has volume representations [3, paragraph after Eq. 4]. *Inference:* the surface form shows only that the quantised energy in [2] is not written as a density, not that no density exists. Whether a quantum volume representation exists, and with what gauge and covariance properties, is open (rigour item 3).

**So the escape argued for is the entry's (b), fundamental gauge invariance: any local density for the graviton's momentum is, on this reading, not gauge invariant, so its matrix elements between physical states are not Lorentz tensors (assumption 3).** This rests on assumption 3 alone; assumptions 2 and 4 are not shown to fail. Nothing in [2]–[5] claims (c) or (d).

## What survives of the theorem
[1] extends the theorem to theories with no gauge-invariant stress tensor, letting matrix elements depend on unphysical polarisations [1, Sec. 3, Eq. 18]; its abstract concludes that massless particles interacting with gravity have spin at most two. *Inference:* that is the condition a graviton here would have to meet. It needs the soft-graviton coupling, which no opened source computes in this approach.

## What would make it rigorous
1. A boost operator at infinity, and the full Poincaré algebra without anomaly; [2] has the little group only.
2. One-graviton states: eigenstates of the energy and momentum of [2] with E = |P| and helicity ±2. [4] computes a two-point function, not such states.
3. For the asymptotically flat quantum theory, a statement restricted to the theorem's object: no operator built as the integral of a local density that commutes with the constraints (gauge transformations of compact support) has Lorentz-tensor matrix elements between physical one-graviton states with forward limit p_μp_ν. Neither [3], which is classical, vacuum and for closed universes in its no-go, nor [2], which reports the observables known in 1997, establishes this.
4. Linearised diffeomorphism invariance at low energy; see `gr-limit`, `graviton-spin2`.
5. The same check with matter present; [3] is vacuum only.

## What it has been checked against
- `weinberg-witten`: argued, not computed. Names (b), in the form (a).
- `graviton-spin2`, `gr-limit`: assumed, both unsettled in the survey.
- Others: not applicable.

## How it differs from existing approaches
- Carlip lists broken Lorentz invariance, nonlocality, no spin-two field below the emergence scale, and emergent space-time, and says the interplay of gauge and Lorentz invariance "provides the loophole" in general relativity [6, Sec. 3.7]. Loop quantum gravity is not mentioned.
- Barceló et al. say there are "no local observables in the Dirac sense" in any quantum gravity theory [7, Sec. I] and answer the theorem by emergent gauge symmetry [7, Sec. IV.1]. They name loop quantum gravity but do not apply the theorem to it.
- Searched 2 December 2026: two web searches combining the theorem with loop quantum gravity, spin foams, spin networks, group field theory and "background independent". Besides [6], [7] and papers in the survey cell, only forum posts.
- What is added is small: assigning the escape through [2] and [3], and naming what is missing.

## What it predicts
Nothing distinguishable from general relativity.

## What would kill it
- A Dirac observable that is a conserved local density with the graviton's momentum as its integral, and whose matrix elements between physical one-graviton states are Lorentz tensors. Models that deparametrise gravity with dust have a "physical Hamiltonian" [8, abstract]; I have not examined its density. Its existence alone would not decide the escape: one would have to check each remaining hypothesis (Poincaré invariance and helicity states, covariance of the matrix elements, the forward limit), and distinguish locality in the dust's relational coordinates from the theorem's space-time-local tensor. Depending on which fails, the escape there could be (b), (c) or (d).
- Proof that the quantum constraints are anomalous, so that states are not diffeomorphism invariant: escape (b) is then unavailable.
- No massless helicity-2 excitation in the theory: the question lapses.
- A published treatment concluding otherwise.

## Sources
1. Porrati 2008, arXiv:0804.4672v3, abstract, Sec. 2, Sec. 3 to Eq. 18. **Opened** in part.
2. Thiemann 1998, "QSD VI", Class. Quant. Grav. 15, 1463, arXiv:gr-qc/9705020, abstract, Secs. 1, 3 (opening), 4 (searched). **Opened** in part.
3. Torre 1993, "Gravitational observables and local symmetries", Phys. Rev. D 48, R2373, arXiv:gr-qc/9306030, Eq. 4 and the paragraphs before and after it (numbering from the arXiv TeX). **Opened**, whole text.
4. Bianchi, Modesto, Rovelli & Speziale 2006, "Graviton propagator in loop quantum gravity", arXiv:gr-qc/0604044v2, Introduction, Secs. 2.2–2.3. **Opened** in part.
5. Rovelli & Speziale 2011, "Lorentz covariance of loop quantum gravity", arXiv:1012.1739v3. Abstract read; text searched for "Poincaré", "global", "asymptotic". **Opened** in part.
6. Carlip 2012, "Challenges for emergent gravity", arXiv:1207.2504v1, Sec. 3.7. **Opened** in part.
7. Barceló, Carballo-Rubio, Garay & García-Moreno 2021, Appl. Sci. 11, 8763, arXiv:2108.06582v1, Secs. I, IV.1. **Opened** in part.
8. Giesel & Thiemann 2010, "Algebraic quantum gravity (AQG) IV", arXiv:0711.0119. **Abstract opened.**
