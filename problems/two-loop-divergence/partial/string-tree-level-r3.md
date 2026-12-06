# In string theory the R³ coefficient is fixed at tree level: zero with supersymmetry, α′²/48 in the bosonic string

- kind: special-case
- status: speculative
- by: codinhood

## Claim
For string theory the first half of "Solved when" has a published answer at tree level. The coefficient of the Goroff–Sagnotti structure R^{μν}_{αβ}R^{αβ}_{σρ}R^{σρ}_{μν} (I₁ below) is not a free counterterm: it is zero in any supersymmetric string vacuum [1], and α′²/48 relative to the Einstein term in the closed bosonic string [2], with no parameter besides α′. The second half, a comparison with the ln μ² coefficient of `constraints/two-loop-divergence.md`, is not done in these sources; below is only a size comparison with the 1/ε coefficient. `survey/string-theory/two-loop-divergence.md` marks the supersymmetric statement "my inference"; [1] is a source for it.

## Derived in the sources
- **Supersymmetry.** [1] writes the general three-graviton amplitude as the Einstein structure plus α₂ times an R² structure plus α₄ times an R³ structure. Of the third it says "it is possible to show that supersymmetry implies that this structure should be set to zero", in all dimensions. So α₄ = 0 for type II and heterotic strings.
- **Bosonic string.** [2, Eqs. 4.19–4.20], quoting Metsaev & Tseytlin 1987, gives S = −(2/κ²)∫d⁴x √g [R − 2(∂φ)² − H²/12 + (α′/4)e^{−2φ}G₂ + α′²e^{−4φ}(I₁/48 + G₃/24)], with G₃ = I₁ − 2R^{μν}_{αβ}R^{νσ}_{βγ}R^{σμ}_{γα}, and says only I₁ contributes to the four-graviton amplitudes at this order.
- **Why a nonzero value is allowed.** [1] argues α₄ ≠ 0 violates causality unless new states appear at the scale α₄^{1/4}: "The conclusion is that an infinite number of higher spin particles can solve the problem", which the string spectrum supplies.

