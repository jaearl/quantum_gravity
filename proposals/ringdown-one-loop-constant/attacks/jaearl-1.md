# Attack 1 on ringdown-one-loop-constant: prior work, and whether the background stays put

- attacker: jaearl (not the note's author), 6 December 2026, task 3353
- verdict: **weakened (needs a stated change)**. No published κ found; step 2 holds; step 1 claims more than its source shows.

## 1. Has κ been published? Not found

Opened, beyond the note's list:

- Calmet & Kuipers [2]: the Schwarzschild metric is corrected at third order in curvature by the local term $c_6 G_N\,\mathrm{Riem}^3$ with $c_6$ dimensionless [2, Eqs. 11, 14, 15]; the paper computes "a subset" of the third-order terms (abstract) and no non-local ones.
- Dubinsky [3]: quasinormal modes of that metric for scalar, electromagnetic and Dirac test fields [3, Eqs. 13, 14]. Local term, free coefficient, no gravitational modes.
- Rahaman [4] (the note's arXiv:2511.11726): a fractional Laplacian $(-\Delta)^s$, $0<s<1$, added to a scalar master equation (abstract). Not the one-loop action.

Kill condition 1 does not fire on what three searches found.

## 2. Step 2 holds

[1, Eq. 4] removes $\mathrm{Riem}^2$ from the local action ($\bar c_1 = c_1 - c_3$, $\bar c_2 = c_2 + 4c_3$), and every term of [1, Eq. 6] carries $R$ or $R_{\mu\nu}$. Linearised on a Ricci-flat background each term is linear in $\delta R_{\mu\nu}$ or quadratic in the background Ricci tensor, so a perturbation with $\delta R_{\mu\nu}=0$ is untouched for any $c_1, c_2, c_3$, and $\ln\mu$ drops out with them. Kill condition 5 does not fire.

## 3. Step 1 does not hold at the order the note works at

The note: "Schwarzschild stays an exact solution [1, Sec. 3, Eqs. 6, 12]. The modes are perturbations of the same metric as in general relativity."

[1] shows less, by its own account:

1. The variation of the logarithm itself is dropped. It contributes "terms cubic in curvatures", and the footnote adds that these "are of the same order in derivatives as the ones considered here" [1, Sec. 2, footnote 5].
2. The surviving term, $\mathrm{Riem}\times\int L\,\mathrm{Riem}$ [1, Eq. 14], is shown to vanish only with the flat-space kernel: $L = L^{\rm flat} + \mathcal{O}(\partial g)$ [1, Eq. 16]. The $\mathcal{O}(\partial g)$ part is not evaluated.
3. Where the local $c_6$ term is shown to move the metric, the footnote says "there are several local as well as non-local operators at cubic order that would contribute similarly" [1, footnote 8]. The non-local Gauss–Bonnet identity that removes $\gamma$ holds only up to $\mathcal{O}(R^3)$ and boundary terms [2, Eq. 4].

So [1] proves no correction at quadratic order in curvature. The note's step 3 places κ at "second order in curvature in the equation, the same order as the non-local terms cubic in curvature in the action". At that order the background equation reads

$$G^{L}_{\mu\nu}[g^{q}] \sim G\,\frac{N_2^L}{120\pi}\,\mathrm{Riem}\cdot\mathcal{F}\,\mathrm{Riem} ,$$

with $\mathcal{F}$ a non-local operator of order one, and nothing in [1] makes the right side vanish on Schwarzschild. Its size at the horizon is $N_2^L (l_P/GM)^2/(120\pi)$: the note's own unit. (An estimate by power counting; I did not compute the right side.)

Consequences:

- **The zeroth-order metric is not Schwarzschild at this order.** A static shift $g^q$ changes the Regge–Wheeler potential, and δω gets a contribution of the same order as the commutator and form-factor terms of step 3.
- **The route (a)–(c) omits it.** It needs a step (a′): solve for $g^q$ from the same non-local terms.
- **M must be defined.** If $g^q$ falls faster than $1/r$, the mass at infinity is unchanged, but the horizon radius is not [2, after Eq. 15 for the local case]. κ is a number only once M is named.
- **Kill condition 3 changes.** The cancellation must include the background's share.

Parameter-freeness may well survive: the operators that shift the background have the same fixed coefficients. Hence weakened, not broken.

## 4. Step 4 holds, with one unmeasured input

At $r = 2GM$ the local term gives $5\pi c_6 (l_P/GM)^4$ [2, Eq. 14] in either normalisation (the 9π that [1, Eq. 26] would give is superseded): one order later, as claimed, for a Planckian coefficient. But $N_2^L$ counts fields lighter than $1/GM$, which is $2\times10^{-12}$ eV for 65 solar masses. Whether the lightest neutrino is below that is not known, so the matter count is 12 or 15. The note should say so.

```check
from math import pi
lP, GM = 1.616255e-35, 1476.625 * 65
x = (lP / GM) ** 2
assert abs(640 * pi / 2**7 - 5 * pi) < 1e-12        # [2, Eq. 14] at r = 2GM: 640 pi c6 G^5 M^3 / r^7
assert abs(576 * pi / 2**6 - 9 * pi) < 1e-12        # [1, Eq. 26] at r = 2GM: 576 pi c6 G^3 M^2 / r^6
assert x < 1e-78 and 5 * pi * x**2 / (x / (120 * pi)) < 1e-73   # local term against the note's unit, c6 = 1
unit = x / (120 * pi)
assert abs(unit / 7.52e-83 - 1) < 5e-3              # the note's unit; the background source has this size per unit N2L
hbarc = 1.973270e-7                                 # eV m
assert abs(hbarc / GM / 2.06e-12 - 1) < 0.01        # 1/GM in eV
assert (12 + 3) / 12 == 1.25                        # one massless two-component fermion added to the photon
```

## Tried, did not break it

- The retarded kernel on a quasinormal mode: $\int d\tau\, e^{i\omega\tau}/\tau$ diverges for Im ω < 0, but the continuation from the upper half-plane, $\ln(-i\omega)$, is single-valued away from the negative imaginary axis, where the 220 mode is not. No obstruction.
- A two-loop $\mathrm{Riem}^3\ln\Box$ term: order $(l_P/GM)^4$, does not compete.
- Gauge and state dependence: left to task 3354.

## Sources

1. Calmet & El-Menoufi 2017, arXiv:1704.00261. **Opened** (text): Secs. 1–3, 7; Eqs. 2–8, 10–16, 21–26; footnotes 5, 6, 8.
2. Calmet & Kuipers 2021, arXiv:2108.06824. **Opened** (text): abstract; Eqs. 2–4, 7, 11–15.
3. Dubinsky 2024, arXiv:2405.13552. **Opened**: abstract, Eqs. 1–4, 13, 14.
4. Rahaman 2025, arXiv:2511.11726. Abstract only.
