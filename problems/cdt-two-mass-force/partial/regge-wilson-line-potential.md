# The Regge-calculus Wilson-line potential, and why it does not carry over to a causal triangulation as written

- kind: literature
- status: speculative
- by: codinhood
- filed by the coordinator from submission 2181 (no branch); the check block's queue was changed from collections.deque to a list (the runner allows no collections import) and [2]'s locator from Sec. 2 to Sec. 1 (check_quotes); the three Hamber & Williams quotations were confirmed in pdftotext of the arXiv PDF, which check_quotes cannot read (PostScript e-print).

## Claim
1. The one published lattice measurement of a two-mass potential at fixed separation in four-dimensional simplicial gravity that this repository's CDT partials point to (the open item of `binding-method-tests-an-exponent`) is Hamber & Williams 1994 [1], in Regge calculus, not in dynamical or causal triangulations. It measures V(R) at several separations from the correlation of two heavy-particle Wilson lines closed by the periodic time direction, on one 16⁴ lattice, with statistical errors only: about five average lattice spacings of usable range, no extrapolation toward the continuum at fixed physical distance, and a 1/r power at the critical point (0.99 ± 0.68) obtained only by extrapolating a trend from k ≤ 0.05, where the fitted power is 1.67 or more. It does not meet this problem's bar even within Regge calculus.
2. Its mass dependence is the right kind of test: V scales as μ² for two equal bare masses μ, and [1] measures the power as 1.94 ± 0.40 (0.15 σ from 2). (Later qualification, from `force-free-mass-exponent`: the second-order expansion gives μ² for any connected correlation of the two lengths, so this power does not show that the correlation is Newtonian.) The binding-energy method of [2], by contrast, tests 1/r only through an exponent 5 (see `binding-method-tests-an-exponent`).
3. Argued here, not derived in a source: the observable does not transfer to a causal triangulation as written. [1]'s line is a sum of fluctuating edge lengths along a fixed lattice direction labelled by (x, y, z) in a fixed hypercubic connectivity. In CDT the edge lengths are fixed (two values, [3]) and the connectivity fluctuates, so there is no fixed label and no continuous length fluctuation. The CDT form of a heavy-particle line already exists: Khavkine, Loll & Reska 2010 [6] put the mass on a timelike path on the dual lattice with action S_p = M L, L its length in lattice units, and give no measurement. Around a periodic time of N_t slices such a path needs at least 4 dual steps per slice (Computed here 4), so its weight e^(−ML) is a fixed factor times e^(−M·(whole-number excess)): the geometry enters only through integer step counts and through the rule that picks the two lines. Whether the correlation of two such lines at fixed distance carries a usable signal is untested.

## Read in the sources
- [1] Sec. 5, Eqs. 5.1–5.3: the heavy-particle line is L(x, y, z) = exp{−μ Σ_i l_i}, where "the path is closed by the periodicity" of the lattice in the t direction, the labels (x, y, z) come from dividing the simplicial lattice into hypercubes, and V(R) is read from −(1/T) log[⟨L(0)L(R)⟩ / (⟨L(0)⟩⟨L(R)⟩)]. Sec. 5's first paragraph also describes the geodesic version (a closing geodesic of length T and all geodesics at fixed distance R).
- [1] Sec. 6: lattices of 16⁴ sites (65536 sites, 983040 edges), pure Regge–Einstein action (a = 0), smooth phase for k < k_c ≈ 0.060, six values k = 0.00 to 0.05, 1100 configurations per k; bare mass μ = 0.5 (0.25 and 0.125 tried), mass renormalisation ≈ 0.026–0.036 (its symbol is lost in the extracted text); at μ = 1 a single Wilson line is of order 10⁻¹⁶. Distances: the points at 0 and 1 spacing are averaged into one point at r = l₀/2 ≈ 1.18, and beyond "greater than 5 average lattice spacings" (r > 12) the errors become quite large. Mass dependence on 100 configurations: power 1.94 ± 0.40. Yukawa fits (Eq. 6.5) give a mass decreasing towards k_c with m² ≈ A_p (k_c − k), A_p = 1.09(60) (Eq. 6.7). Power-law fits (Eq. 6.6): the power at k_c is 0.99(68), from extrapolation; the smallest measured, at k = 0.05, is about 1.67. (The extracted text prints the extrapolation point as k ≃ 0.60; with k_c ≈ 0.060 stated in Sec. 6 and in the figure captions, this is a misprint for 0.060.) The authors call the results "rather preliminary", and a three-parameter fit c e^(−mr)/r^p fails for lack of points ("not having enough statistically" significant points). The average lattice spacing l₀ ≈ 2.36 in units of the bare cutoff is stated in Sec. 6, after Eq. 6.7.
- [2] Sec. 1, Introduction (TeX lines around the citation of [1]): "It would be very interesting if we could measure the attraction of two sources at a fixed distance", followed by the remark that this "has been pursued in the Regge calculus formulation", and that in dynamical triangulation "a computation of the gravitational potential appears nontrivial".
- [3] Sec. 2: generalised CDT keeps "the usual two (squared) edge lengths", ℓ_s² = a² for all spacelike links and ℓ_t² = −αa² for all timelike links.
- [6] Sec. 2: "the worldline of such a mass is naturally represented by a time-like path, transverse to the foliation, on the dual lattice of the triangulation"; its Euclidean action is S_p = ML, "where $M$ is the bare mass, and $L$ is the (positive) total length of the line in units of the lattice spacing $a$". The rest of the paper derives classical volume profiles to compare with simulations.
- [4] (four-dimensional CDT): spatial slices at lattice times t_n are triangulated S³s joined by (4,1), (1,4), (3,2) and (2,3) simplices; in the simulation shown the proper-time axis has t_n ∈ [0, 80], "to be periodically identified".

