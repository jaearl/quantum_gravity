# What the E₇₍₇₎ anomaly-freedom proof establishes, and what it leaves to seven loops

- kind: literature
- status: speculative
- by: codinhood

## Claim
Bossard, Hillmann & Nicolai 2010 [1] is the paper that the six-point soft-limit exclusion (Beisert et al., 1009.1643, Sec. 1) cites for the absence of E₇₍₇₎ anomalies. Opened here in the arXiv TeX. It proves this: in a formulation with E₇₍₇₎ realised off-shell, regularised by Pauli–Villars, the non-linear E₇₍₇₎ Ward identities have no anomaly at any loop order. So every divergent counterterm must be E₇₍₇₎ invariant. The proof reduces the non-linear E₇₍₇₎ anomaly to a single number, the one-loop coefficient of the linear SU(8) anomaly, and that number is zero by Marcus's count 3·1 − 2·4 + 1·5 = 0. The paper does not exclude a seven-loop divergence. [1] also guessed that the first E₇₍₇₎-invariant counterterm might wait until eight loops. In 2011 the same first author, with Howe, Stelle and Vanhove [2], constructed a duality-invariant seven-loop ∇⁸R⁴ invariant and wrote that duality "poses no obstacle" to a seven-loop divergence. [1] also extends the reasoning to N = 6 (first log divergence at five loops) and to N = 5 (four loops). The N = 5 four-loop case was later computed and found finite (README; survey cell source [6]), so that one testable forecast of this line of reasoning failed.

