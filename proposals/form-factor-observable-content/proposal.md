# Where the form factor shows: nowhere in graviton trees, and as e^{s/M²} in matter annihilation

- id: form-factor-observable-content
- kind: note
- status: speculative
- task: 3342 (opening, requirement 11; bears on 1 and 2)

## The idea
`entire-form-factor-gravity` has "a function in place of a number": requirement 1 is not met because nothing fixes H, and requirement 11 is partly, on the strength of loop finiteness. This note asks a prior question: which observables depend on H at all, at tree level? Three answers, one from a published source and two computed here.

1. Graviton scattering: none. The tree amplitudes are Einstein's "regardless of the explicit form of the form factors" [1].
2. Matter exchanging one graviton: all of H, on both real half-axes. At spacelike momentum that is the potential of the proposal. At timelike momentum the exponential form factor multiplies an annihilation amplitude by e^{s/M²}, and tree-level unitarity fails at √s = 11.6 M: 0.15 eV if M is at its floor.
3. The one exception to answer 1 is a Riemann-squared term [1], the F₃ of `proposals/form-factor-horizon-entropy`: so that function is observable, in amplitudes and in the entropy.

So the count of inputs differs by sector, and for the exponential H "every order" of requirement 11 means every order below 11.6 M.

## Assumptions
1. Rules 1 to 3 of `proposals/entire-form-factor-gravity/proposal.md`; matter local and minimally coupled (its assumption 3). **Assumed.**
2. One-graviton exchange between conserved sources is the general-relativity expression times 1/a(k²) = e^{−H(k²/M²)}. **From the proposal** (its propagator, [3, Eq. 13]; the exchange integral with 1/a is [3, Eq. 20], and Eq. 21 is the erf potential of the exponential form factor).
3. Partial-wave unitarity, |Re a_J| ≤ ½, as the test of the tree level. **Assumed**; standard.

## Mathematical structure
**T1, graviton trees (from [1]).** For actions "quadratic in both, the Ricci and scalar curvature with form factors of the d'Alembertian operator inserted between", the on-shell four-graviton amplitudes "turn out to be the same as the ones of Einstein gravity regardless of the explicit form of the form factors", and by "a field redefinition" this holds "for any number of external gravitons" [1, abstract]. So in pure gravity H is not an input of any tree-level observable.

**T2, the exception (from [1]).** "when an operator quadratic in the Riemann tensor is added in any dimension (with the exception of the Gauss-Bonnet term in four dimensions) the result is completely altered, and the scattering amplitudes depend on all the form factors" [1, abstract]. This is F₃. It matches the entropy result: a constant F₃ is Gauss-Bonnet and shifts the entropy by a constant; its higher orders change both.

**T3, matter exchange (derived).** Two distinct massless minimally coupled scalars, 1 2 → 3 4 through an s-channel graviton. With T_μν = p₁μp₂ν + p₂μp₁ν − η_μν p₁·p₂ for each pair, the contraction T·T′ − ½TT′ equals −tu, so

$$A = 8\pi G\,\frac{tu}{s}\,e^{-H(-s/M^2)}\quad(\text{up to an overall sign}),\qquad a_0=\frac{Gs}{12}\,e^{-H(-s/M^2)},\quad a_2=-\frac{Gs}{60}\,e^{-H(-s/M^2)} .$$

**T4, the exponential form factor.** e^{−H(−s/M²)} = e^{s/M²}. |a₀| = ½ at x e^x = 6M_Pl²/M², x = s/M²:

| M | √s where tree unitarity fails |
|---|---|
| 0.013 eV | 11.6 M = 0.15 eV |
| 1 GeV | 9.2 M |
| 1 TeV | 8.5 M |

Read the other way: for the tree level to hold at √s = 13 TeV one needs M > 1.5 TeV; at 209 GeV, M > 24 GeV. A factor of ten in the amplitude moves these by 2%. The same equation, with a different constant, placed the pole of `form-factor-matter-loops` at 11.5 M: the two are one effect, seen first without any loop.

**T5, power-law form factors.** For [4, Eq. 41] H depends on (k²/M²)^{2γ+2}, an even power, so e^{−H} ≤ 1 on both half-axes and a₀ ≤ Gs/12: no failure below the Planck mass.

**T6, the count.**

| Sector, tree level | inputs beyond G |
|---|---|
| gravitons only, F₃ = 0 | none |
| gravitons only, F₃ ≠ 0 | F₃ and H |
| matter, spacelike exchange | H on the positive axis |
| matter, timelike exchange | H on the negative axis; exponential H: valid below 11.6 M only |

At momenta well below M every entry reduces to the Taylor coefficients of H, n of them at order (k²/M²)ⁿ.

