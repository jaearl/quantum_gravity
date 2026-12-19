# Attack 2 on proper-time-all-orders: the rule is not defined where the spin-2 kernel is negative; unitarity; requirement 11

- attacker: jaearl (not the note's author), 6 December 2026, task 3371
- verdict: **weakened (needs a stated change)**. For the framework's hidden-scalar contents and the threshold Higgs option the rule's own graviton line diverges, so "every diagram at every order converges" fails there. For a content with $D_2 > 0$ everywhere (the large-$N$ Higgs content) the bound stands.

## 1. The metric line is not damped: it diverges

The note: "Every internal line is $G_\ell = \int_{\ell^2}^\infty ds\, e^{-s\Delta}$ ... for the metric fluctuation, the second variation of the leading-order induced action", and "Each line is damped (derived) ... for a massless field".

Step 1 is derived for $\Delta = k^2$ only. For the spin-2 part of the metric, $\Delta = k^2 D_2(k^2\ell^2)$ up to a positive constant (`development/kernel-poles-g16.md`, Step 1). The integral over $s$ converges only where $D_2 > 0$. By the framework's accepted files:

- `smooth-cutoff.md`, Result 1: $D_2(q\to\infty) = 1 - (N_s + N_w - 4N_v)/(N_1 - g)$, which is $-0.276$ for 70 hidden scalars, "for every weight".
- `kernel-poles-g16.md`, Result 3: "Every content has a spin-2 zero just above the cutoff".

So for the hidden-scalar contents $D_2 < 0$ at every Euclidean $k^2 > q_0/\ell^2$ ($q_0 = 1.02$ for 70 scalars; I recomputed $D_2$ from that file's kernels: negative from 1.02 to 59, the end of my scan, tending to $-0.28$). There $e^{-s\Delta}$ grows with $s$ and $G_\ell = \infty$. For $\xi = -2.15$ the same holds for $1.004 < q < 7.06$. This is not an ultraviolet divergence a cut at small $s$ can remove: it comes from large $s$.

If the line is instead defined by its continuation, $e^{-\ell^2\Delta}/\Delta$, it grows as $e^{+0.28\,\ell^2k^2}$, and a loop of $n$ metric lines against $m$ matter lines converges only if $m > 0.28\,n$: step 2's "positive-definite quadratic form" is lost, and a diagram of metric lines alone diverges.

**Change needed:** state the rule only for contents with $D_2 > 0$ on the whole Euclidean axis, or define the metric line some other way. Kill condition 4 (the 70-scalar expansion) is moot: for that content the rule does not exist. The assumption's phrase "covariant second-order operator" also does not describe the metric's $\Delta$, which is non-local.

## 2. Unitarity: what is established, and what carries over

- **Matter lines in flat space: established.** $e^{-\ell^2k^2}$ per line is $e^{-\ell^2k^2/2}$ per leg at each vertex with ordinary propagators (my observation). That is the class for which Cutkosky rules are proved to all orders, with loop energies on contours ending at $\pm i\infty$ [1, abstract], and for which amplitudes computed at imaginary energies and continued are unitary [2, abstract]. The form factors must be "analytic and do not have poles at finite momenta" [2, Sec. I]. I checked one loop: the bubble's imaginary part is $1/(16\pi)$ at every timelike $p^2$, the uncut value (block, item 4).
- **It does not carry to the metric line.** $1/\Delta$ has the zeros of $D_2$ as poles and a logarithmic cut, so the condition quoted from [2] fails for it.
- **Gravity needs the symmetry.** [2] extends to gravity only "by means of ... diffeomorphism invariance, and Ward identities" (abstract). In a covariant action "exponential suppressions in propagators inevitably give rise to exponential enhancements in the vertex factors" [3, Sec. 1], and then the one-loop two-point function "is still divergent" [3, abstract]. The note damps lines and leaves vertices alone, which no covariant action gives: its finiteness and its kill condition 1 are the same question (task 3370).
- **Causality:** theories of this class show "microscopic acausality" [4, abstract]. The note does not say so.
- **Step 2 at non-zero Lorentzian momentum:** the real part of the bubble grows as $e^{\ell^2 s}$ (block, item 4). Finite, but perturbation theory ends just above $1/\ell$.

## 3. Requirement 11

`synthesis/requirements.md`, 11, merges "removal of the cutoff"; `synthesis/two-loop-divergence.md` asks a cutoff theory to "show a continuum limit exists with physics held fixed". The note "does not ask for a continuum limit". Finite-with-a-fixed-shape meets the first clause of 11 only by choosing a function: `smooth-cutoff.md`, Result 5, has the content condition move from 70 to 51 scalars with the weight. "Partly" should read: finite for contents with $D_2 > 0$; cutoff not removed; the shape is an input that is a function.

```check
from math import pi, exp, log
# 1. Sign of the spin-2 kernel far above the cutoff: D2 -> 1 - (Ns + Nw - 4 Nv)/(N1 - g)  (smooth-cutoff.md, Result 1)
def D2inf(Ns, Nw, Nv, xi_s, n_xi, g=16):
    N1 = (Ns - n_xi) + n_xi * (1 - 6 * xi_s) + Nw - 4 * Nv
    return 1 - (Ns + Nw - 4 * Nv) / (N1 - g)
assert abs(D2inf(74, 48, 12, 0.0, 0) + 0.276) < 1e-3          # 70 hidden scalars: negative
assert D2inf(114, 48, 12, 0.0, 0) < 0                          # 110 hidden scalars: negative
assert abs(D2inf(4, 48, 12, -2.15, 4) - 0.90) < 0.01           # Higgs option: positive at infinity
# 2. A line with D < 0: the proper-time integral from l^2 to S of exp(-s k^2 D) grows without limit in S
k2, D = 4.0, -0.276
line = lambda S: (exp(-k2 * D) - exp(-S * k2 * D)) / (k2 * D)
assert line(10) > 1e4 and line(20) > 1e8 * 1.0 and line(20) / line(10) > 1e4
# 3. One-loop bubble of two cut massless lines at Euclidean p^2 (l = 1):
#    I = (1/16 pi^2) int ds1 ds2 exp(-p^2 s1 s2/(s1+s2))/(s1+s2)^2 = (1/8 pi^2) int_{1/2}^1 E1(p^2 x) dx
def E1(z, n=4000, T=40.0):                                     # int_z^inf exp(-t)/t dt, substitution t = z e^u
    U = log(T / z + 1.0); h = U / n
    return sum(exp(-z * exp((i + 0.5) * h)) for i in range(n)) * h
def I_closed(p2, n=200):
    h = 0.5 / n
    return sum(E1(p2 * (0.5 + (i + 0.5) * h), 400) for i in range(n)) * h / (8 * pi ** 2)
def I_direct(p2, n=500):                                       # s = 1/u on a midpoint grid
    h = 1.0 / n; tot = 0.0
    for i in range(n):
        s1 = 1 / ((i + 0.5) * h)
        for j in range(n):
            s2 = 1 / ((j + 0.5) * h)
            tot += exp(-p2 * s1 * s2 / (s1 + s2)) / (s1 + s2) ** 2 * s1 * s1 * s2 * s2
    return tot * h * h / (16 * pi ** 2)
assert abs(I_closed(1.0) / I_direct(1.0) - 1) < 5e-3
# 4. Timelike p^2 = -z: E1(-z -+ i0) = -Ei(z) +- i pi, so |Im I| = (1/8 pi^2)(pi)(1/2) = 1/(16 pi) for every z,
#    while |Re I| = (1/8 pi^2) int_{1/2}^1 Ei(z x) dx grows like exp(z)/z^2
assert abs((1 / (8 * pi ** 2)) * pi * 0.5 - 1 / (16 * pi)) < 1e-15
def Ei(z, n=20000):                                            # principal value, z > 0: gamma + ln z + int_0^z (e^t - 1)/t dt
    h = z / n
    return 0.5772156649 + log(z) + sum((exp((i + 0.5) * h) - 1) / ((i + 0.5) * h) for i in range(n)) * h
ReI = lambda z, n=50: sum(Ei(z * (0.5 + (i + 0.5) * 0.5 / n), 2000) for i in range(n)) * (0.5 / n) / (8 * pi ** 2)
assert abs(Ei(1.0) - 1.8951) < 1e-3
assert ReI(20) / ReI(10) > 1e3 and ReI(20) > 1e3               # against 1/(16 pi) = 0.02 for the imaginary part
```

## Tried, did not break it

- The one-loop formula of step 2: reproduced by the note's block.
- Optical theorem at one loop for matter: holds (item 4).
- Not done: complex zeros of $D_2$ for the large-$N$ content; the spin-0 line (the Euclidean sign of the conformal mode, from memory, may raise the same problem; not checked against the framework's unimodular rule).

## Sources

1. Pius & Sen 2016, "Cutkosky rules for superstring field theory", arXiv:1604.01783. Abstract only.
2. Briscese & Modesto 2018, arXiv:1803.08827. **Opened**: abstract, Sec. I.
3. Talaganis, Biswas & Mazumdar 2014, arXiv:1412.3467. **Opened**: abstract, Sec. 1.
4. Carone 2016, "Unitarity and microscopic acausality in a nonlocal theory", arXiv:1605.02030. Abstract and introduction.
5. `proposals/zero-action-gravity/development/kernel-poles-g16.md`, `smooth-cutoff.md`; `synthesis/requirements.md`, `synthesis/two-loop-divergence.md`.
