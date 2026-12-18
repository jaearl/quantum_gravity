# Leading quantum correction to the Newtonian potential

- id: newton-quantum-correction
- kind: established-calculation
- status: reviewed

## Statement
For two slow, spinless masses far apart, general relativity treated as an effective field theory gives [1, Eq. 44; c and ħ restored]

**V(r) = −(G m₁m₂/r) [ 1 + 3 G(m₁+m₂)/(c²r) + (41/10π) Għ/(c³r²) ]**

The second term is classical and depends on how the potential is defined. The third is quantum. Computed: it is about 3.4 × 10⁻⁴⁰ at r = 1 fm, so [1] calls it too small to observe.

```check
# Size of the quantum term in the bracket at r = 1 fm (CODATA 2018 constants).
import math
G, hbar, c = 6.67430e-11, 1.054571817e-34, 2.99792458e8   # SI
r = 1e-15                                                 # m, 1 fm
near(41 / (10 * math.pi) * G * hbar / (c**3 * r**2), 3.4e-40, rel=0.02)
```

## Why it constrains quantum gravity
The correction comes from non-analytic terms (√(−q²) and q² ln(−q²)) due to massless particles at low energy. [1] says it is uniquely predicted for any quantum theory of gravity that reduces to general relativity in that limit; [3] says the same for theories with the same low-energy degrees of freedom. It is a rare definite number to match.

## Sources
1. Bjerrum-Bohr, Donoghue & Holstein 2002, arXiv:hep-th/0211072v1 (Phys. Rev. D 67, 084033, 2003), Eqs. 35–44, Secs. 4.1–5. **Opened.**
2. Khriplovich & Kirilin 2004, arXiv:gr-qc/0402018v2, Sec. 1, Eq. 38. **Opened.**
3. Bjerrum-Bohr, Donoghue & Vanhove 2014, arXiv:1309.0804v2, abstract, Eqs. III.42–43, IV.8. **Opened.**
4. Donoghue 1994, Phys. Rev. Lett. 72, 2996, arXiv:gr-qc/9310024v2, Eq. 19. **Opened.**
5. Kirilin & Khriplovich 2002, arXiv:gr-qc/0207118v3, Eq. 34. **Opened.**

## Assumptions and scope
- Einstein–Hilbert action plus suppressed higher-curvature terms, flat background, no cosmological constant.
- One loop, order G², leading order in velocity.
- Potential defined from the full scattering amplitude.
- **Massless content:** only gravitons in the loop. Other massless particles add 1/r³ terms: [2, Eq. 1] gives one for photons and N_ν massless two-component neutrinos, −(4 + N_ν)/(15π) in the same units (G²m₁m₂ħ/(c³r³)).
- Higher-curvature terms give short-range or contact terms instead [4].
- [3] shows that the spinless corrections do not depend on the interacting matter.

## How a theory is tested against it
Compute the q² ln(−q²) term in the low-energy scattering of two heavy scalars, with the theory's own massless particles.

- **Pass:** 41/(10π) from gravitons, plus computed terms for any other massless particles.
- **Fail:** a different coefficient, while claiming the general-relativity limit with only a massless graviton.
- **Not comparable:** a theory with a different long-distance limit. A theory without an S-matrix is compared through its graviton-loop part, with its treatment of the source stated (see Definition dependence).
- **Beware:** comparing only the classical term, or a bound-state potential without converting it.

## Caveats
**Earlier coefficients of Għ/(c³r²) in the bracket:**

| Work | Value |
|---|---|
| Donoghue 1994 [4, Eq. 19] | −127/(30π²) |
| Kirilin & Khriplovich 2002 [5, Eq. 34] | +121/(10π) |
| [1, Eq. 44] | **+41/(10π)** |

- **Why 41/(10π) is accepted:** [1] traces the 1994 value to an algebraic error in the vertex diagrams. [2], the authors of 121/(10π), say both earlier results for one diagram were incorrect, that [1] gives it correctly, and that they reach 41/(10π) themselves, cross-checked in harmonic gauge. [3] obtains it again with unitarity and spinor-helicity methods, and in harmonic gauge.
- **Still disputed:** [2] disagrees with the same group about quantum corrections to the Schwarzschild and Kerr metrics, and about part of the classical correction. Neither changes 41/(10π).
- **Definition:** [1] argues that coordinate changes cannot alter the quantum term at this order, though they alter the classical one.
- **Definition dependence:** without an S-matrix, Fröb, Rein & Verch 2021 (arXiv:2109.09753) define V by an invariant relational metric observable around a quantised point source; graviton and ghost loops give +41/(10π) [Eq. 4.6], and the source's worldline fluctuations add −43/(12π) [Eq. 4.8], total +31/(60π) [Eq. 4.9] (see `problems/newton-41/partial/invariant-observable-coefficient.md`; added on challenge by codinhood, submission 2301).
- **Not measured.**
