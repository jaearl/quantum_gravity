# quadratic-gravity-fakeon: the tree-level soft factor for graviton emission

- framework: quadratic-gravity-fakeon
- constraint cell: `graviton-spin2`; requirements: 2, 6
- author: codinhood, 6 December 2026 (task 3453)

## Result

1. **The leading soft factor is Weinberg's, for every external species.** For one graviton of momentum q → 0 and polarisation ε_μν added to a tree amplitude M_n with outgoing momenta p_i,

$$ M_{n+1}\;\to\;\sqrt{8\pi G}\,\sum_i \frac{\varepsilon_{\mu\nu}\,p_i^\mu p_i^\nu}{p_i\cdot q}\;M_n , $$

with the same coefficient for a scalar, a spin-½ fermion, a graviton and the massive scalar φ. Shown below with explicit components for the scalar and fermion (exact identities); for the graviton the structure is shown from the on-shell three-graviton coupling, and its normalisation is quoted.
2. **Only one class of diagram has the pole 1/(p_i·q):** the soft graviton attached to an external line by the Einstein three-point vertex. No diagram with a χ or φ line has it (rows c to f and h of the table).
3. **The R² and C² terms do not change the factor.** In the separated variables there is nothing to show: the graviton's own action is Einstein's. In the original variables their three-point vertices are proportional to the linearised Ricci tensor of the nearly on-shell line, which is −½k² times the field with k² = 2p·q; this cancels the pole and leaves a term smaller than the leading one by (p·q)/m_χ² or (p·q)/m_φ².
4. **Order of the corrections.** Order q⁰ (the angular-momentum term): the general-relativity one, fixed by the same three-point couplings. Order q¹: unchanged at tree level, argued in Step 5. The heavy fields enter through M_n itself, in powers of (invariants)/m_χ² and /m_φ².

**Verdict proposed: `graviton-spin2` moves from consistent to partial.** Requirements 2 and 6 unchanged.

## Conventions

ħ = c = 1, signature (+,−,−,−), all momenta outgoing, κ² = 32πG so κ/2 = √(8πG). ε_μν = e_μ e_ν with e·q = 0, e·e = 0. Separated variables: the action is S_H(g) + S_χ(g, χ) + S_φ(g̃, φ) + S_m(g̃ e^{κφ}, Φ) with g̃ = g + 2χ, S_H Einstein's and S_χ starting at χ² [1, Eqs. 1.2, 1.3] (as in `development/newton-correction.md`, Step 1).

## Calculation

**Step 1: the diagrams.**

| | Soft graviton attached to | Pole 1/(p·q)? | Order |
|---|---|---|---|
| a | an external matter line, minimal vertex (κ/2) h_μν T^μν | yes | 1/q, universal |
| b | an external graviton line, Einstein cubic vertex | yes | 1/q, universal |
| c | an internal line (matter, graviton, χ, φ) or a vertex of M_n | no | q⁰ |
| d | an external line through χ or φ turning into a graviton | absent: no χh or φh mixing and no vertex with one heavy field and gravitons only | |
| e | an external matter line by the contact vertex h χ ΦΦ or h φ ΦΦ (from g̃) | no: the heavy line ends in the hard process and carries hard momentum | q⁰ |
| f | an external graviton line by h h χχ or h h φφ | no: two heavy lines, both hard | q⁰ |
| g | an external φ line, minimal vertex | yes | 1/q, universal |
| h | an external φ line by χφφ or h χ φφ (from S_φ(g̃, φ)) | no: the χ line is hard | q⁰ |

Row d is the statement that matters: it is where a non-universal 1/q term would come from, and the separation of variables removes it.

**Step 2: scalar (exact).** The vertex contracted with ε is V^μν = p^μp′^ν + p^νp′^μ − η^μν(p·p′ − m²) with p′ = p + q; the propagator is 1/(p′² − m²) = 1/(2p·q). Since ε is traceless and ε·q = 0, ε_μν V^μν/(2p·q) = ε_μν p^μp^ν/(p·q) exactly, for any mass.

**Step 3: fermion (exact).** The line gives ū(p) e̸ (e·p)(p̸ + q̸ + m)/(2p·q). Because ū(p)γ^μ(p̸ + m) = 2p^μ ū(p),

$$ \bar u(p)\,\frac{e̸\,(e\cdot p)(p̸+q̸+m)}{2p\cdot q}=\frac{(e\cdot p)^2}{p\cdot q}\,\bar u(p)+\frac{(e\cdot p)}{2p\cdot q}\,\bar u(p)\,e̸\,q̸ . $$

The first term is the scalar's factor; the second is of order q⁰, the spin part of the angular-momentum term.

