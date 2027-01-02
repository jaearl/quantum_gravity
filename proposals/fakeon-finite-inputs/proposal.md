# Finitely many inputs at every order: the published proof for quadratic-gravity-fakeon, opened, and what it leaves

- id: fakeon-finite-inputs
- kind: note
- status: speculative
- task: 3342 (opening, requirement 11)

## The idea
`map/gaps.md` lists requirement 11 as met by no framework. `quadratic-gravity-fakeon` scores it "partly": the power counting is in a cell, but "all-orders renormalisability with the prescription is [the source's] claim, not rechecked", to be "decided by an opened proof". The proof exists and is short: Anselmi 2018, Sec. 8 [1]. It shows that the purely-virtual rule does not change the divergences, so the counterterms at every loop order are those of the Euclidean theory, where the old power counting applies. This note opens it, sets out the three steps the requirement needs, says which are proved, shown here or taken from an unopened source, and counts the inputs. The mechanism is not new; the audit is.

## Assumptions
1. The framework's rules (`proposals/quadratic-gravity-fakeon/proposal.md`).
2. The Euclidean theory R + R² + C² is renormalisable to all orders with counterterms of the form of the action (Stelle 1977 [3]). **Not opened**: not on arXiv. Its power-counting half is shown below; its symmetry half is not.
3. Perturbation theory in the couplings; nothing non-perturbative is defined (the proposal's rule 4).

## Mathematical structure
**The rule.** An amplitude at any order is computed by subtracting the Euclidean theory's divergences and then continuing: analytically where no fakeon threshold is crossed, by the average of the two continuations around each fakeon threshold otherwise.

**Step 1, power counting (derived).** In the Euclidean theory every graviton propagator falls as 1/k⁴ and every vertex has at most four powers of momentum. A diagram with L loops, I internal lines and V vertices has superficial degree D ≤ 4L − 4I + 4V = 4, by L = I − V + 1. So divergences are local polynomials of dimension at most four in the fields and derivatives, at every loop order. With matter of renormalisable type the same bound holds (fermion lines 1/k with vertices of one power give D = 4 − 3E_f/2 for E_f external fermion legs; `scorecard/two-loop-divergence.md`).

**Step 2, the form of the counterterms (from sources, partly opened).** Dimension ≤ 4 and diffeomorphism invariance leave Λ, R, R², C² (and the Gauss–Bonnet term, a total derivative), plus the matter action's own terms and ξφ²R. Invariance of the counterterms needs the Ward identities under the rule: set up in [2, Eqs. 2.3, 2.4] and checked at one loop there (and in `proposals/quadratic-gravity-fakeon/development/ward-identities.md`, task 3452). The all-orders statement is [3] for the Euclidean theory.

**Step 3, the rule does not add divergences (from [1, Sec. 8], opened).** Two arguments are given. First: "Once we have subtracted the divergences of the Euclidean theory, the amplitudes are convergent in the Euclidean region … The analytic continuation of a convergent function is obviously convergent. The same holds for the average continuation, which is made of two analytic continuations." Second: for external momenta in any bounded set, the pinching of fakeon poles happens only on a compact set of loop space momenta, so the ultraviolet region "admits an analytic Wick rotation". Conclusion: "the nonanalyticity of the Wick rotation does not conflict with the renormalization of the fakeon models, which coincides with the renormalization of their Euclidean versions. In particular, the locality of counterterms and the usual rules of power counting hold." [2, introduction] uses this: "the fakeon prescription does not affect the renormalization".

**Inputs (counted).** Gravitational: M_Pl, Λ, m_φ, m_χ. Matter: the Standard Model's couplings and one ξ for the Higgs. No others appear at any order, given Steps 1 to 3. The contrast the requirement was written for: without the quadratic terms D grows by two per loop (D = 2L + 2), and a new input appears at two loops (`synthesis/two-loop-divergence.md`).

**Where Step 3 is weaker than it looks (my reading).** Its first argument assumes that the subtracted Euclidean amplitude can be continued to every region; [1, Sec. 8] writes it for models whose extra poles are complex pairs and for fakeons alike, but the passage opened treats thresholds in general terms, not the massless graviton's own cuts beside χ's. The second argument is written with the pinching condition of Lee–Wick poles [1, Eq. 2.20]. I did not find the case "real fakeon mass with massless gauge fields" singled out. [1, Sec. 2.1] does flag vanishing masses: the number of thresholds "becomes infinite when some masses m_j vanish", the known infrared problem, so its threshold control is stated for nonvanishing masses (added after source check 3633).

```check
# superficial degree of divergence, quadratic gravity: propagators 1/k^4, vertices k^4
def D_quad(I, V): L = I - V + 1; return 4 * L - 4 * I + 4 * V
def D_einstein(I, V): L = I - V + 1; return 4 * L - 2 * I + 2 * V   # propagators 1/k^2, vertices k^2
for I, V in ((1, 1), (2, 2), (3, 2), (5, 4), (9, 6), (30, 12)):
    L = I - V + 1
    assert D_quad(I, V) == 4
    assert D_einstein(I, V) == 2 * L + 2
assert D_einstein(3, 2) == 6                      # two loops: a dimension-six counterterm, a new input
# with fermion lines (1/k) and one-derivative fermion-graviton vertices in addition
def D_mixed(Ig, If, Vg, Vf): L = Ig + If - Vg - Vf + 1; return 4 * L - 4 * Ig - If + 4 * Vg + Vf
# each fermion vertex has two fermion legs: If = Vf - Ef/2, so D = 4 - 3 Ef/2
for Ig, Vg, Vf, Ef in ((1, 0, 2, 2), (2, 1, 2, 0), (3, 1, 4, 0), (2, 0, 4, 4), (4, 2, 6, 2)):
    If = Vf - Ef // 2
    assert D_mixed(Ig, If, Vg, Vf) == 4 - 3 * Ef // 2 <= 4
# inputs
assert len(["M_Pl", "Lambda", "m_phi", "m_chi"]) == 4
```

## What it has been checked against
- `scorecard/two-loop-divergence.md` and `one-loop-gravity.md`: same power counting; the one-loop counterterms found there are of the action's form.
- [2]'s one-loop renormalisation, with arbitrary gauge parameters; by [1] it is the same with the rule (its Eqs. 3.12, 3.13). [2] does not recompute it with the rule (source check, task 3602).
- Not checked: any two-loop counterterm; Step 2 beyond one loop.

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 11 | partly, close to met in perturbation theory | Step 1 shown; Step 3 an opened proof; Step 2 rests on one unopened source and a one-loop check |

Open questions next to requirement 11 that it closes: whether the purely-virtual rule spoils renormalisability (no, [1, Sec. 8]). It does not close: a non-perturbative definition; convergence of the series; Λ ≠ 0.

## How it differs from existing approaches
It is the published mechanism of [1, 2], not a new one. Against the other entries: asymptotic safety needs a fixed point beyond truncation; `proper-time-all-orders` is finite but its consistency is open; here finiteness of inputs is a power-counting statement and the open part is narrow (Step 2 at all orders under the rule).

## What it predicts
Four gravitational inputs at every order. Any two-loop calculation in this theory under the rule must find no R³ counterterm.

## What would kill it
1. A two-loop divergence not of the action's form under the rule (for instance R³ with a non-zero coefficient).
2. A counterterm that is not diffeomorphism invariant: Step 2 failing through the Ward identities (task 3452).
3. The continuation of Step 3 failing for a real-mass fakeon coupled to a massless graviton.
4. The series not being asymptotic to anything: the requirement read non-perturbatively.

## Derived, argued, assumed
Derived: Step 1. From opened sources: Step 3, the one-loop part of Step 2. Assumed: [3]. My reading: the caveat on Step 3.

## Sources
1. Anselmi 2018, "Fakeons and Lee-Wick models", arXiv:1801.00915. **Opened** in part (ar5iv): abstract, introduction, Sec. 8 in full.
2. Anselmi & Piva 2018, arXiv:1803.07777. **Opened** in part: introduction, Eqs. 2.3, 2.4, 3.12, 3.13.
3. Stelle 1977, "Renormalization of higher-derivative quantum gravity", Phys. Rev. D 16, 953. **Not opened.**
4. In this repository: `proposals/quadratic-gravity-fakeon/proposal.md`, `requirements.md` (row 11), `scorecard/two-loop-divergence.md`; `development/ward-identities.md` (task 3452). Disclosure: I wrote all of them. The project checker was not run.
