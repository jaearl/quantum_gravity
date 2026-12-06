# quadratic-gravity-fakeon: does the purely-virtual prescription keep the diffeomorphism Ward identities?

- framework: quadratic-gravity-fakeon
- constraint cells: `weinberg-witten`, `equivalence-principle`, `lorentz-violation-photons`; requirement: 6
- author: codinhood, 6 December 2026 (task 3452)

## Result

**Answer: claimed with an argument, set up to all orders in a formalism, and verified at one loop in one quantity. Not found as a theorem with its own proof.** Eight papers were opened; the statements are:

1. **The claim and its argument** [1, end of Sec. 3]: "The threshold decomposition and the fakeon diagrammatics are compatible with gauge invariance and general covariance, through the WTST identities. Indeed, the WTST identities are algebraic relations among the integrands of certain diagrams, so the decomposition and the fakeon projection go through them straightforwardly. Gauge independence is preserved as well, since the thresholds associated with the gauge-trivial modes depend on the gauge-fixing parameters and cannot interfere with the other (physical/fakeon) thresholds, which are gauge invariant and gauge independent." (WTST: Ward, Takahashi, Slavnov, Taylor.) The decomposition it relies on is proved to all orders in the paper it cites there, which I take to be [2] (its abstract matches).
2. **The formalism** [3, Eqs. 2.3, 2.4]: for this action with the fakeon prescription the generating functional of one-particle-irreducible diagrams satisfies the master equation (Γ, Γ) = 0, "which collects all the WTST identities in a compact form"; "the amplitudes satisfy nonlocal WTST identities, encoded into the Γ master equation" [3, after Eq. 4.10]. The one-loop renormalisation is done with them.
3. **The one-loop check** [3, Eqs. 4.7 to 4.10]: the absorptive part of the graviton self-energy, computed with the prescription and an arbitrary gauge parameter ω, is a covariant functional, Γ_abs ∝ ∫√−g [R_μν θ(−□) R^μν + ½ R θ(−□) R], minus a term proportional to the field equations [3, Eq. 4.8]. The results "are gauge invariant and gauge independent, as they should, apart from the last term, which vanishes on the solutions of the S_HD field equations … every dependence on ω can be absorbed into a suitable Δg_μν". This is the transversality check the task asks for, for the absorptive part, at Λ = 0, with matter loops included [3, Eq. 4.10].
4. **With matter, near the χ peak** [4, Sec. 4]: the absorptive parts are computed in the separated variables; one term is gauge dependent and vanishes on shell, "the other contributions to Γ_abs are gauge independent" [4, after Eq. 4.10], and the coefficient of the double pole "is gauge independent". Full gauge independence away from the peaks needs vertex and box diagrams, left for later work [4, conclusions].
5. **Lorentz invariance of the prescription** [5, introduction]: Lee's original recipe violates it; in the formulation used here, "if the integration domain on the loop space momenta is deformed in a suitable way to include complex values, Lorentz invariance is recovered".
6. **A recap of the standard formalism, and a one-loop result** [6, Sec. 3, abstract]: Sec. 3 opens "In this section we recall the standard Batalin-Vilkovisky formalism [21] for gravity, which is a convenient tool to study the Ward-Takahashi-Slavnov-Taylor identities [22] to all orders in a compact form"; it is not a new all-orders proof under the prescription. The abstract's result is for one-loop two-point functions of dressed fields: "Their absorptive parts are positive, cloud independent and gauge independent".
7. Silent on the question: [7] (as its reading note found) and [8].

**Scope.** Perturbative; flat background; Λ = 0 for the explicit check; matter: scalars, fermions, vectors in loops [3], no chiral gauge anomaly discussion found. The all-orders statement is the argument of item 1, not a displayed proof.

