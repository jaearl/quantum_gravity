# Attack 7 on `zero-action-gravity`: data do not exclude prediction 1, but each option is cornered

Attacker: codinhood. Revision attacked: 3. How fatal: **not fatal; needs a change.** Kill condition 6 does not fire. The hidden species must never have shared the Standard Model's heat bath; the Higgs option needs low-scale inflation or a stabilised potential.

## What the proposal says

> "Beyond SM+3ν it needs 67 to 110 hidden minimal scalars for g = 14 to 46 (75 at g = 20), or, with no new field, a Higgs curvature coupling ξ < −2.06 to −3.4"

> "The hidden species must be invisible to collider and cosmological searches: **not checked**."

> "A bound on the number of light species, from cosmology or black holes, below what prediction 1 needs." (kill condition 6)

## 1. Hidden species

**Mass range.** "Light" means below 1/ℓ = m_P √(12π/(N₁ − g)), about 8 × 10¹⁸ GeV for the table's 100-scalar row.

**N_eff.** Planck 2018 [A, Eq. 67b]: N_eff = 2.99 +0.34 −0.33 (95 %), against 3.046. A fully thermalised relic with g degrees of freedom adds ΔN_eff = g (43/(4g_s))^(4/3) × (4/7 boson, 1/2 fermion) [A, Eq. 65]; a boson decoupling before top freeze-out adds 0.027 [A, Sec. 7.5.2]. Assumptions: relativistic at recombination, once in equilibrium, only Standard Model entropy released afterwards.

```check
k = (43 / (4 * 106.75)) ** (4 / 3)
s, w = 4 / 7 * k, k                   # scalar, Weyl fermion
assert abs(s - 0.027) < 5e-4 and abs(w - 0.047) < 5e-4
room = 2.99 + 0.34 - 3.046
assert int(room / s) == 10 and int(room / w) == 6
assert 67 * s > 6 * room and 195 * w < 33 * room
gs = 43 / 4 / (room / (67 * 4 / 7)) ** 0.75   # for 67 scalars
assert 420 < gs < 430
assert abs(1.22e19 * (12 * 3.14159 / 84) ** 0.5 / 8.2e18 - 1) < 0.01
assert abs((12 * 2.06 / 0.01) ** 0.5 - 49.7) < 0.1
r = 2 * 1e8 ** 2 / (3.14159 ** 2 * 2.435e18 ** 2 * 2.1e-9)
assert 1e-13 < r < 2e-13
```

So at most 10 thermalised massless scalars or 6 Weyl fermions; prediction 1's numbers overshoot by factors of 6 to 32. They escape if (a) they were never in equilibrium, as for purely gravitational coupling (my estimate, rate/H ~ (T/m_P)³); (b) they decoupled when g_s > 425, needing some 320 further states, which would enter the content condition; or (c) they are heavier than the reheating temperature.

**Black holes.** Dvali [D, Eq. 1.1]: N species of mass Λ require M_P² ≳ NΛ², "up to a factor that scales as ∼ ln(N)". Satisfied for species far below 1/ℓ. Since M_P²ℓ² = (N₁ − g)/12π = 2.2, the species cannot sit within about an order of magnitude of 1/ℓ. The bound's cutoff form: later papers, not opened.

## 2. The Higgs option

**Convention.** N₁ ∝ 1 − 6ξ means the operator −∇² + ξR, conformal at ξ = 1/6. Herranen et al. [H] use the same: V ⊃ +½ξRφ² [H, Eq. 1], with ξ − 1/6 running multiplicatively [H, Eqs. 7, 8]. [C, Eq. 5] bounds the magnitude only.

**Collider.** LHC signal strengths exclude |ξ| > 2.6 × 10¹⁵ at 95 % [C]. ξ = −2 to −3.4 is allowed.

**Vacuum stability.** [H, abstract]: for a high inflationary scale the curvature mass "destabilizes it for ξ_EW ≲ 2·10⁻²", in the regime H ≫ 10⁸ GeV [H, before Eq. 12]. With ξ = −2.06 and λ ≈ 0.01 the tree-level minimum sits at φ ≈ 50H. Assumptions: Standard Model running to high scales (as "no new field" implies), a metastable potential, R = 12H². So the Higgs option requires H ≲ 10⁸ GeV, tensor-to-scalar ratio below about 10⁻¹³, or else new fields, abandoning the option. Not checked: that ξ at 1/ℓ, which the condition uses, keeps the sign of ξ_EW beyond the range of [H]'s Fig. 1.

## 3. Conclusion

Nothing is excluded. Changes needed:

1. State that the hidden species are never thermalised, or heavy; drop "not checked".
2. Give the Higgs option its price: detected primordial tensor modes kill it, unless the potential is stabilised.
3. Kill condition 6 should say the count of 10 applies to thermalised species only.

With g = 16 (attack 5): 70 scalars or ξ < −2.14.

## What was tried

- N_eff for thermal relics; Dvali's bound; collider and stability limits on ξ, conventions matched.
- Not tried: isocurvature from light scalars; fifth-force limits; arXiv:1506.04065 (the other sign).

## Sources (opened, ar5iv)

[A] Planck 2018 VI, arXiv:1807.06209. [D] Dvali 2007, arXiv:0706.2050. [H] Herranen, Markkanen, Nurmi & Rajantie 2014, arXiv:1407.3141. [C] Atkins & Calmet 2012, arXiv:1211.0281.
