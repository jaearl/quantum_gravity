# zero-action-gravity x bh-entropy

- verdict: consistent
- framework: zero-action-gravity, revision 4

## Basis
`proposals/zero-action-gravity/proposal.md` ("What it has been checked against") says "from sources, induced A/4G is entanglement entropy [4, 5] up to contact terms [6–8]. Bulk entanglement alone gives 2.52 times A/4G; equality needs the contact terms and the metric's share with their signs". All five sources are marked "Abstract opened", and no file in the repository derives an entropy. Under `project/framework-cell.md` a partial needs a derivation in the repository, so this scores as **consistent**: the framework has the ingredients (one cutoff ℓ sets both 1/G and the fields' entropy across a horizon), and no attack (`attacks/codinhood-1.md` to `-7.md`) reports a conflict with A/4G. None of the seven attacks addresses entropy.

## What the test asks
`constraints/bh-entropy.md`: ¼ derived, with no free parameter chosen to give it, for non-extremal four-dimensional black holes, by a count or a method that does not assume the first law. Proportional to area with the coefficient fixed by hand is only partial.

## Calculation
Not a derivation that supports a higher verdict: the cone coefficient below is quoted from memory (Solodukhin's review, arXiv:1104.3712, **not opened**).

For one minimal scalar, the heat-kernel trace on a flat cone of angle β has the conical term (A/(4πs)) (1/12)(2π/β − β/2π). With ln Z = ½ ∫ ds/s Tr K over s ≥ ℓ² (the proposal's rule 2) and S = (1 − β ∂_β) ln Z at β = 2π:

$$S = \frac{A}{48\pi \ell^2}, \qquad \frac{A}{4G} = \frac{A}{4}\cdot\frac{N_1 - g}{12\pi \ell^2} = (N_1 - g)\,\frac{A}{48\pi\ell^2}.$$

So each minimal scalar's entropy equals its own share of A/4G, and ℓ cancels. What is left over is the metric's share: if every species contributed in proportion to its weight in N₁, the matter entropy would be N₁ A/(48πℓ²), above A/4G by the factor N₁/(N₁ − g).

```check
from fractions import Fraction as F
f  = lambda b: F(2) / b - b / F(2)          # (2 pi / beta - beta / 2 pi), beta in units of pi
df = lambda b: -F(2) / b**2 - F(1, 2)       # its derivative
assert f(F(2)) == 0 and f(F(2)) - 2 * df(F(2)) == 2      # (1 - beta d/d beta) at beta = 2 pi
S_coeff = F(1, 2) * F(1, 12) * 2 * F(1, 4)  # of A / (pi l^2): 1/2 * 1/12 * 2 * 1/(4 pi) * int ds/s^2
G_coeff = F(1, 4) * F(1, 12)                # A/4G per unit of N1, of A / (pi l^2)
assert S_coeff == G_coeff == F(1, 48)
N1, g = 4 + 48 - 4 * 12 + 70, 16            # SM+3nu plus 70 minimal scalars; g from attack 5
assert N1 == 74 and abs(N1 / (N1 - g) - 1.276) < 1e-3    # excess if the metric adds nothing
```

## Does it get past the published stopping point
`synthesis/bh-entropy.md` finds that counts for a general hole fix the coefficient by hand, and parameter-free ¼ comes without a count. Here the coefficient is not chosen (ℓ cancels), and the entropy is a statistical one. That would pass point 1 if derived. It is not yet: gauge vectors enter N₁ with −4 and an entanglement entropy cannot be negative (the contact terms of the proposal's [6, 8]); non-minimal ξ likewise; and the metric's −g has no entropy assigned. The synthesis also asks which surface carries the entropy and for the logarithmic coefficient: neither is in the repository.

## What would change the verdict
- **Up to partial:** a development file deriving the horizon entanglement entropy of scalars, Weyl fermions and vectors with the proper-time cutoff, contact terms included, on Rindler or Schwarzschild, compared with A N₁/(48πℓ²).
- **Up to reproduces:** the same with the metric loop's contribution shown equal to −g A/(48πℓ²), for g as computed in attack 5 and the accepted result of task 2840.
- **Down to in-tension:** that calculation leaving the sum different from A/4G at order g/N₁ (a factor 1.28 for 70 hidden scalars).

## Sources
- `proposals/zero-action-gravity/proposal.md` (revision 4)
- `proposals/zero-action-gravity/attacks/codinhood-1.md` to `codinhood-7.md` (1–4: headers only; 5–7 in full)
- `constraints/bh-entropy.md`, `synthesis/bh-entropy.md`, `project/framework-cell.md`
- No paper opened. Disclosure: I wrote the seven attacks.