## Computed here
1. Size of the usable range: r from 1.18 to 12 is 0.5 to 5.1 average spacings (l₀ = 2.36), on a lattice 16 hypercubes long, where the largest separation on the periodic lattice is 8 hypercube steps.
2. Consistency of the 10⁻¹⁶ figure: if the 16 edges of a line in the t direction average l₀, the line length is about 16 × 2.36 = 37.8 and e^(−37.8) = 4.0 × 10⁻¹⁷, within a factor of 2.5 of [1]'s statement that it is of order 10⁻¹⁶ (e^(−36.8) = 10⁻¹⁶ corresponds to an average t-edge of 2.30). At μ = 0.5 the line is e^(−18.9) ≈ 6 × 10⁻⁹. This assumes the t-direction edges have the average length l₀, which [1] does not state.
3. Distance from the expected values, in units of the quoted errors: mass power (1.94 − 2)/0.40 = −0.15; 1/r power at k_c (0.99 − 1)/0.68 = −0.015, but from extrapolation; the closest measured point (1.67 at k = 0.05) is 0.67 above 1, about one quoted error of the extrapolated value.
4. Lower bounds on a winding line in CDT (argued from the simplex structure in [4]; not in a source). (a) On the triangulation: spacelike links lie within a slice and a timelike link joins slices t_n and t_(n+1), so a closed path winding once around N_t periodic slices has at least N_t timelike links; in Euclidean signature (ℓ_t² = αa²) its length is a(N_t√α + n_s + n_t√α), with n_s spacelike links and n_t ≥ 0 further timelike links (one back, one forward), all whole numbers. (b) On the dual lattice, as in [6]: a (4,1) simplex has one spatial tetrahedron face and four faces of type (3,1); a (3,2) has faces (3,1) and (2,2); a (2,3) has (2,2) and (1,3); a (1,4) has (1,3) faces and one spatial tetrahedron. So a dual path that enters the layer between t_n and t_(n+1) through a spatial tetrahedron at t_n, inside a (4,1), and leaves through one at t_(n+1), inside a (1,4), passes (4,1) → (3,2) → (2,3) → (1,4) at least: 3 steps inside the layer and 1 across the slice, so at least 4N_t dual steps per winding. For [4]'s 80 slices this is 320 steps; only the excess over 320 depends on the geometry.