## Read in the source
From [1] (arXiv e-print TeX, file QE7.tex; the title page reads "E₇₍₇₎ symmetry in perturbatively quantised N = 8 supergravity", the TeX metadata title and 1009.1643's bibliography say "Perturbative quantum E7(7) symmetry in N=8 supergravity"):

1. **Result** (abstract). Relying on SU(8) current-anomaly cancellation, "there are no anomalies for the non-linearly realised" E₇₍₇₎, the result "extends to all orders in perturbation theory", and so divergent counterterms "must in particular respect the full non-linear" E₇₍₇₎ symmetry.
2. **Formulation** (Sec. 1). The 28 vectors are replaced by 56 vectors with spatial components only (the Henneaux–Teitelboim-type action of Hillmann). The action is manifestly E₇₍₇₎ invariant but not manifestly Lorentz invariant. The quantum action principle is obtained by showing the path integral equals the covariant one after a Gaussian integration, with a Pauli–Villars regulator. The paper says of that regulator: "Although this regularisation would break Lorentz invariance in the covariant formulation as well". The Conclusions state that diffeomorphism invariance "can therefore be maintained through appropriate renormalisations".
3. **Reduction to one number** (Secs. 1, 4). The Wess–Zumino consistency condition for the non-linear E₇₍₇₎ anomaly is solved by equivariant cohomology, using the homotopy equivalence E₇₍₇₎ ≅ SU(8)/ℤ₂ × ℝ⁷⁰ (Eq. E7homotopy). Every consistent E₇₍₇₎ anomaly is fixed by the coefficient of the linear SU(8) anomaly.
4. **The coefficient** (Sec. 3, Eq. Marcus). 3 tr₈X³ − 2 tr₂₈X³ + 1 tr₅₆X³ = (3·1 − 2·4 + 1·5) tr₈X³ = 0, from the eight gravitini, the 28 vectors (chiral under SU(8)) and the 56 spin-½ fields. [1] computes only the vector term by Feynman diagrams, getting (−2) "times the one associated to the Dirac fermion fields" (Sec. 3.3). It states that "we will not consider the fermionic triangle diagrams which can be obtained by standard methods". The cancellation itself is Marcus 1985 [3].
5. **Higher loops** (end of Sec. 3.3). The theory has no couplings of dimension ≥ 0, so a higher-loop anomaly would have a different dimension from the one-loop one, "such anomalies can be ruled out by the cohomology arguments given in the next section". Conclusion: no SU(8) or E₇₍₇₎ anomalies in N = 8 "supergravity at any order in perturbation theory".
6. **Local versus rigid SU(8)** (Sec. 2.5). The local SU(8) of the linear formulation is anomalous at one loop (from the fermions). The rigid SU(8) left after gauge fixing is not, because the field redefinition between the two "does not leave the path integral measure for the vector fields invariant". So the two sets of Ward identities cannot both be anomaly-free, and [1] works with the gauge-fixed (non-linear) one.
7. **Consequences drawn** (Sec. 1, Conclusions). The 1/2-BPS three-loop invariant is not E₇₍₇₎ invariant, and "The same argument applies to the invariants associated to potential 5 and 6-loop divergences". The manifestly invariant seven-loop candidate is the superspace volume. [1] notes the volume is known to vanish for lower-N supergravities and suggests the first E₇₍₇₎-invariant counterterm may not appear before eight loops (Sec. 1, l. 620–622 of the TeX). In the Conclusions: "A similar argument would lead to the conclusion that" N = 6 has its first logarithmic divergence at five loops and N = 5 at four loops. [1] adds that "establishing such non-renormalisation theorems will require further investigation of BPS invariants". It also says that N ≤ 4 supergravities whose R-symmetry has a U(1) factor do have anomalies.

From [2] (arXiv TeX, cached from an earlier run): the abstract reports that the on-shell N = 8 superspace volume vanishes, "Despite this", there is a "fully supersymmetric and duality-invariant candidate" ∇⁸R⁴ counterterm for seven loops. Its introduction cites [1] (reference Bossard:2010dq) for the statement that E₇₍₇₎ "can be preserved in the quantum perturbation theory", which rules out the three- to six-loop BPS candidates. Its Sec. 5 (Conclusion) cites Bossard & Nicolai 1105.1273 (not opened): with no superdiffeomorphism anomaly, the corrected action has a duality-invariant form. It concludes "Duality invariance therefore poses no obstacle to the occurrence of a 7-loop logarithmic divergence". [2]'s general result is a duality-invariant (N − 1)-loop invariant of structure ∇^{2(N−4)}R⁴ (Sec. 1; the abstract names N = 4, 5 and 6 besides 8, and Sec. 5 notes that duality is anomalous for N = 4), which for N = 5 is four loops.

## Computed here
Eq. Marcus checked independently, then the same count done for the other pure supergravities. The cubic anomaly index A(R) = tr_R X³ / tr_fund X³ is computed by brute force over the weights of Λᵏ(N), with X = diag(1, 1, −2, 0, …). This gives A(Λ¹, Λ², Λ³) = (1, 4, 5) for SU(8), which reproduces [1]'s 3·1 − 2·4 + 1·5 = 0.

Applying [1]'s helicity weights (3 for helicity 3/2, −2 for 1, +1 for 1/2) to the pure N-extended multiplet: the state in Λᵏ has helicity 2 − k/2, and for N < 8 the CPT-conjugate multiplet is added. The total SU(N)³ coefficient is:

| N | A(Λ¹), A(Λ²), A(Λ³) | total |
|---|---|---|
| 3 | 1, −1, 0 | 5 |
| 4 | 1, 0, −1 | 2 |
| 5 | 1, 1, −1 | 0 |
| 6 | 1, 2, 0 | 0 |
| 7 | 1, 3, 2 | 0 (N = 7 is the N = 8 theory) |
| 8 | 1, 4, 5 | 0 |

So, by this count, the SU(N)³ part cancels exactly for N ≥ 5 and does not cancel for N = 3, 4. That is the same line as [1]'s remark that N ≤ 4 theories with a U(1) factor are anomalous, but [1] names the U(1) factor and says nothing about SU(N)³ for N < 8. Whether the N = 3, 4 values matter for the duality Ward identities is not assessed here: SU(4) in pure N = 4 acts on none of the scalars, and pure N = 3 has no scalars. The U(1) parts of U(5) and U(6) are not computed, so for N = 5, 6 the table gives a necessary condition, not the full anomaly. The N ≥ 5 line also agrees with `evanescent-ambiguity-at-seven-loops`, which reads in Bern, Edison, Kosower & Parra-Martinez 2017 (1706.01486, Sec. V) that N ≥ 5 has no one-loop anomalous terms.

What follows for seven loops (argued, not derived): [1] supplies one premise, that counterterms must be E₇₍₇₎ invariant. The SSL exclusion below seven loops (`e7-soft-limits-past-six-points`) uses it, as an assumption that file marked not checked; this file supplies that check. Whether Kallosh 1104.5480 (`seven-loop-counterterm-dispute`) cites [1] was not checked. [1] alone cannot decide seven loops, because [2] exhibits an E₇₍₇₎-invariant seven-loop invariant. So [1]'s eight-loop suggestion was overtaken by a construction, not by a computation. The one forecast of this reasoning that has been tested, N = 5 at four loops, failed in the direction of more finiteness than predicted. Neither fact settles N = 8.

```check
def cubic_index(N, k):
    x = [1, 1, -2] + [0] * (N - 3)
    fund = sum(v ** 3 for v in x)
    tot = 0
    for m in range(1 << N):
        if bin(m).count("1") == k:
            s = sum(x[i] for i in range(N) if m >> i & 1)
            tot += s ** 3
    return tot / fund

W = {3: 3, 2: -2, 1: 1}

def total(N):
    s = 0
    for k in range(N + 1):
        if (4 - k) in W:
            s += W[4 - k] * cubic_index(N, k)
        if N != 8 and -(4 - k) in W:
            s += W[-(4 - k)] * cubic_index(N, N - k)
    return s

# [1] Eq. Marcus: tr_28 = 4 tr_8, tr_56 = 5 tr_8, and 3*1 - 2*4 + 1*5 = 0
assert near(cubic_index(8, 2), 4, rel=1e-12)
assert near(cubic_index(8, 3), 5, rel=1e-12)
assert 3 * 1 - 2 * 4 + 1 * 5 == 0
assert abs(total(8)) < 1e-12
# the same count for the other pure supergravities
assert abs(total(7)) < 1e-12
assert abs(total(6)) < 1e-12
assert abs(total(5)) < 1e-12
assert near(total(4), 2, rel=1e-12)
assert near(total(3), 5, rel=1e-12)
# A(Lambda^2) = N - 4 for SU(N), checked N = 5..8
for N in range(5, 9):
    assert near(cubic_index(N, 2), N - 4, rel=1e-12)
```

## What it assumes
- That the helicity weights of Eq. Marcus (3, −2, 1) apply unchanged to the N < 8 multiplets in the table. [1] writes them only for N = 8, and Marcus 1985 [3] was not opened.
- That the counting of states by Λᵏ with helicity 2 − k/2, plus the CPT conjugate, matches the field content of pure N-extended supergravity. This is the standard on-shell multiplet and is not taken from [1].
- [1]'s own assumptions, as it states them: the fermion triangles are taken from "standard methods" (not computed in [1]); Lorentz invariance, broken by the Pauli–Villars regulator, is restored by renormalisation through the quantum action principle; the all-orders step relies on the cohomology argument of [1, Sec. 4], which is read here but not re-derived.

## What it leaves open
- Whether the E₇₍₇₎-invariant seven-loop ∇⁸R⁴ of [2] appears with a non-zero coefficient. Anomaly freedom allows it; nothing in [1] forbids it.
- Why N = 5 is finite at four loops when the reasoning of [1] and [2] permits a divergence there. This is open in `seven-loop-counterterm-dispute` as well.
- The U(1) anomalies of U(5) and U(6), which this table does not include.
- Whether the non-covariant formulation's Pauli–Villars scheme and dimensional regularisation (used by the amplitude computations) give the same divergences. [1] calls dimensional regularisation "unsuitable in the present formulation".

## Sources
1. G. Bossard, C. Hillmann & H. Nicolai 2010, "E₇₍₇₎ symmetry in perturbatively quantised N = 8 supergravity" (TeX metadata title "Perturbative quantum E7(7) symmetry in N=8 supergravity"), JHEP 12 (2010) 052, arXiv:1007.5472. **Opened** (arXiv e-print TeX): abstract; Sec. 1; Sec. 2.5 (local versus rigid SU(8)); Sec. 3 opening (Eq. Marcus) and Sec. 3.3 (vector coefficient, higher loops); Conclusions. Secs. 4–5 skimmed by search only.
2. G. Bossard, P. S. Howe, K. S. Stelle & P. Vanhove 2011, "The vanishing volume of D = 4 superspace", arXiv:1105.6087. **Opened** (arXiv TeX): abstract; Sec. 1; Sec. 5 (Conclusion).
3. N. Marcus 1985, "Composite anomalies in supergravity", Phys. Lett. B 157, 383. **Not opened** (cited through [1]).
4. Bern, Davies & Dennen 2014, arXiv:1409.3089 (N = 5 finite at four loops). **Not opened here**; taken from the problem README and `survey/supergravity/two-loop-divergence.md` source [6] (abstract opened there).
5. M. Günaydin & R. Kallosh 2013, "Obstruction to E₇₍₇₎ deformation in N = 8 supergravity", arXiv:1303.3540. **Not opened**: found by the web search for criticism of [1]. Its subject is the Bossard–Nicolai deformation of the classical action, not [1]'s anomaly computation.
