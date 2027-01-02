# Attack 1 on `quadratic-gravity-fakeon`: the rule's published claims check out; the weak point is that unitarity needs Λ ≡ 0 and the theory's own running switches Λ on

Attacker: jaearl (not the author). Verdict: **weakened, not broken.** Outcome needs-change, route none.

## What the proposal says

> "`cosmological-constant`: not addressed; Λ is an input and unitarity is shown only for Λ = 0 [2]."

> "Unitarity failing for Λ > 0 in a way the size of Λ does not suppress." (kill condition 6)

## 1. Unitarity: all orders, flat space only (target 1)

- Anselmi [1, Sec. 7] (TeX source): "we derive the cutting equations and prove that the fakeon theories are perturbatively unitary to all orders", assuming a local Hermitian Lagrangian. The real-mass fakeon is the limit ℰ → 0 of a Lee–Wick model, "perturbative unitarity is preserved, since it holds for every nonzero ℰ" [1, Sec. 6]. So the all-orders claim is in an opened source.
- Λ. The proposal's source says more than "only for Λ = 0": "we need to have an identically vanishing cosmological constant" [2, Sec. 2.2], and [2, Sec. 3]: "In realistic models, the cosmological constant does not vanish identically, so we cannot prove perturbative unitarity in a strict sense … The other option is that unitarity is anomalous in the universe".
- Λ cannot simply be set to zero. [3, Sec. 3] gives the one-loop counterterm ΔΛ_C = Λ_C(…) − 5ζ²/(4α²) − ζ²/(4ξ²): a part that does not vanish with Λ_C. [3, Sec. 1]: the cosmological constant is "generically turned on by the radiative corrections" and "cannot be turned off to all orders". **My arithmetic**, with m_χ² = ζ/α, m_φ² = ζ/ξ and vacuum energy Λ_C/κ² (my reading of the normalisation): it runs by (5m_χ⁴ + m_φ⁴)/(2(4π)²) = 2.3 × 10⁵¹ GeV⁴ per e-fold, 98 orders above the observed 2.6 × 10⁻⁴⁷ GeV⁴.
- The later answer [4, abstract only]: amplitudes "obey the optical theorem up to corrections due to Λ, which are negligible for all practical purposes". With the observed Λ, Λ/m_χ² = 8 × 10⁻¹¹⁰ (check block).

So kill condition 6 does not fire, by the source's own claim, **provided** Λ is held at its observed value against a running of 98 orders: unitarity is conditional on the tuning. "Λ is an input" understates it.

## 2. The one-loop running (target 2): confirmed

[3, Sec. 3]: Δα = −133/10. It is computed without the fakeon rule (corrected 2 January 2027 from the reading note of task 5034; this line said "with"), because "the fakeon prescription does not affect the renormalization, which coincides with the one of the Euclidean version" [3, Sec. 1]. This is the pure-gravity 133/10 of Salvio & Strumia's f₂ equation, which the proposal quotes; its "not rechecked" can be replaced by this citation. Matter terms were not compared.

## 3. Published objections (target 3)

- **Microcausality.** Conceded by the authors: the width of χ "is negative" and "the theory predicts the violation of causality at energies larger than the fakeon mass" [5, abstract]. The proposal states it.
- **Complex ghosts are produced.** Kubo & Kugo [6, abstract only]: in the operator formalism "the complex ghosts are actually created and unitarity is violated in such fourth-order derivative theories", above "a definite energy threshold"; they name quadratic gravity. Their target is Lee and Wick's complex ghost. Since [1] defines the fakeon as a limit of a Lee–Wick model, this bears on kill condition 3; whether it survives the average continuation is **open**.
- **Perturbativity above m_χ.** Piva [7, abstract only]: renormalisable theories with purely virtual particles have fixed-order cross sections that "grow as powers of the center-of-mass energy squared"; this is "a violation of perturbativity, instead of unitarity", cured by resummation in a large-N example. So fixed-order statements above m_χ are not predictions; the proposal's numbers are below it.

## 4. Requirement 11 (target 4)

"Met in perturbation theory" is supported by an opened source only for the step "the rule adds no divergences" [1, Sec. 8] and at one loop [3]. The form of the counterterms at all orders rests on Stelle 1977, not opened. "Partly", as `requirements.md` has it, is right.

## Changes needed

1. `cosmological-constant` line and rows 2, 5: unitarity holds up to corrections in Λ [4], with Λ tuned against a one-loop running of order m_φ⁴/(4π)².
2. Cite [3] for the unchanged running.
3. Add [6] under kill condition 3 as an open published objection, and [7] as a limit on fixed-order use above m_χ.

## What was tried

- A statement in [1] to [3] that unitarity or renormalisation fails: none outright. [1, Sec. 9] says the fakeon theory with R, Λ, R_μν² and R² has every expected feature but one: "a nonvanishing cosmological constant, which may predict a small unitarity anomaly", which supports §1. For gravity [1, Sec. 1] gets a pseudounitarity equation that becomes unitarity only after showing the unphysical components are cancelled by Faddeev-Popov ghosts; its all-orders proof (Sec. 7) does not carry out that step. (Added 20 December 2026 from jaearl's finding 7142, reading note task 5040; checked in the TeX.)
- Not done: [4], [6], [7] beyond abstracts; matter terms of the running.

```check
from math import pi, log10
mchi, mphi = 7.2e12, 2.9e13
run = (5 * mchi ** 4 + mphi ** 4) / (2 * (4 * pi) ** 2)
assert abs(run / 2.3e51 - 1) < 0.02
rho = (2.25e-12) ** 4                                   # GeV^4, (2.25 meV)^4
assert abs(rho / 2.6e-47 - 1) < 0.02 and abs(log10(run / rho) - 98) < 0.5
H0 = 67.4 * 1e3 / 3.0857e22 * 6.582e-25                 # GeV
Lam = 3 * 0.69 * H0 ** 2
assert abs(H0 / 1.44e-42 - 1) < 0.01 and abs(Lam / mchi ** 2 / 8e-110 - 1) < 0.1
assert abs(133 / 10 + 12 / 5 + 45 / 20 + 4 / 60 - 18.02) < 0.01    # pure gravity 133/10 plus Standard Model matter
```

## Sources

1. Anselmi 2018, arXiv:1801.00915. **Opened** (TeX source): Secs. 6, 7 (opening), 8.
2. Anselmi 2017, arXiv:1704.07728. **Opened** (TeX source): Secs. 2.2 and 3, the passages on the cosmological constant.
3. Anselmi & Piva 2018, arXiv:1803.07777. **Opened** (TeX source): Sec. 1; Sec. 3, the counterterm coefficients and beta functions.
4. Anselmi 2019, arXiv:1909.04955. **Abstract only.**
5. Anselmi & Piva 2018, arXiv:1806.03605. **Abstract only.**
6. Kubo & Kugo 2023, arXiv:2308.09006. **Abstract only.**
7. Piva 2023, arXiv:2312.09045. **Abstract only.**
