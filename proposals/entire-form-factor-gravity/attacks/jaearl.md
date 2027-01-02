# Attack on `entire-form-factor-gravity`: kill condition 1: the poles are there for the whole class; whether they are states is open; "no prescription" does not survive

Attacker: jaearl (not the author). How fatal: **needs a change.** Outcome needs-change, route inconsistency.

**Verdict on kill condition 1: the first half fires, the second is open.** With the proposal's own content (local, minimally coupled Standard Model fields) the dressed spin-2 propagator has infinitely many complex poles for both form factors it uses. No opened source decides whether they are states. Either way the framework needs a rule for them: "no new pole and no prescription" is lost at one loop.

## What the proposal says

> "The form factor is not changed by loops in a way that adds poles. **Disputed**" (assumption 2)

> "If those are states, the framework's reason to exist is gone." (kill condition 1)

## 1. What Shapiro shows (opened in full)

[1, Sec. 2]: the tree-level theory is ghost-free by "an absolutely precise tuning", because "already the equation exp z = A ≠ 0 has infinitely many complex solutions, the same is true for e^z = A z² log z". [1, Sec. 4]:

- matter loops give the Weyl-squared term with "the same sign independent on whether we take scalar, fermion, massless or massive vector", so "the expression … gains p⁴ log p² contribution due to the matter fields loops and this is certainly sufficient to have infinitely many ghost-like excitations";
- even in a finite theory, massive matter leaves "sub-logarithmic contributions" that "can not be canceled by the QG part", and "Starting from the second loop" higher powers of the logarithm;
- for pure gravity the same is expected, but "explicit results … are not available".

An argument, not a theorem, for the exponential only. On the poles' nature [1, Sec. 2]: "We postpone the discussion".

## 2. Is it the class or the choice of H? (target 1)

**Argued.** Model the loop term as the proposal's companion note does: inverse spin-2 propagator ∝ k²[e^{H(z)} + εz], z = k²/M², ε = 2F M²/M̄², F the Weyl-squared coefficient. e^{H} is entire, transcendental and has no zero. By Picard's theorem with a polynomial in place of the constant (Borel), e^{H(z)} + εz then has infinitely many zeros for every ε ≠ 0. So poles follow from "H entire, not constant", not from the choice. The logarithm in F is not covered by that theorem.

**Derived** (check block), F = 1, M = 0.013 eV (ε = 5.7 × 10⁻⁵⁹):

| form factor | first poles, k²/M² | \|k²\|^{1/2}/M |
|---|---|---|
| exponential | −129.25, −129.25 ± 6.23i, −129.25 ± 12.47i | 11.37, 11.38, 11.39 |
| Modesto, γ = 3 | 1.281 + 0.400i, 1.364 + 0.371i, 1.425 + 0.360i | 1.16, 1.19, 1.21 |

- Exponential: the real pole of `form-factor-matter-loops` (10.5 to 11.5 M) is the n = 0 member of a tower spaced by 2πi in k²/M², where the tree term has fallen by e^{−129}.
- Modesto: no real pole, as that note says, but complex poles at |k²| ≈ 1.3 M², because e^{H} is doubly exponential off the real axis. The position hardly depends on ε (1.342 here, 1.322 for ε = 10⁻¹⁰): they do not go away as M/M̄ → 0.

## 3. States or not? (target 2)

Not decided by what I opened. The published treatment is a prescription: Modesto & Shapiro [3, abstract] build models where "all the unphysical massive states have complex poles" and appeal to "Lee-Wick quantization", under which "the theory can be formulated as unitary". That prescription is disputed: Kubo & Kugo 2023 (arXiv:2308.09006, abstract) find that complex ghosts are created and unitarity fails above an energy threshold. (Added from source check 3911.) That is the kind of rule `quadratic-gravity-fakeon` declares. The other way out is finiteness [4, abstract], which needs added operators; [1] argues it fails with massive matter and beyond one loop.

## 4. Does the unitarity proof cover it? (target 3)

[2] is opened at its abstract only: unitarity "to all perturbative orders in the loop expansion", for a scalar theory, "exported" to gravity. **Argued:** at any fixed order every internal line is the tree propagator; the poles above appear only when the self-energy is summed. At a pole the loop term equals the tree term, so the proof neither covers nor excludes them. (Added 31 December 2026, source check 3913: the body assumes propagators with no poles beyond the physical ones [2, Sec. I], so it does not reach the poles of the summed propagator.)

## Changes needed

1. Title and Step 2: drop "no new pole and no prescription"; say "at tree level".
2. Assumption 2: state that poles appear with local matter, and declare a rule (Lee–Wick or purely virtual) or the finiteness route with its cost.
3. Requirement row 2 and the comparison with `quadratic-gravity-fakeon`: drop the advantage claimed.

## What was tried

- A form factor in the class with no dressed poles: none exists for a polynomial correction.
- Not done: the logarithm's effect; residues; pure-gravity loops; [2] and [4] beyond abstracts; replies to [1] other than [3].

```check
import mpmath as mp
mp.mp.dps = 30
eps = 2 * (mp.mpf('0.013') / mp.mpf('2.435e27')) ** 2
assert abs(eps / mp.mpf('5.7e-59') - 1) < 0.01
for n, zr, zi in ((0, -129.25, 0.0), (1, -129.25, 6.235), (2, -129.25, 12.470)):      # e^z + eps z = 0
    z = mp.mpc(zr, zi)
    for _ in range(100): z = mp.log(eps) + mp.log(-z) + 2j * mp.pi * n
    assert abs(z - mp.mpc(zr, zi)) < 0.01 and abs(mp.exp(z) / (eps * z) + 1) < 1e-20
    assert abs(mp.sqrt(abs(z)) - (11.37, 11.38, 11.39)[n]) < 0.006
H = lambda z: (mp.euler + mp.log(z ** 8) + mp.e1(z ** 8)) / 2                           # Modesto, gamma = 3
def pole(e, z0):
    n = round(float(mp.im(H(z0) - mp.log(-e * z0)) / (2 * mp.pi)))
    z = mp.findroot(lambda x: H(x) - mp.log(-e * x) - 2j * mp.pi * n, z0, tol=1e-20)
    assert abs(mp.exp(H(z)) / (e * z) + 1) < 1e-15
    return z
for z0, m in ((mp.mpc(1.281, 0.400), 1.16), (mp.mpc(1.364, 0.371), 1.19), (mp.mpc(1.425, 0.360), 1.21)):
    z = pole(eps, z0)
    assert abs(z - z0) < 2e-3 and abs(mp.sqrt(abs(z)) - m) < 0.006
assert abs(abs(pole(eps, mp.mpc(1.281, 0.400))) - 1.342) < 1e-3
assert abs(abs(pole(mp.mpf('1e-10'), mp.mpc(1.2686, 0.3715))) - 1.322) < 1e-3
for x in (-3, -1, 0.5, 2): assert mp.exp(H(mp.mpf(x))) > 0.99                           # no zero on the real axis
```

## Sources

1. Shapiro 2015, arXiv:1502.00106. **Opened** (TeX source), in full.
2. Briscese & Modesto 2018, arXiv:1803.08827. **Abstract only** for this attack; Secs. I, V, VI by source check 3913.
3. Modesto & Shapiro 2015, arXiv:1512.07600. **Abstract only.**
4. Modesto & Rachwał 2015, arXiv:1503.00261. **Abstract only.**
5. In this repository: the proposal; the note `form-factor-matter-loops` as summarised in its submission (pending, not on main).
