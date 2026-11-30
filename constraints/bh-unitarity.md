# Unitarity of black hole evaporation and the Page curve

- id: bh-unitarity
- kind: widely-held-expectation
- status: reviewed

## Statement
**Expected:** a black hole formed from a pure state evaporates to a pure state. The radiation's entropy S_R then rises while it is the smaller system and falls back to zero, turning over at the Page time, when the radiation's entropy equals the hole's remaining A/4G. This is the Page curve.

Semiclassical calculations instead give an S_R that keeps rising.

## Why it constrains quantum gravity
A theory must say what the final state is. Unitarity, or its failure, separates theories more sharply than most low-energy tests.

## Sources
1. Page 1993, Phys. Rev. Lett. 71, 1291, arXiv:gr-qc/9305007v2. **Abstract opened.**
2. Page 1993, arXiv:hep-th/9306083v2, opening and subsystem argument. **Opened** in part.
3. Mathur 2009, arXiv:0909.1038v2. **Abstract and opening read.**
4. Almheiri, Marolf, Polchinski & Sully 2013, arXiv:1207.3123v4. **Abstract and introduction opened.**
5. Penington 2019, arXiv:1905.08255v3. **Abstract opened.**
6. Almheiri, Engelhardt, Marolf & Maxfield 2019, arXiv:1905.08762v3. **Abstract opened.**
7. Almheiri et al. 2020, "The entropy of Hawking radiation", arXiv:2006.06872v1, Secs. 3, 8, 11.2. Review. **Opened.**
8. Unruh & Wald 2017, "Information Loss", arXiv:1703.02140v1, abstract and Sec. I. **Opened** in part.

## Assumptions and scope
**Proved (about what they assume):**
- For a random pure state of dimension mn, 1 ≪ m ≤ n, the smaller part's average entropy is about ln m − m/2n [1]. This is about random states. Using it for radiation is an assumption; [2] calls it a reasonable first guess.

**Argued:**
- [3]: small corrections to the leading Hawking calculation cannot remove the entanglement, so traditional horizon physics and locality force mixed states or remnants.
- [4]: pure radiation, effective field theory outside the horizon, and nothing unusual at the horizon cannot all be true.

**Calculated:**
- With gravity coupled to a bath, a new quantum extremal surface appears and the entropy formula gives the Page curve: [5] in AdS/CFT with absorbing boundaries, [6] in two-dimensional gravity with matter.
- [7] explains it with islands and replica wormholes.

**Expected, not shown:** the same for realistic black holes in flat space without a cutoff surface; the exact state.

## How a theory is tested against it
- **Pass (unitary):** derives S_R(t) that returns to zero, with a mechanism, for a black hole that evaporates fully.
- **Pass (not unitary):** derives a definite mixed final state and shows that its low-energy physics is consistent.
- **Partial:** the entropy curve only, or only in AdS or two dimensions.
- **Fail:** assumes unitarity or information loss and calls it a result.

Say which assumption of [4] is given up.

## Caveats
**What the calculations leave open, by [7]'s own account:**
- that the area term counts microstates is an assumption (the "central dogma"), with strong evidence from string theory;
- individual S-matrix or density-matrix elements are not obtained;
- the Euclidean path integral's contour and saddles are not precisely defined. Some theories might lack the wormholes, making Hawking's picture accurate there, though the authors suspect those are not fully consistent;
- the cutoff surface, best understood at the boundary of AdS.

**Who disagrees:**
- [8]: the authors believe information is lost, and argue that pure-to-mixed evolution violates no fundamental principle. They hold open a pure final state through entanglement with the vacuum.
- [3]: unitarity needs horizon-scale structure ("fuzzballs"), and AdS/CFT does not explain the problem away.
- [4]: perhaps a firewall.

**Not observed.** Evaporation itself has not been seen; see `hawking-temperature`.