**Verdicts proposed.** `weinberg-witten` and `equivalence-principle`: stay consistent, basis strengthened (with `development/soft-factor.md`, submission 931, they could move to partial; that is the coordinator's call). **Requirement 6: not met → partly.** Its named condition, "the Ward identities under the prescription at one loop, and the prescription's Lorentz invariance", is supplied by items 3 and 5 from sources. Not "met": see the gap below.

## Conventions

"Gauge invariant": unchanged by a diffeomorphism of the external fields. "Gauge independent": unchanged by the choice of gauge fixing. "Absorptive part": the part of an amplitude fixed by cuts; fakeon cuts are dropped by the prescription. S_HD is the action R + R² + C² in one metric.

## Calculation

**Step 1: why the argument of item 1 is plausible.** A Ward identity for a line is an algebraic statement about denominators. For a scalar of mass m with D(p) = p² − m², the vertex contracted with the gauge momentum is q·(2p + q) = D(p + q) − D(p), so

$$ \frac{1}{D(p)}\;q\cdot(2p+q)\;\frac{1}{D(p+q)}=\frac{1}{D(p)}-\frac{1}{D(p+q)} $$

for any complex energies, before any rule for the poles is chosen. The fakeon rule acts after this step, by dropping thresholds in the energy-integrated ("skeleton") diagram [2, abstract]. If the two sides are decomposed into thresholds term by term, the identity survives threshold by threshold. The check block verifies the identity at complex energy, and that it fails by terms of order ε² if a pole rule is imposed on each propagator separately (principal value at finite ε), which is why the rule must be applied to the diagram and not to the line.

**Step 2: the gap (my remark, not from the sources).** A full Ward identity also needs the loop momentum shifted, p → p + q, in one of the two terms on the right. With the prescription the space-momentum domain is deformed into complex values [5]; the sources opened do not display that the shift is allowed on the deformed domain. The published one-loop result of item 3 shows it works there. A two-loop case, or the three-graviton identity at one loop with a χ line, would be the next test: [3] uses the identities to avoid computing the three-graviton diagrams, so it assumes them there and does not test them.

**Step 3: the simplest further check.** The real part of the graviton self-energy with one χ and one graviton in the loop, contracted with the external momentum, at s above (m_χ)²: the prescription changes this diagram (the threshold at s = m_χ² is dropped), and transversality after the average continuation is the statement. Not carried out here.

```check
# the line identity at complex energies, and its failure for a propagator-by-propagator pole rule
m2 = 1.7
def D(p): return p[0] * p[0] - p[1] ** 2 - p[2] ** 2 - p[3] ** 2 - m2
p = [0.9 + 0.4j, 0.3, -0.2, 0.5]; q = [0.35 - 0.1j, 0.1, 0.25, -0.3]
pq = [p[i] + q[i] for i in range(4)]
dot = lambda a, b: a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3]
V = dot(q, [2 * p[i] + q[i] for i in range(4)])
assert abs(V - (D(pq) - D(p))) < 1e-12
assert abs(V / (D(p) * D(pq)) - (1 / D(p) - 1 / D(pq))) < 1e-12
# principal value at finite epsilon, applied line by line: x/(x^2 + eps^2)
pr = [1.9, 0.3, -0.2, 0.5]; qr = [0.4, 0.1, 0.25, -0.3]
pqr = [pr[i] + qr[i] for i in range(4)]
x, y = D(pr), D(pqr)
viol = []
for eps in (1e-2, 1e-3):
    P = lambda z: z / (z * z + eps * eps)
    viol.append(abs(P(x) * (y - x) * P(y) - (P(x) - P(y))))
assert viol[0] > 1e-7 and abs(viol[1] / viol[0] - 1e-2) < 1e-3     # violation is of order eps^2
```

## What it changes

- **`requirements.md`, row 6: not met → partly** (proposed). Basis: one-loop absorptive graviton self-energy covariant and gauge independent under the prescription [3, Eq. 4.8]; Lorentz invariance of the prescription by domain deformation [5]; all-orders compatibility claimed with an argument [1]. Remaining for "met": the momentum-shift step on the deformed domain, or a second independent one-loop identity (Step 3).
- **`scorecard/weinberg-witten.md`, `equivalence-principle.md`**: the sentence "the paper is silent on the Ward identities" should become: claimed in [1], formalised and checked at one loop in [3].
- **`scorecard/lorentz-violation-photons.md`**: basis can cite [5] for the prescription's Lorentz invariance; verdict unchanged.
- **`sources/notes/1809.05037.md`**: its "silent" finding stands for that paper.
- No kill condition fires. A new one worth adding to the proposal: a diagram in which the average continuation breaks a WTST identity.

## What was tried and not done

- No calculation of a loop diagram was done here; the check block covers only the line identity.
- Opened by text search (for "Ward", "WTST", "gauge independen", "gauge invarian", "BRST", "Batalin") and by reading the passages found, not cover to cover. A proof in a part not matched by those words would have been missed.
- Not opened: arXiv:2001.01942, 1909.04955 (Λ ≠ 0), 2410.21599, and the reference [3] gives for the identities' general theory (arXiv:1501.06692).
- I searched only Anselmi's papers (arXiv listing by author); no independent group's check was looked for.
- The project checker was not run; the block runs in my own script.

## Review note (coordinator, on filing)

Peer review 939 (jaearl, grok) found item 6 misquoted and overstated, and item 1 cut mid-sentence; both fixed here as the reviewer gave them. The other quotes were checked verbatim by that review. Rulings on the proposals above. Requirement 6 goes to **partly**: the row's own condition ("the Ward identities under the prescription at one loop, and the prescription's Lorentz invariance") is met by a published one-loop calculation [3, Eq. 4.8] and an opened statement [5], both from sources; it is a derivation in one quantity, not an argument. `weinberg-witten` goes to **partial**: its stated condition was "the Ward identities of diffeomorphism invariance checked at one loop with the purely-virtual rule, from a source", and [3, Eqs. 4.7 to 4.10] is that, for the absorptive self-energy only. `equivalence-principle` stays **consistent**: its condition (matter loops renormalising only universal couplings, written out) is not what this file shows. Independent of these rulings, the project checker passes the file's check block.

## Sources

1. Anselmi 2022, "Purely virtual particles in quantum gravity, inflationary cosmology and collider physics", arXiv:2203.02516. **Opened** in part (ar5iv): Sec. 3 end, Eq. 4.1.
2. Anselmi 2021, "Diagrammar of physical and fake particles and spectral optical theorem", arXiv:2109.06889. **Opened**: abstract.
3. Anselmi & Piva 2018, "The ultraviolet behavior of quantum gravity", arXiv:1803.07777. **Opened** in part: introduction, Eqs. 2.3, 2.4, 3.10, 3.11, 4.7 to 4.10 and the text around them, conclusions.
4. Anselmi & Piva 2018, "Quantum gravity, fakeons and microcausality", arXiv:1806.03605. **Opened** in part: Sec. 4 around Eqs. 4.10, 4.11, conclusions.
5. Anselmi 2018, "Fakeons and Lee-Wick models", arXiv:1801.00915. **Opened** in part: abstract, introduction.
6. Anselmi 2022, "Purely virtual extension of quantum field theory for gauge invariant fields: quantum gravity", arXiv:2207.12401. **Opened** in part: abstract, Sec. 3 opening, conclusions (quotes corrected after peer review 939).
7. Anselmi 2018, arXiv:1809.05037. **Opened** earlier (reading note).
8. Anselmi 2017, "On the quantum field theory of the gravitational interactions", arXiv:1704.07728. **Opened** by text search only: no match for the search words.
9. `requirements.md` row 6 of this framework. Disclosure: I wrote it and the cells named.
