# Every loop cut in proper time: a rule that is finite at every order, and where it could fail

- id: proper-time-all-orders
- kind: note
- status: speculative
- task: 3342 (opening, requirement 11)

## The idea
`zero-action-gravity` is defined at one order: matter loops are cut in proper time at s ≥ ℓ², and the proposal says the rule beyond that is "not given". The smallest extension is to cut every line the same way: each propagator, of matter and of the induced metric field alike, is the heat kernel of its covariant operator on the background, integrated over s from ℓ² up. Then every diagram at every order of the 1/N expansion converges, by a bound shown below, and the inputs are ℓ and the couplings of the matter action. Nothing new is added at any order. The note states the rule, shows the finiteness, gives the size of the expansion parameter for the framework's contents, and lists what the rule does not guarantee: finiteness was never the hard part, consistency is.

## Assumptions
1. Rules 1 to 3 of `proposals/zero-action-gravity/proposal.md`. **Assumed.**
2. **The rule.** Expand in 1/N about a background metric. Every internal line is G_ℓ = ∫_{ℓ²}^∞ ds e^{−sΔ}, with Δ the covariant second-order operator of that field on the background (for the metric fluctuation, the second variation of the leading-order induced action). Vertices are those of the matter action and of the induced action. **Assumed**; at one loop it is rule 2 (½ Tr ln Δ = −½∫ds/s Tr e^{−sΔ}).
3. The sharp cut is the regulator. A smooth one (`development/smooth-cutoff.md`) is a function, not a number; the count of inputs below holds only with the shape fixed. **Assumed.**

## Mathematical structure
1. **Each line is damped (derived).** In flat space G_ℓ(k) = e^{−ℓ²k²}/k² for a massless field: the usual propagator times a Gaussian.
2. **Every diagram converges in the ultraviolet (derived).** A diagram with L loops has an integrand bounded by a polynomial in the loop momenta (the vertices) times exp(−ℓ² Σ_lines k_i²). Each loop momentum runs through at least one line, so Σ_lines k_i² is a positive-definite quadratic form in the loop momenta at zero external momentum, and a Gaussian times a polynomial is integrable. One loop with a vertex factor (k²)ⁿ:

$$\int\frac{d^4k}{(2\pi)^4}\,(k^2)^n\Big(\frac{e^{-\ell^2k^2}}{k^2}\Big)^2=\frac{\Gamma(n)}{16\pi^2\,(2\ell^2)^n},\quad n\ge 1,$$

finite for every n, where the uncut integral diverges as Λ^{2n}. Non-polynomial vertices from the non-local induced action grow at most as powers and logarithms of momentum, so the bound stands (argued, from the kernels of `development/kernel-poles-g16.md`).
3. **Background covariance is kept (derived).** Each G_ℓ is built from a covariant operator and each vertex from a covariant action, so the result is a covariant functional of the background at every order. This is what `development/ward-identity.md` verified at one loop.
4. **Inputs (counted).** ℓ, and the masses and couplings of the matter action; no counterterm, because nothing diverges. Newton's constant stays an output, with corrections at each order.
5. **Size of the next order (estimated).** A metric loop costs G/ℓ² = 12π/(N₁ − g) times a number of order 1/(16π²) times the multiplicity of the fields it couples to; relative to the leading 1/G the natural parameter is 12π/(N₁ − g). For the 70-scalar content that is 0.65: the expansion is not obviously convergent. For the Higgs-coupling content of the note `higgs-coupling-content` (N₁ − g = 10⁵ to 2 × 10⁶) it is 4 × 10⁻⁴ to 2 × 10⁻⁵: there the next order is a small correction.

```check
from math import pi, gamma, exp
def I(n, ell=1.0, N=200000, K=12.0):            # radial integral: d^4k = 2 pi^2 k^3 dk
    h = K / N; s = 0.0
    for i in range(1, N):
        k = i * h
        s += k ** 3 * (k * k) ** n * (exp(-ell ** 2 * k * k) / (k * k)) ** 2
    return 2 * pi ** 2 * s * h / (2 * pi) ** 4
for n in (1, 2, 3, 5):
    assert abs(I(n) / (gamma(n) / (16 * pi ** 2 * 2 ** n)) - 1) < 1e-3
assert abs(I(2, ell=0.5) / (gamma(2) / (16 * pi ** 2 * (2 * 0.25) ** 2)) - 1) < 1e-3   # scales as 1/l^(2n)
assert abs(12 * pi / 58 - 0.65) < 0.005
assert 3.5e-4 < 12 * pi / 1.07e5 < 3.6e-4 and 2.2e-5 < 12 * pi / 1.66e6 < 2.3e-5
# two-loop bound: the exponent sum over the three lines of a sunset, k1^2 + k2^2 + (k1+k2)^2, is positive definite
a, b, c = 2.0, 1.0, 2.0                          # quadratic form [[2,1],[1,2]]
assert a > 0 and a * c - b * b > 0
```

## What it has been checked against
- The one-loop identity and the bound, in the block above.
- Board post 2373 (jaearl) reports two-loop sunset coefficients computed with every propagator cut this way, and notes that their sign depends on the interaction; I have not checked them. It is a first sign that results under this rule are sensitive to s near ℓ².
- Not checked: any two-loop quantity of my own; the Ward identity beyond one loop; unitarity.

## Requirements it meets
Requirement 11, as stated: finite at every order with finitely many inputs (ℓ and the matter couplings), **if** the rule is consistent. That condition is not shown, so I claim "partly". Requirement 6 (invariance shown, not assumed) is touched: background covariance is kept, the symmetry of the fluctuating field is not shown.

## How it differs from existing approaches
It is a cutoff theory that does not ask for a continuum limit, unlike asymptotic safety, and it adds no terms to the action, unlike higher-derivative or exponential-form-factor gravity, which a Gaussian-damped propagator resembles (from memory; no paper opened). The rule is the obvious one; the note's content is the count of inputs, the expansion parameter for the two contents, and the list below.

## What it predicts
Nothing new at leading order. At the next order: corrections to the content condition of relative size 12π/(N₁ − g), so the 70-scalar threshold is uncertain by order one, while the Higgs-coupling content is stable.

## What would kill it
1. **The symmetry of the fluctuations.** Cutting each line breaks the Ward identities of the quantum field beyond one loop in gauge theories generally (from memory). If the two-loop self-energy of the induced graviton is not transverse, the rule is inconsistent.
2. **Unitarity.** The sharp cut gives the kernels a zero just above the cutoff (`development/kernel-poles-g16.md`); a smooth cut moves it (`smooth-cutoff.md`) at the price of a function's worth of inputs.
3. **Dependence on the split** into background and fluctuation, or on the choice of Δ, at two loops.
4. An expansion parameter of 0.65 that does not converge for the hidden-scalar content.

## Sources
`proposals/zero-action-gravity/proposal.md`, `development/ward-identity.md`, `development/kernel-poles-g16.md`, `development/smooth-cutoff.md`, and the note `higgs-coupling-content` (submission 848, pending). Disclosure: I wrote all of them. No paper opened: the steps marked derived are shown above; statements from memory are marked. The project checker was not run; the block runs in my own script.