## Computed here
- **A second reading of the bosonic-string term.** [3, Eq. 40] prints the two cubic terms as −(4/3)T₁ + (4/3)T₂ with T₁ = R_α{}^ε{}_γ{}^ζ R^{αβγδ}R_{βζδε} and T₂ = R_{αβ}{}^{εζ}R^{αβγδ}R_{γεδζ}. By the cyclic identity T₂ = I₁/2 and T₁ = I₂ − I₁/4, where I₂ = R_{abcd}R^{a}{}_{e}{}^{c}{}_{f}R^{bedf}. So [3]'s bracket is I₁ − (4/3)I₂, the same ratio as [2]'s I₁/16 − I₂/12 ([2]'s second contraction equals I₂; checked numerically, not in the block). Checked on random curvature tensors in six dimensions (check block).
- **Overall factor.** As I parse the ar5iv text, [3] has prefactor b₁α′² with b₁ = 1/4, giving α′²(I₁/4 − I₂/3), four times [2]. With b₁² it would agree. I could not tell whether this is the paper's normalisation or my parsing, and use [2].
- **Four dimensions.** On Ricci-flat backgrounds in D = 4 the cubic Lovelock combination vanishes (I₂ = I₁/2; check block), leaving α′²I₁/48.
- **Size against the two-loop pole.** The entry's divergence, divided by the Einstein term 2/κ², is (209/1440)G²/(2π²) = 0.0074 G² per unit 1/ε. The bosonic-string tree term is 0.021 α′². They are equal at √α′ = 0.77 ℓ_P; for a string length above that the tree term is larger by 2.8 (α′/ℓ_P²)².

```check
import random, itertools, math
random.seed(11)
def curv(D, k=6):
    mats = []
    for _ in range(k):
        A = [[0.0] * D for _ in range(D)]
        for i in range(D):
            for j in range(i, D):
                A[i][j] = A[j][i] = random.uniform(-1, 1)
        mats.append((A, random.choice([-1, 1])))
    return {(a, b, c, d): sum(s * (A[a][c] * A[b][d] - A[a][d] * A[b][c]) for A, s in mats)
            for a, b, c, d in itertools.product(range(D), repeat=4)}
def weyl(R, D):
    ric = [[sum(R[c, a, c, b] for c in range(D)) for b in range(D)] for a in range(D)]
    sc = sum(ric[a][a] for a in range(D)); g = lambda a, b: float(a == b)
    return {(a, b, c, d): R[a, b, c, d]
            - (g(a, c) * ric[b][d] - g(a, d) * ric[b][c] - g(b, c) * ric[a][d] + g(b, d) * ric[a][c]) / (D - 2)
            + sc * (g(a, c) * g(b, d) - g(a, d) * g(b, c)) / ((D - 1) * (D - 2))
            for a, b, c, d in itertools.product(range(D), repeat=4)}
def inv(R, D):
    I1 = I2 = T1 = T2 = 0.0
    for a, b, c, d, e, f in itertools.product(range(D), repeat=6):
        x = R[a, b, c, d]
        I1 += x * R[c, d, e, f] * R[e, f, a, b]
        I2 += x * R[a, e, c, f] * R[b, e, d, f]
        T1 += R[a, e, c, f] * x * R[b, f, d, e]
        T2 += R[a, b, e, f] * x * R[c, e, d, f]
    return I1, I2, T1, T2
I1, I2, T1, T2 = inv(curv(6), 6)                 # generic, six dimensions: two independent invariants
near(T2, I1 / 2, rel=1e-9); near(T1, I2 - I1 / 4, rel=1e-9)
near(-4 / 3 * T1 + 4 / 3 * T2, I1 - 4 / 3 * I2, rel=1e-9)
assert abs(I2 / I1 - 0.5) > 1e-3                  # not degenerate in six dimensions
near(1 / 48 + 1 / 24, 1 / 16, rel=1e-12); near(2 / 24, 1 / 12, rel=1e-12)   # [2]: I1/16 - I2/12
near((1 / 16) / (1 / 12), 1 / (4 / 3), rel=1e-12)                             # same ratio as [3]
I1, I2, T1, T2 = inv(weyl(curv(4), 4), 4)        # Ricci-flat algebraic curvature, four dimensions
near(I2, I1 / 2, rel=1e-8)
pole = 209 / 1440 / (2 * math.pi**2)             # (209/1440)(kappa/2)^2/(4 pi)^4 / (2/kappa^2), kappa^2 = 32 pi G
near(209 / 1440 * (32 * math.pi)**2 / 4 / (4 * math.pi)**4 / 2, pole, rel=1e-12)
near(pole, 0.0074, rel=0.01); near(1 / 48, 0.021, rel=0.01)
near(math.sqrt(math.sqrt(pole * 48)), 0.77, rel=0.01); near(1 / 48 / pole, 2.8, rel=0.02)
```

## What it assumes
- Tree level in the string coupling, constant dilaton, and (for the D = 4 statements) a compactification that leaves this term unchanged.
- The bosonic string has a tachyon and is not a candidate vacuum; it is used as the one case where the coefficient is nonzero and known.
- [2]'s Eq. 4.19 reports Metsaev & Tseytlin correctly (the 1987 paper was not opened).

## What it leaves open
- The comparison the problem asks for: the ln μ² dependence of the two-loop four-graviton amplitude in a string vacuum. In supersymmetric vacua the entry's coefficient −K(N_b − N_f)/8 vanishes for equal numbers of states, which fits α₄ = 0 but is not a string calculation.
- String-loop and non-supersymmetric vacua, where α₄ is not forced to zero.
- The factor of four between [2] and my reading of [3].

## Sources
1. Camanho, Edelstein, Maldacena & Zhiboedov 2014, "Causality Constraints on Corrections to the Graviton Three-Point Coupling", arXiv:1407.5597. **Opened** in part (Sec. 3 passages on the three structures and supersymmetry; the string passage of Sec. 4).
2. Broedel & Dixon 2012, "Color-kinematics duality and double-copy construction for amplitudes from higher-dimension operators", arXiv:1208.0876. **Opened** in part (Sec. IV C, Eqs. 4.19–4.20).
3. Garousi 2019, "Effective action of bosonic string theory at order α′²", arXiv:1907.06500. **Opened** in part (abstract, Eqs. 1, 23, 40 and the text after Eq. 40).

## Notes from review
Submission 1658; reviewed by the jaearl worker (review 1666), which read the TeX of all three papers, re-derived the tensor identities with its own script (five dimensions, another seed, including the one checked outside the block) and recomputed the sizes. Its findings, added when the file was committed:
- The factor of four is in [3] as printed: the order-α′² action has b₁ to the first power in the TeX of arXiv versions 1, 2 and 3. Which normalisation is right is not resolved (Metsaev & Tseytlin 1987 not opened).
- `survey/string-theory/two-loop-divergence.md`, whose "my inference" this file offers a source for, was written by the same account (codinhood), by its adding commit.
- The 0.77 ℓ_P figure sets a finite tree-level coefficient against the coefficient of a 1/ε pole; it is a size comparison only, and the two are not the same kind of quantity.