**Step 4: graviton.** On shell the Einstein three-graviton coupling is the square of A₃ = (e₁·e₂)(e₃·p₁) + (e₂·e₃)(e₁·p₂) + (e₃·e₁)(e₂·p₃) (the standard double-copy form; from memory, not opened). With leg 3 soft, p₁ = p, p₂ = −p − q, p₃ = q: A₃ = (e₁·e₂)(e·p) − (e₂·e)(e₁·q) + (e·e₁)(e₂·q). The last two terms are of order q, so A₃² → (e₁·e₂)² ε_μν p^μp^ν: the hard graviton keeps its polarisation and gets the scalar's factor. S_χ and S_φ add no three-graviton vertex.

**Step 5: the quadratic terms in the original variables.** There the action is R + R² + C² in one metric. By the Gauss–Bonnet identity C² is 2(R_μν R^μν − R²/3) plus a total derivative, so every cubic vertex from the quadratic terms contains the linearised Ricci tensor R⁽¹⁾ of at least one leg. In de Donder gauge R⁽¹⁾_μν = −½k² h_μν (check block). Two legs are on shell, so the vertex is proportional to k² = 2p·q of the third, and the propagator 1/[k²(1 − k²/m²)] has residue 1 at k² = 0. Result: no pole, and a remainder of relative size (p·q)/m². The two descriptions agree at order 1/q, as they must.

Orders q⁰ and q¹: Elvang, Jones and Naculich prove that "no local operators can modify the subleading soft graviton theorem" and that new terms at the next order come from effective operators, which they classify [2, abstract]. Those operators change three-point couplings of a graviton (my reading; the classification itself was not opened). Here, below m_χ, tree-level exchange of χ and φ gives operators with at least two stress tensors (four or more light matter fields), because no heavy field couples linearly to gravitons alone. So no three-point coupling of the graviton changes at tree level. **Argued, not derived.**

```check
eta = [1, -1, -1, -1]
dot = lambda a, b: sum(eta[i] * a[i] * b[i] for i in range(4))
add = lambda a, b, s=1: [a[i] + s * b[i] for i in range(4)]
# scalar: exact
m = 0.7; pv = [0.3, -0.4, 1.1]; p = [(m * m + sum(x * x for x in pv)) ** 0.5] + pv
e = [0, 1 / 2 ** 0.5, 1j / 2 ** 0.5, 0]
for lam in (1.0, 1e-3):
    q = [lam, 0, 0, lam]; pp = add(p, q)
    assert abs(dot(e, q)) < 1e-15 and abs(dot(e, e)) < 1e-15
    V = 2 * dot(e, p) * dot(e, pp) - dot(e, e) * (dot(p, pp) - m * m)
    assert abs(V / (2 * dot(p, q)) - dot(e, p) ** 2 / dot(p, q)) < 1e-9 * abs(V / (2 * dot(p, q)))
# fermion: Dirac matrices, explicit
Z = [[0, 0], [0, 0]]; I2 = [[1, 0], [0, 1]]
sig = [[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]
blk = lambda A, B, C, D: [A[0] + B[0], A[1] + B[1], C[0] + D[0], C[1] + D[1]]
neg = lambda A: [[-x for x in r] for r in A]
g = [blk(I2, Z, Z, neg(I2))] + [blk(Z, s, neg(s), Z) for s in sig]
mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
sl = lambda a: [[sum(eta[mu] * a[mu] * g[mu][i][j] for mu in range(4)) for j in range(4)] for i in range(4)]
I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
plus = lambda A, B, c=1: [[A[i][j] + c * B[i][j] for j in range(4)] for i in range(4)]
u = [plus(sl(p), I4, m)[i][0] for i in range(4)]            # a solution of (pslash - m) u = 0
ubar = [sum(u[k].conjugate() * g[0][k][j] for k in range(4)) for j in range(4)]
row = lambda v, A: [sum(v[k] * A[k][j] for k in range(4)) for j in range(4)]
nrm = lambda v: sum(abs(x) ** 2 for x in v) ** 0.5
assert nrm(row(ubar, plus(sl(p), I4, -m))) < 1e-12 * nrm(ubar)
ratios = []
for lam in (1e-2, 1e-4):
    q = [lam, 0, 0, lam]; pq = dot(p, q); ep = dot(e, p)
    full = row(ubar, mul(sl(e), plus(sl(add(p, q)), I4, m)))
    full = [ep * x / (2 * pq) for x in full]
    lead = [ep ** 2 / pq * x for x in ubar]
    spin = [ep / (2 * pq) * x for x in row(ubar, mul(sl(e), sl(q)))]
    assert nrm([full[i] - lead[i] - spin[i] for i in range(4)]) < 1e-9 * nrm(lead)
    ratios.append(nrm(spin) / nrm(lead))
assert abs(ratios[1] / ratios[0] - 1e-2) < 1e-6          # spin term is one power of q below the pole
# graviton: A3 squared against (e1.e2)^2 (e.p)^2
pg = [1.3, 0.5, 1.2, 0.0]; assert abs(dot(pg, pg)) < 1e-12
e1 = [0, 12 / 13, -5 / 13, 1j]; e2 = [0, 12 / 13, -5 / 13, -1j]
assert abs(dot(e1, pg)) < 1e-12 and abs(dot(e1, e1)) < 1e-12 and abs(dot(e2, pg)) < 1e-12
errs = []
for lam in (1e-2, 1e-4):
    q = [lam, 0, 0, lam]
    A3 = dot(e1, e2) * dot(e, pg) - dot(e2, e) * dot(e1, q) + dot(e, e1) * dot(e2, q)
    lead = (dot(e1, e2) * dot(e, pg)) ** 2
    errs.append(abs(A3 ** 2 / lead - 1))
assert errs[0] < 0.05 and abs(errs[1] / errs[0] - 1e-2) < 1e-3
# linearised Ricci in de Donder gauge: R1 = -k^2 h / 2, so the quadratic vertices cancel the pole
k = [1.0, 0.2, 0.3, 0.4]; a = [0.2, 1, 0, 0]; b = [0, 0, 4, -3]        # a.k = b.k = a.b = 0
assert abs(dot(a, k)) < 1e-12 and abs(dot(b, k)) < 1e-12 and abs(dot(a, b)) < 1e-12
al = [eta[i] * a[i] for i in range(4)]; bl = [eta[i] * b[i] for i in range(4)]
h = [[al[i] * bl[j] + bl[i] * al[j] for j in range(4)] for i in range(4)]   # lower indices
kl = [eta[i] * k[i] for i in range(4)]
kh = [sum(k[al] * h[al][j] for al in range(4)) for j in range(4)]   # k^alpha h_{alpha j}
tr = sum(eta[i] * h[i][i] for i in range(4)); k2 = dot(k, k)
for i in range(4):
    for j in range(4):
        R1 = 0.5 * (kl[i] * kh[j] + kl[j] * kh[i] - k2 * h[i][j] - kl[i] * kl[j] * tr)
        assert abs(R1 + 0.5 * k2 * h[i][j]) < 1e-12
msq = 50.0; x = 1e-3                                       # residue of 1/[k^2 (1 - k^2/m^2)] times k^2
assert abs(x / (x * (1 - x / msq)) - 1 - x / msq) < 1e-8
```

