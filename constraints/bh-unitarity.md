# Unitarity of black hole evaporation and the Page curve

- id: bh-unitarity
- kind: widely-held-expectation
- status: reviewed

## Statement
**Expected:** a black hole formed from a pure state evaporates to a pure state. The radiation's entropy S_R then rises while it is the smaller system and falls back to zero, turning over at the Page time, when the radiation's entropy equals the hole's remaining A/4G [5, Sec. 1; 7, Sec. 5]. This is the Page curve.

Semiclassical calculations instead give an S_R that keeps rising [7, Sec. 5].

**Calculated:** a large four-dimensional Schwarzschild hole emitting only photons and gravitons makes coarse-grained radiation entropy 1.4847 times as fast as A/4G falls. They meet at 0.538 of the lifetime, with 0.598 of the initial entropy left [9, Eqs. 2, 8, 11], not at half.

```check
beta = 1.4847                      # [9, Eq. 2]: dS_rad/dt over -dS_BH/dt, photons and gravitons
left = beta / (1 + beta)           # S_BH = beta (S_0 - S_BH), with S_BH = 4 pi M^2
near(left, 0.5975, rel=1e-3)       # [9, Eq. 11]
near(left ** 0.5, 0.7730, rel=1e-3)        # [9, Eq. 10]: mass at the Page time over initial mass
near(1 - left ** 1.5, 0.5381, rel=1e-3)    # [9, Eq. 8]: lifetime goes as M^3 [9, Eq. 4]
near(1 - 0.5 ** 1.5, 0.6464, rel=1e-3)     # time to lose half the area, if beta were 1
t_decay_yr = 1.159e67              # [9, Eq. 4], one solar mass
near(0.5381 * t_decay_yr, 6.24e66, rel=2e-3)
```

## Why it constrains quantum gravity
A theory must say what the final state is. Unitarity, or its failure, separates theories sharply.

## Sources
1. Page 1993, Phys. Rev. Lett. 71, 1291, arXiv:gr-qc/9305007v2, whole letter (it has no sections). **Opened.**
2. Page 1993, arXiv:hep-th/9306083v2, opening and subsystem argument. **Opened** in part.
3. Mathur 2009, arXiv:0909.1038v2, abstract, Secs. 5.2 (Theorem 1), 6, 7.1, 8; Sec. 9 in part. **Opened** in part.
4. Almheiri, Marolf, Polchinski & Sully 2013, arXiv:1207.3123v4, abstract, Sec. 1; Sec. 1.2 opening. **Opened** in part.
5. Penington 2019, arXiv:1905.08255v3, abstract, Sec. 1; Sec. 2.3 in part. **Opened** in part.
6. Almheiri, Engelhardt, Marolf & Maxfield 2019, arXiv:1905.08762v3, abstract, Secs. 4.5, 4.6; Sec. 6 opening. **Opened** in part.
7. Almheiri et al. 2020, "The entropy of Hawking radiation", arXiv:2006.06872v1, Secs. 3, 8, 11.2; Sec. 5 in part. Review. **Opened** in part.
8. Unruh & Wald 2017, "Information Loss", arXiv:1703.02140v1, abstract and Sec. I. **Opened** in part.
9. Page 2013, "Time Dependence of Hawking Radiation Entropy", arXiv:1301.4995, abstract, Eqs. 1 to 12 and the text between them. **Opened** in part.

## Assumptions and scope
**Proved (about what they assume):**
- For a random pure state of dimension mn, 1 ≪ m ≤ n, the smaller part's average entropy is about ln m − m/2n [1, Eq. 10]; the exact sum is conjectured. Using it for radiation is an assumption; [2] calls it a reasonable first guess.

**Argued:**
- [3]: if each emitted pair is within ε of Hawking's state, the entanglement entropy rises by at least ln 2 − 2ε per pair [3, Sec. 5.2], so local evolution and an information-free horizon force mixed states or remnants [3, Sec. 6].
- [4]: pure radiation, effective field theory outside the horizon, and nothing unusual at the horizon cannot all be true [4, abstract]. It is framed for a hole older than the Page time and builds on [3] [4, Sec. 1].

**Calculated:**
- With gravity coupled to a bath, a new quantum extremal surface appears and the entropy formula gives the Page curve: [5, Sec. 1] in AdS/CFT with absorbing boundaries, [6, Secs. 4.5, 4.6] in two-dimensional gravity with matter.
- [7] explains it with islands and replica wormholes.

**Expected, not shown:** the same for realistic holes in flat space without a cutoff surface; the exact state.

## How a theory is tested against it
- **Pass (unitary):** derives S_R(t) that returns to zero, with a mechanism, for a hole that evaporates fully.
- **Pass (not unitary):** derives a definite mixed final state with consistent low-energy physics.
- **Partial:** the entropy curve only, or only in AdS or two dimensions.
- **Fail:** assumes either outcome and calls it a result.

Say which assumption of [4] is given up.

## Caveats
**What the calculations leave open:**
- [6]: its result "does not resolve the information paradox"; it supposes the formula gives the fine-grained entropy, and the bath's computed state lacks the needed correlations [6, Sec. 4.5].

**By [7]'s own account:**
- that the area term counts microstates is assumed (the "central dogma"), with string-theory evidence;
- S-matrix or density-matrix elements are not obtained;
- the Euclidean path integral's contour and saddles are not precisely defined; theories lacking the wormholes might make Hawking's picture accurate, though the authors suspect those are inconsistent;
- the cutoff surface, best understood at the boundary of AdS.

**Who disagrees:**
- [8]: information is lost, and pure-to-mixed evolution violates no fundamental principle. A pure final state through entanglement with the vacuum is held open.
- [3]: unitarity needs horizon-scale structure ("fuzzballs") [3, Sec. 9], and invoking AdS/CFT is circular [3, Sec. 8].
- [4]: perhaps the infalling observer burns up [4, abstract].

**Not observed.** Evaporation has not been seen; see `hawking-temperature`.
