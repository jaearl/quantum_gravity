# String theory's one Schwarzschild logarithm match is a matching condition, not a count

- kind: literature
- status: speculative
- by: codinhood

## Claim
The repository records that string theory has no microstate count for a Schwarzschild hole that fixes the ln A coefficient (`survey/string-theory/bh-entropy.md`; Sen [3, Sec. 1]). There is one published attempt to match the logarithm through the Horowitz–Polchinski correspondence principle [2]: Solodukhin 1997 [1]. It is not yet in the repository. Read and recomputed here:

1. **Its black-hole side is Sen's C_local.** [1, Eq. 5] writes S_bh = π r₊²/l_pl² − c₁ ln(r₊/μ), with c₁ the integrated trace anomaly of the massless fields. Field by field, −c₁ equals Sen's C_local [3, Eq. 1.2] for scalars, vectors, Dirac fermions (two Majorana), spin-3/2 fields and the graviton: 212/45 for pure gravity. [1] also counts rank-two antisymmetric tensors, at +91/45 each in −c₁; Sen's formula has no such term. (Computed here.)
2. **Its string side.** A free closed string at level N has d(N) = e^{2π√(cN/6)} N^{−B} [1, Eq. 1], so S_s = … − 2B ln(l_s M) [1, Eq. 3]. Equating the two entropies at the critical coupling gives the condition c₁ = 2B. [1] uses B = 11/4 per sector for type II and heterotic strings, so c₁ = 11. For N = 2 compactifications that needs n_v − n_h = 88 (heterotic) or 90 (type II) [1, Eq. "!"]; both recomputed.
3. **Three slips in [1].** (a) Its example, E₇ × E₈ × U(1)² with n_v = 383, then needs n_h = 295, not the printed 255. With 255, n_v − n_h = 128 and c₁ = 53/3. (b) The shifted critical coupling [1, Eq. "g"] has σ twice too large: it is √(24/c)(c₁ − 2B)/(4π), not /(2π). (c) The size condition l_s = √(c/6) r₊ is inverted with respect to [1, Eq. 8], which gives r₊ = √(c/6) l_s. None of the three changes the argument.
4. **B depends on which charges are held fixed: B = (3 + D_⊥ + r)/4 per sector.** For one compact boson the partition function is η⁻¹ Σ_λ q^{λ²/2}, so the number of states at fixed λ is the oscillator count shifted by λ²/2: at fixed charge a compact boson counts in B as a non-compact boson at fixed momentum does, and summed over its charge it does not count. So per sector B = (3 + D_⊥ + r)/4, with D_⊥ = 2 the uncompactified transverse bosons and r the rank of the free worldsheet currents in that sector whose charges are 4D gauge charges held fixed. The rest of the internal CFT is taken to add nothing, as in Kani & Vafa's (3 + D_⊥)/4 [1, Eq. 1] (assumed; checked here only for free fermions). Checked on E₈-lattice toys: summing a rank-d lattice lowers B by d/4, fixing its charges restores it, and fixing only an E₇ sublattice's charges gives B = (3 + 16 + 7)/4. For the vacua [1] discusses:
   - **Toroidal** (type II on T⁶, N = 8; heterotic on T⁶, N = 4): every internal boson carries a 4D gauge charge (r = 6 per type II sector; r_L = 22, r_R = 6 heterotic). B = 11/4 per type II sector, B_L = 27/4, B_R = 11/4 heterotic. But these are the N = 4, 8 theories for which [1] says c₁ = 0, so [1]'s per-level condition (c₁ = 11 or 19) fails there.
   - **Type II on a Calabi–Yau threefold** (N = 2): the 4D vectors come from the RR sector, and a CY3 has no continuous isometries, so perturbative strings carry none of the 4D gauge charges: r = 0 (argued, not from an opened source). B = 5/4 per sector, and the per-level condition is c₁ = 5 (n_v − n_h = 54), not 11.
   - **Heterotic on K3 × T²** ([1]'s example, E₇ × E₈ × U(1)²): the free charged left-moving currents have rank r_L = 7 + 8 + 2 = 17, the right-moving ones r_R = 2 (the T² charges). B_L = 11/2, B_R = 7/4; the per-level condition is c₁ = 29/2 (n_v − n_h = 109), not 11. This needs the K3 sigma model, with the part of the E₈ lattice that carries the instanton, to add nothing at fixed E₇ × E₈ × U(1)² charges (assumed).
   So [1]'s B = 11/4 per sector holds in no N = 2 vacuum: it is the type II toroidal value, and its heterotic 11/4 for the left sector is the ten-dimensional one.
5. **In Sen's ensembles.** Sen's entropy counts states per unit mass [3, Sec. 1]. d(N) counts states per level, and dN/dM = 2 l_s² M adds +ln M. The string states at fixed N carry all spins, so the comparison is Sen's mixed ensemble, whose ln a coefficient in D = 4 is C_local [3, Eq. 1.4]; it sums over angular momentum but keeps "the charges and mass fixed" [3, Sec. 3.2], so item 4's fixed-charge B is the one to use. The condition is then C_local = 1 − 2(B_L + B_R):
   - type II on CY3: **−4** (n_v − n_h = 48 in [1]'s bookkeeping);
   - heterotic on K3 × T²: **−27/2** (n_v − n_h = 103), conditional on item 4's K3 assumption;
   - toroidal: −10 (type II) and −18 (heterotic).
   Pure gravity's +212/45 meets none of these, nor does any content with C_local > 0. (Computed here.) For the toroidal cases the field content is fixed, so the condition can be tested. With [1]'s weights, N = 8 supergravity with all 70 scalars as scalars gives −c₁ = −10, which meets the type II value exactly; with five of them dualised to 2-forms it gives 0, which is [1]'s "c₁ = 0". N = 4 supergravity gives −2 (axion as a scalar) or 0 (as a 2-form), and each N = 4 vector multiplet gives 0, so heterotic on T⁶ gives −2 or 0 against −18, which fails in either frame. Which frame Sen's ensemble needs is the 2-form question under What it leaves open; the N = 8 agreement could be a coincidence and is not claimed as a match.
6. **Not a test.** [1] itself says that if c₁ ≠ 2B the two entropies still agree, at a critical coupling shifted by a term of relative size ln(l_s M)/(l_s M) [1, Eq. "g"]. [2] matches the leading entropies only "up to a factor of order unity". At the matching point an order-one change of the leading term, of size ∝ l_s M, is larger than the logarithm for large M. So the correspondence principle does not force c₁ = 2B, and the logarithm is not fixed by it (argued, from the two sources' own statements).

So string theory still has no count that gives the ln A coefficient for a non-extremal four-dimensional hole. This is what Sen says [3, Sec. 1], and it holds with [1] included: [1] gives a condition on the massless content under which the logarithms *could* agree. Done with item 4's exponents, the condition differs from [1]'s c₁ = 11 in every vacuum it names.

## Read in the sources
- [1, Eq. 1–3] (TeX labels 1–3): d(N) = e^{2π√(c/6 N)} N^{−B}, M_s² = N/l_s². B "is universally related to $D_\bot$, the effective number of space-time dimensions for transverse string oscillations (or, equivalently, the number of uncompactified bosonic degrees of freedom in the worldsheet CFT", B = (3 + D_⊥)/4, and "$B={11\over 4}$ for type-II superstring and heterotic string".
- [1, Eq. 5–6]: S_bh = π r₊²/l_pl² − c₁ ln(r₊/μ). c₁ = (χ/90)(−N₀ − (7/4)N_{1/2} + 13N₁ + (233/4)N_{3/2} − 212N₂ − 91N_A), with N_{1/2} Majorana and χ = 2. The coefficient is found by a scaling argument on the one-loop effective action W₀.
- [1, after Eq. 8]: the entropies agree at g_cr "if the $4D$ and $2D$ central charges are related as $c_1=2B$". [1] adds that the anomaly "vanishes ($c_1=0$) for $N=4,~8$ supergravity theories", citing earlier work, and turns to N = 2. The left- and right-moving degeneracies multiply, so "the matching condition for both the type-II and heterotic strings is $c_1=11$". The multiplet anomalies: gravity −11/6, vector-tensor −11/6, vector 1/6, hyper −1/6, tensor −13/6. The totals are c₁ = (n_v − n_h − 22)/6 (heterotic) and (n_v − n_h − 24)/6 (type II).
- [1, Eq. "!" and the paragraph after it]: n_v − n_h = 88 and 90. The T² × K3 example "has $n_v=dim~ G=383$ vector multiplets. Then Eq.(\ref{!}) gives $n_h=255$".
- [1, Eq. "g"]: if the coefficients are not matched, "we still have agreement between two descriptions", with σ = √(24/c)(1/2π)(c₁ − 2B).
- [1, later]: [1] then adds a g²-dependent string entropy [1, Eq. 9], with a coefficient a that "can in principle be determined by a precise calculation". It is not computed there, so it fixes nothing about the logarithm.
- [2, unnumbered opening, before the first section]: the entropies "are also equal, up to a factor of order unity that depends on exactly when the black hole forms".
- [3, Sec. 1]: C_local = (1/90)(2n_S − 26n_V + 7n_F − (233/2)n_{3/2} + 424), n_F Dirac. The mixed ensemble "counts the total number of states of all angular momentum in the mass range" (M, M + δM) "and fixed values of the charges", with ln a coefficient C_local − ½(D − 4) − ½(D − 4)n_V = C_local in D = 4. And: "there are no concrete microscopic counting results for non-extremal black holes in string theory".
- [3, Sec. 3.2] (TeX label sother): "a mixed ensemble where we keep the charges and mass fixed but sum over all possible angular momentum states"; the charges are those of the n_V gauge fields (Eq. em1.1mixed integrates over n_V chemical potentials).

## Computed here
- **Item 1.** −c₁ (χ = 2) against Sen's C_local: graviton 424/90 = 212/45 in both. Per extra field: scalar 2/90, vector −26/90, Dirac 7/90 (two Majorana at 7/4 · 2/90 each), spin-3/2 −233/180. All equal. A 2-form gives 182/90 = 91/45 in −c₁.
- **Items 2–3.** The five multiplet anomalies from the c₁ formula. c₁ = 11 ⇔ n_v − n_h = 88 or 90. 383 − 88 = 295. Solving the entropy equality for g² gives [1, Eq. "g"] with σ = √(24/c)(c₁ − 2B)/(4π), checked numerically at c = 12. Eq. 8 then gives r₊ = 2g²_cr l_s² M = √(c/6) l_s.
- **Item 4, the rank rule on toys.** The chiral partition function ∏(1 − qⁿ)^{−24} · E₄(q)^k has 24 − 8k non-compact bosons and 8k compact ones with their E₈-lattice sum (E₄ is the E₈ theta function). A three-parameter fit of ln d(N) − 4π√N = −B ln N + c₀ + c₁′/√N at N = 400, 800, 1199 gives B = 6.742, 4.744, 2.747, 0.749 for k = 0–3, against (3 + 24 − 8k)/4: summing a rank-d lattice lowers B by d/4. At fixed lattice vector λ the count is ∏(1 − qⁿ)^{−24} at level N − λ²/2: B = 6.742 at λ = 0 and at λ² = 2, i.e. 27/4 whatever k is. Fixing only an E₇ sublattice's charges (k = 1, E₇ charge 0): E₈ ⊃ E₇ × A₁, and the A₁ root lattice is then summed, so the count is ∏(1 − qⁿ)^{−24} · Σ_n q^{n²}; the fit gives B = 6.49 against (3 + 16 + 7)/4 = 13/2. The light-cone superstring sector 16 ∏((1 + qⁿ)/(1 − qⁿ))⁸ (8 bosons, 8 fermions), fitted with exponent 2π√(2N), gives B = 2.750 = 11/4: fermions add nothing.
- **Item 4, the vacua.** Per-level condition c₁ = 2(B_L + B_R): toroidal 2(11/4 + 11/4) = 11 and 2(27/4 + 11/4) = 19; type II CY3 2(5/4 + 5/4) = 5 ⇔ n_v − n_h = 54; heterotic K3 × T² B_L = (3 + 2 + 17)/4 = 11/2, B_R = (3 + 2 + 2)/4 = 7/4, c₁ = 29/2 ⇔ n_v − n_h = 109.
- **Item 5.** Closed string: S per level = … − 2(B_L + B_R) ln(l_s M). Per unit mass: … − (2(B_L + B_R) − 1) ln M. At fixed g, ln r₊ = ln M + const, so matching Sen's mixed ensemble needs C_local = −c₁ = 1 − 2(B_L + B_R): −4 (type II CY3, c₁ = 4 ⇔ n_v − n_h = 48), −27/2 (heterotic K3 × T², c₁ = 27/2 ⇔ n_v − n_h = 103), −10 and −18 (toroidal). Field content with [1]'s weights: N = 8 (1 graviton, 8 Majorana gravitini, 28 vectors, 56 Majorana, 70 scalars) gives −c₁ = (2/90)(70 + 98 − 364 − 466 + 212) = −10; each scalar dualised to a 2-form adds 90 · 2/90 = 2, so five give 0. N = 4 supergravity (4 Majorana gravitini, 6 vectors, 4 Majorana, 2 scalars) gives −2, or 0 with the axion as a 2-form; an N = 4 vector multiplet (1 vector, 4 Majorana, 6 scalars) gives 0.

```check
import math
from fractions import Fraction as F
def c1(N0=0, N12=0, N1=0, N32=0, N2=0, NA=0):   # Solodukhin, chi = 2, N12 and N32 Majorana
    return F(2, 90) * (-N0 - F(7, 4) * N12 + 13 * N1 + F(233, 4) * N32 - 212 * N2 - 91 * NA)
def Csen(nS=0, nV=0, nF=0, n32=0):              # Sen Eq. 1.2, nF Dirac, one graviton
    return F(1, 90) * (2 * nS - 26 * nV + 7 * nF - F(233, 2) * n32 + 424)
# item 1: -c1 = C_local field by field
assert -c1(N2=1) == Csen() == F(212, 45)
assert -c1(N0=1, N2=1) == Csen(nS=1) and -c1(N1=1, N2=1) == Csen(nV=1)
assert -c1(N12=2, N2=1) == Csen(nF=1) and -c1(N32=1, N2=1) == Csen(n32=1)
assert -c1(NA=1) == F(91, 45)
# item 2: multiplets and the matching condition c1 = 2 B_closed = 11
grav, vt = c1(N2=1, N32=2, N1=1), c1(N0=1, NA=1, N12=2, N1=1)
vec, hyp, ten = c1(N1=1, N12=2, N0=2), c1(N0=4, N12=2), c1(NA=1, N12=2, N0=3)
assert (grav, vt, vec, hyp, ten) == (F(-11, 6), F(-11, 6), F(1, 6), F(-1, 6), F(-13, 6))
het = lambda d: grav + vt + d * vec        # d = n_v - n_h (a hyper is minus a vector)
t2 = lambda d: grav + ten + d * vec
assert vec == -hyp and het(88) == 11 and t2(90) == 11
# item 3a: the E7 x E8 x U(1)^2 example
nv = 133 + 248 + 2
assert nv == 383 and nv - 88 == 295 and het(nv - 255) == F(53, 3)
# item 3b: sigma in Eq. "g", item 3c: r+ at g_cr
c, B, cc1, x = 12.0, 5.5, 3.0, 1.0e4
g2 = (2 * math.pi * math.sqrt(c / 6) * x + (cc1 - 2 * B) * math.log(x)) / (4 * math.pi * x * x)
sig = math.sqrt(24 / c) * (cc1 - 2 * B) / (4 * math.pi)
near(g2, math.sqrt(c / 24) / x**2 * (x + sig * math.log(x)), rel=1e-12)
near(2 * (math.sqrt(c / 24) / x) * x, math.sqrt(c / 6), rel=1e-12)   # r+/l_s = sqrt(c/6)
# item 4: the rank rule on toys
NMAX = 1200
sig1 = [0] + [sum(d for d in range(1, m + 1) if m % d == 0) for m in range(1, NMAX)]
P = [1] + [0] * (NMAX - 1)
for m in range(1, NMAX):
    P[m] = 24 * sum(sig1[j] * P[m - j] for j in range(1, m + 1)) // m
E4 = [1] + [240 * sum(d**3 for d in range(1, m + 1) if m % d == 0) for m in range(1, NMAX)]
def mul(a, b):
    out = [0] * NMAX
    for i, ai in enumerate(a):
        if ai:
            for j in range(NMAX - i):
                out[i + j] += ai * b[j]
    return out
def fitB(a, A=4 * math.pi, Ns=(400, 800, 1199)):
    M = [[-math.log(N), 1.0, 1 / math.sqrt(N), math.log(a[N]) - A * math.sqrt(N)] for N in Ns]
    for i in range(3):
        p = M[i][i]; M[i] = [v / p for v in M[i]]
        for j in range(3):
            if j != i:
                f = M[j][i]; M[j] = [u - f * v for u, v in zip(M[j], M[i])]
    return M[0][3]
a = P[:]
for k in range(4):                            # summed: 24 - 8k non-compact, 8k compact
    near(fitB(a), (3 + 24 - 8 * k) / 4, rel=0.01)
    a = mul(a, E4)
near(fitB(P), 27 / 4, rel=0.01)               # fixed lambda = 0: oscillators only, any k
near(fitB([0] + P[:-1]), 27 / 4, rel=0.01)    # fixed lambda^2 = 2: level shifted by 1
thA1 = [0] * NMAX                             # sum_n q^(n^2): A1 root lattice summed
for n in range(-40, 41):
    if n * n < NMAX:
        thA1[n * n] += 1
near(fitB(mul(P, thA1)), (3 + 16 + 7) / 4, rel=0.01)   # E7 charges fixed, A1 summed
s = [0] + [16 * sum(d for d in range(1, m + 1) if m % d == 0 and (m // d) % 2 == 1) for m in range(1, NMAX)]
G = [1] + [0] * (NMAX - 1)                    # prod((1+q^n)/(1-q^n))^8
for m in range(1, NMAX):
    G[m] = sum(s[j] * G[m - j] for j in range(1, m + 1)) // m
near(fitB(G, A=2 * math.sqrt(2) * math.pi), 11 / 4, rel=0.01)
# item 4: the vacua, B = (3 + D_perp + r)/4 with D_perp = 2
Bs = lambda r: F(3 + 2 + r, 4)
assert Bs(6) == F(11, 4) and Bs(22) == F(27, 4)                     # toroidal
assert 2 * (Bs(6) + Bs(6)) == 11 and 2 * (Bs(22) + Bs(6)) == 19
assert Bs(0) == F(5, 4) and 2 * (Bs(0) + Bs(0)) == 5 and t2(54) == 5   # type II CY3
BL, BR = Bs(7 + 8 + 2), Bs(2)                                      # heterotic K3 x T2
assert (BL, BR) == (F(11, 2), F(7, 4)) and 2 * (BL + BR) == F(29, 2) and het(109) == F(29, 2)
# item 5: per unit mass, mixed ensemble: C_local = -c1 = 1 - 2(B_L + B_R)
Cneed = lambda bl, br: 1 - 2 * (bl + br)
assert Cneed(Bs(0), Bs(0)) == -4 and t2(48) == 4
assert Cneed(BL, BR) == F(-27, 2) and het(103) == F(27, 2)
assert Cneed(Bs(6), Bs(6)) == -10 and Cneed(Bs(22), Bs(6)) == -18
assert Csen() > 0
N8 = -c1(N2=1, N32=8, N1=28, N12=56, N0=70)
assert N8 == -10 and -c1(N2=1, N32=8, N1=28, N12=56, N0=65, NA=5) == 0
N4 = -c1(N2=1, N32=4, N1=6, N12=4, N0=2)
assert N4 == -2 and -c1(N2=1, N32=4, N1=6, N12=4, N0=1, NA=1) == 0
assert c1(N1=1, N12=4, N0=6) == 0
assert N8 == Cneed(Bs(6), Bs(6)) and N4 + 22 * 0 != Cneed(Bs(22), Bs(6))
```

## What it assumes
- [1]'s black-hole entropy (its Eq. 5) is a one-loop scaling argument. Equating its coefficient with Sen's uses only the field weights. Sen's zero-mode and Laplace-transform terms [3, Sec. 1] vanish in the D = 4 mixed ensemble. Which of Sen's ensembles [1]'s "microcanonical" entropy is, [1] does not say. Item 5's choice of the mixed ensemble is mine; it is the one that sums over spin, as the string count at fixed level does, and fixes charges.
- Item 4: the rule B = (3 + D_⊥ + r)/4 is derived for free bosons from the factorisation η⁻¹ Σ_λ q^{λ²/2} and checked on chiral lattice toys and the superstring light-cone sector. That an interacting compact internal CFT (the CY3 sigma model; the K3 sigma model with its gauge bundle) adds nothing to B at fixed charges is assumed, as in Kani & Vafa's rule; it is not checked. The ranks used: r = 0 for type II on CY3 (vectors from RR, no isometries; argued) and r_L = 17, r_R = 2 for heterotic on K3 × T² (the Cartan of E₇ × E₈ × U(1)² and the right-moving T² charges). Level matching is treated as in [1] (d = d_L d_R at N_L = N_R); a fixed charge with p_L² ≠ p_R² shifts N_L − N_R by a constant and does not change B.
- The string side is a single free string at rest; that Sen's ensemble also counts states at zero spatial momentum is assumed.
- Kani & Vafa (1990) is cited through [1] only. It is not opened here. The CY3 and K3 × T² statements on which charges are perturbative are standard but not from an opened source.
- The heterotic and type II multiplet contents are [1]'s (citing Antoniadis, Gava & Narain). The anomaly weights are Christensen & Duff's as printed in [1]. The N = 4 and N = 8 field contents in item 5 are the standard ones, not taken from an opened source.

## What it leaves open
- The bar is not met. No string theory count of non-extremal four-dimensional microstates with a logarithm exists in the sources opened. [1] is a condition at one coupling, and [1, Eq. "g"] shows the condition can be traded for a shift of g_cr.
- The K3 assumption in item 4: whether the K3 sigma model with its gauge bundle changes B at fixed E₇ × E₈ × U(1)² charges. The heterotic −27/2 depends on it.
- The 2-form question: whether a 2-form's weight (91/45) belongs in Sen's C_local, given its zero modes. It decides whether toroidal type II meets its condition (−10 in the all-scalar frame) or not ([1]'s c₁ = 0).
- Sen's coefficient in an ensemble that also sums over charges is not in the sections of [3] opened here.
- A sharper version would need the single-string density of states at fixed four-dimensional mass and charges, including self-gravitation (Horowitz & Polchinski 1998; Chen, Maldacena & Witten 2021, neither opened). It would also need a matching that fixes the order-one factor of [2].

## Sources
1. Solodukhin 1997, "Entropy of Schwarzschild black hole and string-black hole correspondence", Phys. Rev. D 57, 2410 (1998), arXiv:hep-th/9701106v3 (v2 is a withdrawal notice; v3 is the extended version quoted here). **Opened** (TeX e-print, in full). Equation names are its TeX labels.
2. Horowitz & Polchinski 1997, "A Correspondence Principle for Black Holes and Strings", Phys. Rev. D 55, 6189, arXiv:hep-th/9612146. **Opened** (TeX e-print): the unnumbered opening and Sec. 2 (Schwarzschild and charged black holes).
3. Sen 2012, "Logarithmic Corrections to Schwarzschild and Other Non-extremal Black Hole Entropy in Different Dimensions", arXiv:1205.0971. **Opened** (TeX e-print): Sec. 1 (Eq. 1.2, TeX label eclocfinint; Eq. 1.4, emixedres; the paragraph on string theory) and Sec. 3.2 (label sother, Eqs. eg7b–eg7a).
4. `survey/string-theory/bh-entropy.md` and `problems/log-correction/partial/sen-coefficient-by-size.md` (this repository), for Sen's formula and the string-theory cell.
5. Kani & Vafa 1990, Comm. Math. Phys. 130, 529. **Not opened** (cited through [1]).

## Proposed README line
- [string-correspondence-logarithm](partial/string-correspondence-logarithm.md): literature; string theory's one published Schwarzschild logarithm match (Solodukhin 1997, via the Horowitz–Polchinski correspondence principle) is a condition, not a count. Its black-hole side −c₁ equals Sen's C_local field by field (212/45 for pure gravity). The string side's exponent is B = (3 + D_⊥ + r)/4 per sector, with r the rank of the free worldsheet currents whose 4D gauge charges are held fixed; Solodukhin's 11/4 holds in no N = 2 vacuum (type II on CY3: r = 0, B = 5/4; heterotic K3 × T²: B_L = 11/2, B_R = 7/4, with a K3 caveat). In Sen's mixed ensemble the condition is C_local = 1 − 2(B_L + B_R) = −4 (type II CY3) or −27/2 (heterotic K3 × T²), which pure gravity misses; toroidal N = 8 meets its −10 only with all scalars undualised. A mismatch can be absorbed into the critical coupling. Three slips corrected: n_h = 295, not 255; σ is half as large; r₊ = √(c/6) l_s.

## Notes for the reviewer
- Second revision (after #2193 and #2198), answering @jaearl's review of #2198. What changed, items 4–5 only, plus the minor points:
  - Item 4 now states the rule as B = (3 + D_⊥ + r)/4 per sector, r = rank of the free worldsheet currents whose charges are 4D gauge charges held fixed, as the review suggested, and applies it vacuum by vacuum: toroidal (r = 6 per type II sector; r_L = 22, r_R = 6 heterotic; [1] says c₁ = 0 there), type II CY3 (r = 0, B = 5/4, per-level c₁ = 5), heterotic K3 × T² (r_L = 17, r_R = 2, B_L = 11/2, B_R = 7/4, per-level c₁ = 29/2, with the K3 caveat stated as an assumption). The −10 / −18 headline and n_v − n_h = 84 / 130 are gone for N = 2.
  - Item 5: C_local = −4 (type II CY3, n_v − n_h = 48) and −27/2 (heterotic K3 × T², n_v − n_h = 103, conditional). New computed point: for the toroidal cases the content is fixed. With [1]'s own weights, N = 8 with 70 scalars gives −c₁ = −10, exactly the type II toroidal requirement; five scalars dualised to 2-forms give [1]'s c₁ = 0. N = 4 gives −2 or 0 (N = 4 vector multiplets 0) against −18. This is flagged as frame-dependent (the 2-form open item) and not claimed as a match.
  - New toy check: fixing only an E₇ sublattice's charges in the k = 1 E₈ toy (A₁ root lattice summed, ∏(1−qⁿ)^−24 Σ q^{n²}) gives B = 6.49 against (3 + 16 + 7)/4 = 6.5, so r counts only the fixed charges.
  - Source 1 now cited as hep-th/9701106v3 (v2 is the withdrawal notice); the H&P quotation is placed in the unnumbered opening.
  - Conclusion line and README line follow. Items 1–3 and 6 unchanged.
- Repo commit read: 9260253 (fresh pull at the start of this run). Grep of the whole clone for 9701106, Kani, string-correspondence: no hits (the file is not on main).
- Check block run with my own small `near` runner (python -I): passes, 10 near calls plus asserts, about 1 s. Project checker (run_checks.py, check_quotes.py, check_format.py) NOT run.
- Every quotation string-searched with my own script against the saved TeX of hep-th/9701106 (v3), hep-th/9612146 and 1205.0971 (whitespace normalised): all found, including the new "vanishes ($c_1=0$) for $N=4,~8$ supergravity theories" from [1] after Eq. 8.
- Web search (one, standard, this run) for criticism of Solodukhin's c₁ = 2B matching: none. Surfaced 0911.4379 (Cai, Cao & Ohta; search summary only, not opened), which calls a related trace-anomaly relation "just an assumption" in its own setting, and the v2 withdrawal notice.
- Downloads: none this run (reused the TeX of hep-th/9701106, hep-th/9612146 and 1205.0971 from earlier runs).
- Disclosure: every partial in problems/log-correction/partial/ is by codinhood (git log --diff-filter=A); this file cites sen-coefficient-by-size. The reviewer of #2198 was @jaearl; this revision follows that review and does not review jaearl's work.
- Branch: submit_result pins task/4346-codinhood (stale, older rg-improved-logarithm-sign.md, PR 213); it must not be merged for this submission. Content only.