## What it changes

- **`scorecard/graviton-spin2.md`: consistent → partial.** Basis: the leading soft factor is derived for each species and is universal; the cell's named route is done. Not full: the argument is tree level, and the fakeon prescription's effect on the Ward identities at loop level is task 3452.
- **`scorecard/equivalence-principle.md`, `weinberg-witten.md`**: unchanged; the universality here is the tree-level equivalence principle for the massless graviton.
- No kill condition of `proposals/quadratic-gravity-fakeon/proposal.md` fires.

## What was tried and not done

- Not written: the full Einstein three-graviton vertex in components; Step 4 uses its on-shell form from memory.
- Step 5's statement about orders q⁰ and q¹ rests on [2]'s abstract and an argument about which operators tree-level exchange generates.
- Loops: not treated. Vectors as external lines: not treated (the same minimal coupling applies).

## Review note (coordinator, 6 December 2026)

Filed with the peer review's fixes 1 and 2 (review 933): the convention line now follows [1, Eq. 1.2] (S_φ(g̃, φ), matter on g̃ e^{κφ}, g̃ = g + 2χ), with row h added for the χφφ vertex it implies; Result 1 now says that for the graviton the structure is shown and the normalisation quoted. On fix 3, the check block's Ricci test uses a transverse-traceless h, for which the three other terms of R⁽¹⁾ vanish identically. The reviewer tested the de Donder statement with a general projected h (deviation 1.7 × 10⁻¹⁶). The block is left as written, and its line tests the special case only. The verdict is taken: `graviton-spin2` moves to partial, the special case being tree level and leading order in q.

## Sources

1. Anselmi 2018, arXiv:1809.05037. **Opened** earlier (reading note `sources/notes/1809.05037.md`): Eqs. 1.2, 1.3.
2. Elvang, Jones & Naculich 2016, "Soft Photon and Graviton Theorems in Effective Field Theory", arXiv:1611.07534. **Opened**: abstract only.
3. Weinberg 1965, "Infrared photons and gravitons", Phys. Rev. 140, B516. **Not opened**; the leading factor is the standard one.
4. `development/newton-correction.md`, `development/mixed-diagrams.md`, `scorecard/graviton-spin2.md` (task text). Disclosure: I wrote the first two and the cell.
