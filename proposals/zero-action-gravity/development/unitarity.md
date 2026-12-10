# zero-action-gravity: partial-wave unitarity of matter scattering through the induced propagator

- framework: zero-action-gravity, revision 4
- requirements: 2 (no ghost) and 11 (defined at every order)
- author: codinhood, 5 December 2026

## Result

1. **Tree-level graviton exchange violates unitarity below the framework's cutoff, for every content.** The published bound for many species [1, Eqs. 5–6] is E² = 20/(G N) with N = N₂/3 in this repository's counting. Because G is itself induced by the species, that energy is a fixed fraction of 1/ℓ:

| Channel | 70 scalars | Higgs ξ = −2.15 |
|---|---|---|
| J = 2 (all species) | 0.50/ℓ = 5.0 × 10¹⁸ GeV | 0.46/ℓ = 5.5 × 10¹⁸ GeV |
| J = 0 (scalars, weight (1 − 6ξ)²) | 0.50/ℓ | 0.13/ℓ = 1.5 × 10¹⁸ GeV |

2. **The framework's own propagator restores it.** The induced propagator is the sum of the matter bubbles that [1, Eq. 9] sums. For the flavour-singlet two-particle state the partial wave is t_J = Im D_J / D_J*, which satisfies elastic unitarity Im t = |t|² identically. For timelike q from 0 to 1, |t₂| rises to 0.74 (0.80 for ξ) and |t₀| to 0.95; in the ξ content |t₀| reaches 0.999 at q = 0.02, the broad resonance of `development/de-sitter-scalar.md`.
3. **So the resummation is not optional.** Between 0.5/ℓ (0.13/ℓ in the ξ content's spin-0 channel) and 1/ℓ the framework is consistent only with D_J kept whole; an expansion in q ln q, or the leading 1/r³ term, is not usable there. Rule 2 does use the whole kernel, so nothing in the proposal is contradicted; the proposal should say so.
4. **The price is the one already known.** [1] notes that the resummed amplitude has poles on the physical sheet with acausal effects near (GN)^{−1/2}. Here that is the Euclidean zero of D₂ at q = 1.02 (1.004), just above the cutoff (`development/static-potential.md`, Result 3).

**No requirement row and no cell moves.** Row 2's "no ghost" is unchanged: no pole below 1/ℓ, one just above. Row 11 is unchanged: unitarity is shown at leading order in 1/N for one channel, not at the next order.

## Conventions

- q = Q²ℓ²; timelike momentum is q = −m + i0, m = sℓ². D₂ = 1 − 12q𝓛_C/(N₁ − g), D₀ = 1 + 36q𝓛_R/(N₁ − g); for small |q|, D_J = 1 ∓ a_J q ln(1/q) with a₂ = N₂/(10(N₁ − g)), a₀ = S/(2(N₁ − g)).
- 1/G = (N₁ − g)/(12πℓ²). N₂ = N_s + 3N_w + 12N_v with real scalars and Weyl fermions; S = Σ(1 − 6ξ)².
- [1] counts complex scalars, Weyl fermions and vectors: its N = (2/3)N_s + N_f + 4N_V, with "N_s = 2, N_f = 45, N_V = 12" for the Standard Model. So N = N₂/3.
- Unitarity for a partial wave: Im a_J ≥ |a_J|², hence |Re a_J| ≤ ½ [1, Eq. 4].

## Calculation

**Step 1: the tree amplitude is the kernel's imaginary part.** [1, Eq. 5]: the one non-zero eigenvalue of the J = 2 matrix is a₂⁽¹⁾ = −G E² N/40, for the state √(2/3) Σ s s̄ + Σ f f̄ + 2 Σ V V. With G = 12πℓ²/(N₁ − g) and N = N₂/3 its magnitude is N₂ π m/(10(N₁ − g)) = a₂πm. From 𝓛_C = −k_C(0) ln q + (entire), k_C(0) = N₂/120, the kernel at q = −m + i0 has Im D₂ = −a₂πm exactly, for all m. So a₂⁽¹⁾ = Im D₂, which is how [1] explains its N: the weighted count of the particles in the loop. Setting a₂πm = ½ gives m = 5(N₁ − g)/(πN₂): 0.255 and 0.216, E = 0.50/ℓ and 0.46/ℓ.

**Step 2: spin 0.** [1, Eq. 2] gives the s-channel amplitude for one complex scalar pair going to another as −(4/3)πG E²[d²₀₀ − (1 + 12a)² d⁰₀₀], with a the coefficient of R|φ|² (a = −1/12 conformal), so 1 + 12a is this repository's 1 − 6ξ. Projecting with a_J = (1/32π)∫d cos θ 𝒜 d^J gives −GE²/60 for J = 2, which is the scalar entry (2/3)(−GE²/40) of [1, Table II], and +GE²(1 + 12a)²/12 for J = 0. Summed over the singlet state the J = 0 eigenvalue is G E² S/24 = a₀πm, which is Im D₀, with k_R(0) = S/72. The projection is mine and is checked against its J = 2 entry. Setting it to ½: m = 0.249 and 0.0163, E = 0.50/ℓ and 0.13/ℓ. Fermions and vectors do not enter: their stress tensors are traceless.

**Step 3: the resummed partial wave.** [1, Eq. 9]: a₂ = a₂⁽¹⁾/(1 − Re a₂⁽²⁾/a₂⁽¹⁾ − i a₂⁽¹⁾), "at leading order in 1/N, unitarity is respected at arbitrary energies". In the framework's variables the denominator is D₂* and

$$t_J=\frac{\operatorname{Im}D_J}{D_J^{*}},\qquad \operatorname{Im}t_J=\frac{(\operatorname{Im}D_J)^2}{|D_J|^2}=|t_J|^2 .$$

Here Re D_J is not a bare logarithm with a free scale, as in [1, Eq. 10]: the proper-time cutoff fixes it. Values (check block):

| m = sℓ² | 0.01 | 0.05 | 0.1 | 0.25 | 0.5 | 1 |
|---|---|---|---|---|---|---|
| tree, J = 2, 70 scalars | 0.020 | 0.098 | 0.196 | 0.490 | 0.98 | 1.96 |
| \|t₂\|, 70 scalars | 0.019 | 0.086 | 0.157 | 0.324 | 0.514 | 0.740 |
| \|t₂\|, ξ | 0.022 | 0.100 | 0.182 | 0.368 | 0.574 | 0.803 |
| \|t₀\|, 70 scalars | 0.021 | 0.113 | 0.241 | 0.600 | 0.867 | 0.947 |
| tree, J = 0, ξ | 0.31 | 1.53 | 3.07 | 7.66 | 15.3 | 30.7 |
| \|t₀\|, ξ | 0.593 | 0.805 | 0.765 | 0.805 | 0.870 | 0.944 |

**Step 4: what this does not establish.**
- Other channels. Non-singlet states scatter at order 1/N of the singlet's amplitude and stay perturbative; t- and u-channel exchange was not examined.
- The metric's own loop adds to Im D at order 1/N; rule 2 does not define its cutoff.
- Inelastic channels beyond leading order, and the next order in 1/N (requirement 11).
- Causality: Result 4. Unitarity of the resummed amplitude says nothing about the pole just above the cutoff.

```check
from math import log, factorial, pi, sqrt
NT = 160
a = [(-1) ** n * factorial(n) / factorial(2 * n + 1) for n in range(NT + 3)]
v, v1, v2 = a[:NT], a[1:NT + 1], a[2:NT + 2]                 # v, (v-1)/x, 1/(6x) + (v-1)/x^2 as power series
def simpson(h, lo, hi, n):
    d = (hi - lo) / n
    return d / 3 * sum((1 if j in (0, n) else 4 if j % 2 else 2) * h(lo + j * d) for j in range(n + 1))
def content(Ns, Nw, Nv, xi, N):
    A = Ns - 2 * Nw + 2 * Nv; B = Ns * xi - Nw / 2 + Nv; U = Ns * xi * xi - Nw / 8 + Nv / 3; O = Nw / 12 - Nv / 3
    cf = ((Nv / 4, -(Nw / 2 - 2 * Nv) / 2, Ns / 2 - Nw + Nv), (A / 32 - B / 4 + U / 2, A / 8 - B / 2 - O / 2, -A / 8 + A / 3))
    ser = [[c[0] * v[n] + c[1] * v1[n] + c[2] * v2[n] for n in range(NT)] for c in cf]
    def big(i, x):
        V = sum(2 * factorial(2 * j) / factorial(j) / x ** (j + 1) for j in range(10))
        return cf[i][0] * V + cf[i][1] * (V - 1) / x + cf[i][2] * (1 / (6 * x) + (V - 1) / x ** 2)
    E = []
    for i in (0, 1):
        L1 = simpson(lambda x: sum(ser[i][n] * x ** n for n in range(NT)) / x, 1, 60, 6000)
        L1 += simpson(lambda u: big(i, 1 / u) / u, 1e-9, 1 / 60, 2000)
        E.append(L1 + sum(ser[i][n] / n for n in range(1, NT)))
    LL = lambda i, m: -ser[i][0] * complex(log(m), pi) + E[i] - sum(ser[i][n] * (-m) ** n / n for n in range(1, 70))
    return ser, (lambda m: 1 + 12 * m * LL(0, m) / N), (lambda m: 1 - 36 * m * LL(1, m) / N)     # D2, D0 at q = -m + i0
rows = {(74, 48, 12, 0.0, 58): ((0.019, 0.086, 0.157, 0.324, 0.514, 0.740), (0.021, 0.113, 0.241, 0.600, 0.867, 0.947), 0.505, 0.499),
        (4, 48, 12, -2.15, 39.6): ((0.022, 0.100, 0.182, 0.368, 0.574, 0.803), (0.593, 0.805, 0.765, 0.805, 0.870, 0.944), 0.465, 0.128)}
for args, (t2s, t0s, E2, E0) in rows.items():
    ser, D2, D0 = content(*args)
    Ns, Nw, Nv, xi, N = args
    N2 = Ns + 3 * Nw + 12 * Nv; S = Ns * (1 - 6 * xi) ** 2
    NHW = 2 / 3 * (Ns / 2) + Nw + 4 * Nv                      # [1]'s N: complex scalars, Weyl fermions, vectors
    assert abs(NHW - N2 / 3) < 1e-9
    G = 12 * pi / N                                           # in units of l^2
    a2, a0 = N2 / (10 * N), S / (2 * N)
    for j, m in enumerate((0.01, 0.05, 0.1, 0.25, 0.5, 1.0)):
        d2, d0 = D2(m), D0(m)
        assert abs(-d2.imag - G * m * NHW / 40) < 1e-9        # Im D2 is [1]'s Eq. 5
        assert abs(-d2.imag - a2 * pi * m) < 1e-9 and abs(d0.imag - a0 * pi * m) < 1e-9
        assert abs(d0.imag - G * m * S / 24) < 1e-9             # J = 0 projection of [1]'s Eq. 2, summed
        for d, want in ((d2, t2s[j]), (d0, t0s[j])):
            t = d.imag / d.conjugate()
            assert abs(t.imag - abs(t) ** 2) < 1e-12 and abs(t.real) <= 0.5 + 1e-12 and abs(abs(t) - want) < 1.5e-3
    assert abs(sqrt(20 / (G * NHW)) - E2) < 1e-3 and abs(sqrt(1 / (2 * pi * a2)) - E2) < 1e-3     # [1]'s Eq. 6 in units of 1/l
    assert abs(sqrt(1 / (2 * pi * a0)) - E0) < 1e-3
    if xi < 0:
        assert max(abs(D0(j / 400).imag / D0(j / 400)) for j in range(1, 41)) > 0.998
inv_l = lambda N: 1.220890e19 * sqrt(12 * pi / N)             # GeV
assert abs(0.505 * inv_l(58) / 5.0e18 - 1) < 0.01 and abs(0.465 * inv_l(39.6) / 5.5e18 - 1) < 0.01 and abs(0.128 * inv_l(39.6) / 1.5e18 - 1) < 0.02
assert abs(2 / 3 * 2 + 45 + 4 * 12 - 283 / 3) < 1e-9          # [1]'s Standard Model count
c2, c0 = -4 / 3 * pi, 4 / 3 * pi                              # coefficients of d^2 and (1+12a)^2 d^0 in Eq. 2, units G E^2
assert abs(c2 / (16 * pi * 5) + 1 / 60) < 1e-12 and abs(-1 / 60 + 2 / 3 / 40) < 1e-12 and abs(c0 / (16 * pi) - 1 / 12) < 1e-12
```

## What it changes

- **`proposal.md`**: under "The propagator", add that tree-level unitarity fails at 0.5/ℓ (0.13/ℓ for the ξ option's spin-0 channel) and that the framework's statements between there and 1/ℓ rely on the whole kernel; cite [1].
- **`development/kerr.md`, `ppn-gamma.md`, `static-potential.md`**: consistent. `static-potential.md` already shows the leading term overstating the correction below 10ℓ.
- **The ξ option** has a spin-0 channel that is strongly coupled from 0.13/ℓ: a point against it relative to the hidden-scalar option, not a kill.
- `requirements.md` rows 2 and 11, `scorecard/one-loop-gravity.md`, `scorecard/graviton-spin2.md`: unchanged.

## What was tried and not done

- Not done: the items of Step 4; the later literature on restoring unitarity by resummation (Aydemir, Anber and Donoghue 2012 [2]; not opened by the author, abstract since opened: review note 2).
- The project checker was not run by the author; the block runs in their own script.

## Review notes

1. (Coordinator, 5 December 2026.) Filed after opening [1] (ar5iv) independently: Eqs. 2, 4, 5, 6, 9 and 10, the Standard Model count (N_s = 2 complex, N_f = 45, N_V = 12) and the remark on acausal poles agree with the text above. Step 2's J = 0 eigenvalue is also in [1] in another form: its Eq. 7 gives the J = 0 scale for N_s complex scalars, E² = 6/(G N_s (1 + 12a)²), which is G E² S/24 = ½ with S counting real scalars. `static-potential.md` and `de-sitter-scalar.md` are accepted, not pending. The check block passes the project checker. The note for `proposal.md` goes to revision 5 (task 3193).
2. (Coordinator, 5 December 2026.) [2] opened (abstract, arXiv). It finds that for general relativity coupled to many matter fields "iteration of the vacuum polarization diagram restores unitarity", Step 3's mechanism, and argues that the onset of new physics is tied to inelasticity, not to tree-level unitarity violation. That supports Result 3's reading: the 0.5/ℓ scale is not by itself a scale of new physics, provided the resummed kernel is used.

## Sources

1. Han & Willenbrock 2005, "Scale of quantum gravity", arXiv:hep-ph/0404182. **Opened** (ar5iv): Eqs. 1–2 and the text on the J = 0 term, Table II and its caption, Eqs. 4–6, 8–10 and the text between them, the Standard Model count, the summary paragraph.
2. Aydemir, Anber & Donoghue 2012, "Self-healing of unitarity in effective field theories and the onset of new physics", arXiv:1203.5153. **Abstract opened** by the coordinator.
3. `proposals/zero-action-gravity/proposal.md` (revision 4), `kernel_poles.py` (read; re-implemented as power series), `development/kernel-poles-g16.md`, `development/static-potential.md` and `development/de-sitter-scalar.md` (both accepted), `requirements.md`. Disclosure: the author wrote the proposal and the development files named.