```check
import math
l0 = 2.36
near(1.18 / l0, 0.5, rel=0.01)
near(12 / l0, 5.08, rel=0.01)
near(16 * l0, 37.76, rel=1e-6)
near(math.exp(-16 * l0), 4.0e-17, rel=0.01)
near(-math.log(1e-16) / 16, 2.30, rel=0.01)
near(math.exp(-0.5 * 16 * l0), 6.3e-9, rel=0.05)
near((1.94 - 2) / 0.40, -0.15, rel=1e-6)
near((0.99 - 1) / 0.68, -0.0147, rel=0.01)
near(1.67 - 1, 0.67, rel=1e-6)
# CDT: minimal winding length in units of a, N_t = 80, alpha = 1, plus integer excess
Nt, alpha = 80, 1.0
for ns in range(3):
    for nt in (0, 2):
        L = Nt * math.sqrt(alpha) + ns + nt * math.sqrt(alpha)
        assert L >= Nt * math.sqrt(alpha)
        assert abs(L - round(L)) < 1e-12
# dual lattice: shortest chain of simplex types across one layer, via shared face types
faces = {'41': {'S', '31'}, '32': {'31', '22'}, '23': {'22', '13'}, '14': {'13', 'S'}}
dist = {'41': 0}; q = ['41']
while q:
    u = q.pop(0)
    for v in faces:
        if v not in dist and (faces[u] & faces[v]) - {'S'}:
            dist[v] = dist[u] + 1; q.append(v)
assert dist['14'] == 3
near(Nt * (dist['14'] + 1), 320, rel=1e-12)
```

## What it assumes
- That [1] is the work [2]'s citation points to: the reference HaWi94 in [2]'s TeX is Hamber & Williams, Nucl. Phys. B 435 (1995) 361, which is the journal version of arXiv:hep-th/9406163 (journal reference from the arXiv abstract page).
- Item 3 of the Claim treats the time direction as foliated and periodic, as in standard CDT [4]; in non-foliated CDT [5] timelike links need not join neighbouring slices and the bound in Computed here 4 is not shown.
- That dual links count as equal lengths in [6]'s L ("in units of the lattice spacing"); if the dual-link lengths of the different simplex types are used instead, the bound in Computed here 4(b) changes by type-dependent constants but the excess is still a sum of a few fixed values.
- That the Wilson-line weight is the only route by which [1]'s observable sees geometry; in [1] the distance R between lines is also measured on each configuration, and in CDT that distance (a graph or geodesic distance) does fluctuate.

## What it leaves open
- A CDT version of the observable. Two candidates, neither tested: (a) minimal winding loops chosen by a rule, with V(R) from the correlation of their integer excess counts at fixed graph distance R; (b) the heavy-particle propagator around the time circle (sum over winding paths weighted by e^(−μL)), whose large-T behaviour gives the energy of two sources. Whether (a) has any signal is unknown; I ran no simulation.
- Whether a closed forward-only timelike loop winding exactly once exists on every CDT configuration (then n_s = n_t = 0 and option (a) degenerates further), and the same question for the 4N_t dual bound. I did not prove or test either.
- [6] derives the classical volume profiles a mass line should produce; one mass, no second line and no force.
- Later Regge-calculus work on the same observable: the search found Hamber & Williams 2007 on the gravitational Wilson loop (arXiv:0706.2342), which in the search engine's summary separates the loop from the static potential; not opened.
- Modanese 1995 and Hamber & Liu 1995, cited by [2] for quantum corrections to the potential: not opened.

## Sources
1. Hamber & Williams 1994, "Newtonian Potential in Quantum Regge Gravity", Nucl. Phys. B 435 (1995) 361, arXiv:hep-th/9406163. **Opened** (arXiv PDF, text extracted): abstract, Sec. 5 (Eqs. 5.1–5.7), Sec. 6 (Eqs. 6.1–6.8 and text), start of Sec. 7.
2. de Bakker & Smit 1996, "Gravitational binding in 4D dynamical triangulation", Nucl. Phys. B 484 (1997) 476, arXiv:hep-lat/9604023. **Opened** (TeX e-print): Sec. 2 paragraph citing [1] and the reference list.
3. Jordan & Loll 2013, arXiv:1305.4582 (generalised CDT). **Opened** (TeX e-print): the passage on edge lengths.
4. Ambjørn, Görlich, Jordan, Jurkiewicz & Loll 2010, arXiv:1002.3298 (title as printed: CDT meets Hořava-Lifshitz gravity). **Opened** (TeX e-print): the simplex-type paragraph and the Fig. 2 description.
5. Jordan & Loll 2013, arXiv:1307.5469 (non-foliated CDT). **Opened** (TeX e-print): the passage on timelike curves only.
6. Khavkine, Loll & Reska 2010, "Coupling a Point-Like Mass to Quantum Gravity with Causal Dynamical Triangulations", arXiv:1002.4618. **Opened** (TeX e-print): Sec. 2 (Causal Dynamical Triangulations): the mass-line paragraph and its figure caption; the opening of Sec. 3 only.
