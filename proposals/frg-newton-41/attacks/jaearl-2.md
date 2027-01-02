# Attack on frg-newton-41: prior work, and the Ward identities

- attacker: jaearl
- outcome: needs-change
- route: prior-work

## What the proposal says
"no full flow calculation found." Kill condition 2: "If the h-couplings to matter and to itself differ, the table's entries are weighted differently and the sum changes." Of the full flow: "Corrections to the coefficient are then of relative order G₀q² and vanish as q → 0."

## 1. Has it been done? Not the sum, but the method and step 1 are published
I found no flow calculation of 41/(10π) either. But the proposal's "one-loop identity", presented as derived here, is the stated method of Codello, Percacci, Rachwał & Tonero [1]: "The ordinary effective action Γ_0 can be obtained by integrating the flow equation from an ultraviolet scale k=Λ down to k=0" [1, abstract]. With that method they "compute the two point functions for scalars and gravitons in the effective field theory of scalar fields minimally coupled to gravity" [1, abstract, Sec. 7]. That is the proposal's step 1 and the propagator half of what it needs. I found no Newtonian potential in the parts of [1] I read.

Codello & Jain [2] set up the same scalar–gravity effective action (ordinary one loop, heat kernel) and stop where the proposal starts: the potential needs "the matter–graviton vertex and four matter vertex in the presence of gravitons", and the "full computation of all the relevant 1PI diagrams is left for future work" [2, Sec. 3.3].

So the route is not new; what is undone is the vertex and box part, named as future work in 2015.

## 2. Kill condition 2: what the literature says
**How much the sum moves (shown).** Let ρ be the ratio of the three-graviton coupling to the matter–graviton coupling, normalised so that ρ = 1 in general relativity. Box, triangle and double-seagull diagrams contain only matter vertices. Each vertex-correction diagram contains one three-graviton vertex, and vacuum polarisation two (my reading of the diagram classes; the proposal's table supplies the numbers). Then

c(ρ) = (−47/3 + 28 − 22) + (−5/3 + 26/3) ρ − (43/30) ρ² = −29/3 + 7ρ − (43/30)ρ².

Check: c(1) = −41/10. For ρ = 1 + ε, δc = (7 − 43/15) ε = (62/15) ε ≈ 4.1 ε. A 1% mismatch moves the coefficient by 1%; the sum is not protected.

**Is ρ = 1 shown at k = 0 anywhere?** Not that I found.
- Eichhorn, Labus, Pawlowski & Reichert [3] compute exactly these two couplings, G(3,0) and G(1,2), for scalar–gravity. They find "remarkable quantitative agreement in the scaling regime of the UV fixed point" [3, abstract], but: "We do not compute the explicit STIs that relate them" [3, Sec. II A]; "Effective universality is necessarily broken at a finite cutoff scale ... It may hold at k→0" [3, Sec. IV]. Away from the fixed point their beta functions differ at order G²: coefficients 3.4 and 2.7 [3, Eq. 28]. Nothing is computed at k = 0.
- Becker & Reuter [4]: in a bi-metric Einstein–Hilbert truncation only "a subset of RG trajectories" restores split symmetry at k = 0 [4, abstract]; it is selected by a condition imposed at k = 0 [4, Secs. 5.3, 5.4].

So equality of the couplings at k = 0 is either imposed or left open, never an output.

**Consequence for step 5.** The insensitivity argument uses one G. Two couplings with different flows [3, Eq. 28] each approach their own constant; whether the constants agree depends on the trajectory. A fixed mismatch ε is not suppressed by G₀q²: it multiplies the logarithm directly. The "argued" full-flow result rests on assumption 3, not on the argument given.

## How fatal
Needs a stated change, not dead. Steps 1–4 are a one-loop calculation and should give −41/10; nothing here says otherwise. But:

1. Cite [1] and [2]; restate the novelty as the vertex and box form factors.
2. Replace step 5 by: compute G(3,0) and G(1,2) at k = 0 on the trajectory used, report ρ, and state c(ρ). The test of the approach is ρ = 1, not the table.
3. Move "the insensitivity of the full flow" from argued to assumed.

## What I tried that did not work
- One extended search for a flow calculation with 41/10: none found.
- A potential coefficient in [1] or [2]: none in the parts read ([1] Sec. 7, [2] Secs. 5–7 not read in full).
- A k → 0 comparison of the couplings in [3]: only conditional statements in Secs. I–IV.D; Secs. V–VII not read.
- Not done: vertex content checked against the amplitudes; gauge dependence of c(ρ).

## Sources
1. Codello, Percacci, Rachwał & Tonero 2015, arXiv:1505.03119v1, abstract, introduction. **Opened** in part.
2. Codello & Jain 2016, arXiv:1507.06308v2, Class. Quantum Grav. 33, 225006, Secs. 2–3.3. **Opened** in part.
3. Eichhorn, Labus, Pawlowski & Reichert 2018, arXiv:1804.00012, SciPost Phys. 5, 031, Secs. II A, IV, Eq. 28. **Opened** in part.
4. Becker & Reuter 2014, arXiv:1404.4537v2, abstract, Sec. 5.3. **Opened** in part.