```check
from math import log, exp, pi, sqrt
# T3: contraction for massless scalars in the centre-of-mass frame (metric mostly plus)
def dot(a, b): return -a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]
def T(p, q):
    eta = [[-1 if i == j == 0 else (1 if i == j else 0) for j in range(4)] for i in range(4)]
    return [[p[i] * q[j] + q[i] * p[j] - eta[i][j] * dot(p, q) for j in range(4)] for i in range(4)]
def con(A, B):                                   # A^{mu nu} B_{mu nu}
    sg = [-1, 1, 1, 1]
    return sum(A[i][j] * B[i][j] * sg[i] * sg[j] for i in range(4) for j in range(4))
def tr(A): return -A[0][0] + A[1][1] + A[2][2] + A[3][3]
E, c = 1.7, 0.31; s_ = sqrt(1 - c * c)
p1, p2 = [E, 0, 0, E], [E, 0, 0, -E]
q1, q2 = [E, E * s_, 0, E * c], [E, -E * s_, 0, -E * c]
s = 4 * E * E; t = 2 * dot(p1, q1)                # t = -(p1 - q1)^2 for massless momenta
u = 2 * dot(p1, q2)
assert abs(s + t + u) < 1e-12
A1, A2 = T(p1, p2), T(q1, q2)
assert abs(con(A1, A2) - 0.5 * tr(A1) * tr(A2) + t * u) < 1e-9
# partial waves of t u / s = s (1 - c^2)/4 with a_J = (1/32 pi) int dc P_J A, A = 8 pi G t u / s
n = 20000; h = 2 / n; cs = [-1 + (i + 0.5) * h for i in range(n)]
I0 = sum((1 - x * x) for x in cs) * h; I2 = sum((1 - x * x) * (3 * x * x - 1) / 2 for x in cs) * h
assert abs(I0 - 4 / 3) < 1e-6 and abs(I2 + 4 / 15) < 1e-6
assert abs(8 * pi / (32 * pi) / 4 * I0 - 1 / 12) < 1e-7 and abs(8 * pi / (32 * pi) / 4 * I2 + 1 / 60) < 1e-7
# T4: G s e^x / 12 = 1/2 with G = 1/M_Pl^2  ->  x e^x = 6 M_Pl^2 / M^2
def W(y):
    w = log(y) - log(log(y))
    for _ in range(60):
        w = w - (w + log(w) - log(y)) / (1 + 1 / w)
    return w
MPl = 1.2209e28                                  # eV
r = lambda M: sqrt(W(6 * MPl ** 2 / M ** 2))
assert abs(r(0.013) - 11.6) < 0.05 and abs(r(0.013) * 0.013 - 0.151) < 0.001
assert abs(r(1e9) - 9.2) < 0.05 and abs(r(1e12) - 8.5) < 0.05
Mmin = lambda rs: rs / sqrt(log(6 * MPl ** 2 / rs ** 2))
assert abs(Mmin(1.3e13) / 1.55e12 - 1) < 0.01 and abs(Mmin(2.09e11) / 2.35e10 - 1) < 0.01
assert abs(sqrt(W(60 * MPl ** 2 / 0.013 ** 2)) / r(0.013) - 1) < 0.02        # a factor ten in the amplitude
# T5: gamma = 3, H depends on z^8; e^{-H} <= 1 since H >= 0 (see form-factor-matter-loops, Step 5)
assert (-2.0) ** 8 == 2.0 ** 8
```

## What it has been checked against
- The potential: T3 at spacelike momentum is the proposal's Step for −(Gm/r) erf(Mr/2).
- [2], on a scalar toy model of this gravity: "one has to dress the bare vertices of the scattering diagrams by considering renormalised propagator and vertex loop corrections" to control large external momenta [2, abstract]. T4 is the size of the problem for local matter; whether dressing cures it is not examined here (the attack task on `form-factor-matter-loops` asks it).
- Not checked: [1] beyond its abstract; other spins in T3; loops.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 11 | partly | T6: finitely many inputs at each order in k²/M²; for exponential H the tree level itself ends at 11.6 M |
| 1 | not met | unchanged, but T1 says the graviton sector needs none of H at tree level |

Open question closed: on which observables the framework's function bears. Row 2 gains a second, loop-free reason to prefer the power-law class.

## How it differs from existing approaches
[1] gives T1 and T2; [2] the need for dressing. The amplitude with local matter, the numbers of T4 and the count T6 are this note's. I did not search for a published unitarity bound of this form.

## What it predicts
1. No graviton-only tree-level experiment can measure H (if F₃ = 0).
2. Exponential H with M below a TeV: tree-level annihilation through a graviton is strong at collider energies; with M at its floor, from 0.15 eV. The 56 μm prediction and tree-level control cannot both be kept.
3. Power-law H: neither problem.

## What would kill it
1. Local matter vertices carrying a compensating factor e^{−s/M²} by some consistency requirement.
2. The exponential growth being removed by resummation without a pole or strong coupling near 11.6 M.
3. [1]'s result failing when sources are present in a way that changes T1.
4. An error in T3's contraction (it is in the check block).

## Derived, argued, assumed
Derived: T3, T4, T5. From [1]: T1, T2. Argued: T6's last line, prediction 2. Assumed: 2 and 3 above.

## Sources
1. Donà, Giaccari, Modesto, Rachwał & Zhu 2015, "Scattering amplitudes in super-renormalizable gravity", arXiv:1506.04589. **Opened**: abstract only.
2. Talaganis & Mazumdar 2016, "High-Energy Scatterings in Infinite-Derivative Field Theory and Ghost-Free Gravity", arXiv:1603.03440. **Opened**: abstract only.
3. Biswas, Gerwick, Koivisto & Mazumdar 2012, arXiv:1110.5249. **Opened** for the proposal; not reread.
4. Modesto 2012, arXiv:1107.2403. **Opened** for the proposal (Eq. 41); not reread.
5. `proposals/entire-form-factor-gravity/proposal.md`; `proposals/form-factor-matter-loops/proposal.md` (commit 6d60a06); `proposals/form-factor-horizon-entropy/proposal.md` (commit db2ae9d). Disclosure: I wrote all three. The project checker was not run.
