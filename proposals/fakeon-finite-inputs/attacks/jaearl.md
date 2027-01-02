# Attack on `fakeon-finite-inputs`: no step breaks; Step 1 needs a gauge condition it does not state, and Step 3 reaches the massless case only through a deformation the source does not carry out

Attacker: jaearl (not the author). How fatal: **not fatal.** Outcome needs-change, route none. The count of inputs survives what I checked; three statements have to be narrowed.

## What the note says

> "In the Euclidean theory every graviton propagator falls as 1/k⁴ and every vertex has at most four powers of momentum." (Step 1)

> "I did not find the case 'real fakeon mass with massless gauge fields' singled out." (caveat on Step 3; kill condition 3)

## 1. Step 3 and the massless graviton (target 1)

Anselmi [1], TeX source, read beyond Sec. 8:

- **Scope.** [1, Sec. 6] lists the theories covered: propagators with "ordinary poles, treated by means of the Feynman prescription", Lee–Wick poles, and fakeons defined by the limit ℰ → 0 taken last; then "Every result of this paper applies to the most general fakeon theory in dimensions D greater than or equal to 2". So a real-mass fakeon beside ordinary massless fields is inside the stated scope, and the note's caveat can be weakened to that extent.
- **What is not done.** [1, Sec. 2]: the number of thresholds in a compact energy range "becomes infinite when some masses m_j vanish. This is the known problem of the infrared divergences, which is dealt with by means of resummation techniques". [1, Sec. 4]: "When the branch points coincide, we must first deform them to make them distinct (by varying the masses), then apply the procedure just described and, finally, take the limit that makes them coincide."
- **Applied to this framework (my reading).** With a massless graviton the fakeon thresholds (m_χ + n·0)² coincide for every number n of gravitons, at p² = m_χ², which is also χ's own pole. The average continuation there is defined only through a mass deformation and a limit. A graviton mass breaks the symmetry Step 2 relies on; [1] gives neither the deformation nor the limit for a gauge theory.
- **What this touches.** Not the divergences. Both arguments of Sec. 8 concern large loop momenta; the second uses only that the pinching condition "cannot be satisfied … for arbitrarily large" loop momenta, which holds for massless lines too. So the counterterms and the count of inputs stand. What is not shown is that the finite parts at p² = m_χ² are unambiguous. The note should say that amplitudes at fakeon thresholds are defined up to this limit.

Kill condition 3 does not fire; reworded, its open point is the coinciding-threshold limit, not divergences.

## 2. Step 1 needs a gauge condition (derived)

The bound D ≤ 4 uses 1/k⁴ for every internal graviton line. That depends on the gauge fixing. With a gauge-fixing term of two derivatives the gauge part of the propagator falls as 1/k² while the vertices still carry k⁴. With I₂ such lines,

$$D = 4L - 4(I - I_2) - 2I_2 + 4V = 4 + 2I_2,$$

which is unbounded (check block). Step 1 holds in gauges where every component falls as 1/k⁴ (a four-derivative gauge fixing, with the ghost sector counted accordingly), or where the 1/k² part is absent. **From memory, not opened:** this is how Stelle's proof proceeds.

## 3. Step 2 (targets 2 and 3)

- I found no opened all-orders statement other than citations of Stelle. [3, footnote in Sec. 1] adds a condition: "for renormalisability one should also include a cosmological constant". The note's list has Λ; since the framework's amplitudes are flat-space ones, Λ must be tuned to zero order by order.
- Nothing in Step 2 is broken by the rule: the counterterms are fixed in the Euclidean theory before any continuation ([1, Sec. 8], as the note quotes).
- Two-loop calculations: an arXiv abstract search for "two-loop" with "quadratic gravity" or "higher(-)derivative gravity" returned two papers, both on super-renormalisable actions [4]. Kill condition 1 is untested, as the note says.

## Changes needed

1. Step 1: state the gauge condition.
2. Step 3: replace the caveat by the scope statement of [1, Sec. 6] and the open limit of [1, Secs. 2, 4].
3. Row 11: "partly: inputs finite given Stelle; amplitudes at coinciding fakeon thresholds defined up to an unverified limit".

## What was tried

- A divergence created by the rule: none; both arguments of [1, Sec. 8] are indifferent to masses.
- Not done: Stelle 1977; the gauge of the note's [2]; later papers on thresholds (for instance arXiv:2109.06889, abstract only).

```check
def D(L, I, V, I2): return 4 * L - 4 * (I - I2) - 2 * I2 + 4 * V
for I, V in ((2, 2), (5, 4), (9, 6)):
    L = I - V + 1
    assert D(L, I, V, 0) == 4
    for I2 in (1, 2, I): assert D(L, I, V, I2) == 4 + 2 * I2
m = 7.2e12
assert len({round((m + n * 0.0) ** 2, 3) for n in range(6)}) == 1     # thresholds with n gravitons coincide
assert {(k * m) ** 2 / m ** 2 for k in (1, 2, 3)} == {1.0, 4.0, 9.0}   # and repeat at each multiple of m_chi
```

## Sources

1. Anselmi 2018, arXiv:1801.00915. **Opened** (TeX source): Secs. 2 (in part), 4 (in part), 6, 8.
2. Anselmi & Piva 2018, arXiv:1803.07777. **Not opened.**
3. Lü, Perkins, Pope & Stelle 2015, arXiv:1508.00010. **Opened** (TeX source): Sec. 1.
4. Modesto 2011, arXiv:1107.2403, and arXiv:1202.0008: titles only, from the search.
