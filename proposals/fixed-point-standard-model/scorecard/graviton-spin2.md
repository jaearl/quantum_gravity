# fixed-point-standard-model x graviton-spin2

- verdict: partial
- framework: fixed-point-standard-model, as admitted (commit 53253be)

## Basis
`survey/asymptotic-safety/graviton-spin2.md` is `partial`: a massless helicity-2 state "is found in approximations", but "I found no computation of soft-graviton couplings in this approach, and proponents call unitarity unsettled". `proposals/fixed-point-standard-model/proposal.md` adds no spectrum of its own: rule 4 states that below k_tr "the theory is general relativity with the Standard Model", and row 2 of its requirements table says "Whether the full propagator has extra poles is open". **Partial**, not above the survey's cell; the tree-level soft factor in the theory rule 4 names is derived below.

## What the framework's rules and inputs change against the survey cell
1. **The matter is listed** (rule 1), and row 10 says "Minimal coupling is put in".
2. **A second mode is an input:** the third relevant direction is, in the f(R) truncation the proposal cites, a massive scalar beside the graviton (row 4).
3. **Extra spin-2 poles are a kill condition** (5: "Extra poles of negative residue on trajectories from the fixed point"); the survey has them in "any finite derivative expansion".

## What the test asks
`constraints/graviton-spin2.md`: a massless state of helicity ±2 with no ghosts, and soft emission from each kind of matter, with S⁽⁰⁾ = Σ_a E_{μν} k_a^μ k_a^ν/(q·k_a) and equal couplings. "Not enough: a helicity-2 mode in the linearised spectrum with couplings not computed."

## Calculation (tree level, in the theory of rule 4)
Signature (−,+,+,+); the entry's normalisation.

1. **The state: not derived.** Rule 4 asserts Einstein's action below k_tr; no file derives its one massless pole from a trajectory.
2. **Emission from a scalar line (derived).** With minimal coupling the vertex is E_{μν} k^μ k′^ν, k′ = k + q, joined to the propagator 1/(k′² + m²) = 1/(2 q·k). Since E_{μν} q^ν = 0 the pole term is E_{μν} k^μ k^ν/(q·k) times the amplitude without the graviton, with the same coefficient for every scalar: the entry's S⁽⁰⁾ with equal κ_a.
3. **Gauge check.** Under E → E + Λq + qΛ the sum over legs changes by 2Λ·Σ_a k_a = 0.
4. **Not computed:** fermions and vectors (most of the Standard Model); emission from a graviton; loops; the flow above k_tr.

```check
eta = [-1, 1, 1, 1]
dot = lambda a, b: sum(eta[i] * a[i] * b[i] for i in range(4))
q = [1.0, 0.0, 0.0, 1.0]
e = [0, 2 ** -0.5, 1j * 2 ** -0.5, 0]                       # helicity +1 vector; E = e e has helicity +2
E = lambda a, b: dot(e, a) * dot(e, b)
assert dot(q, q) == 0 and abs(dot(e, q)) < 1e-15 and abs(dot(e, e)) < 1e-15   # transverse, traceless
m = 0.7
def onshell(p): return [-(m * m + sum(x * x for x in p)) ** 0.5] + p           # incoming, k.k = -m^2
for k in (onshell([0.5, 1.0, -0.3]), onshell([-1.2, 0.4, 0.9])):
    kp = [k[i] + q[i] for i in range(4)]
    assert abs(dot(k, k) + m * m) < 1e-12
    assert abs(dot(kp, kp) + m * m - 2 * dot(q, k)) < 1e-12                    # the propagator is 1/(2 q.k)
    assert abs(E(k, kp) - E(k, k)) < 1e-12                                     # E.q = 0
Lam = [0.3, 0.7, -0.4, 0.3]
assert abs(dot(Lam, q)) < 1e-12
legs = [[2.0, 0.5, 1.0, -0.3], [3.0, -1.2, 0.4, 0.9], [1.5, 0.2, -0.8, 0.6]]
legs.append([-sum(k[i] for k in legs) for i in range(4)])
kappa = [1.0, 1.0, 1.0, 1.0]
change = lambda kap: sum(2 * kap[i] * dot(Lam, k) for i, k in enumerate(legs))
assert abs(change(kappa)) < 1e-12                                              # equal couplings: gauge invariant
assert abs(change([1.0, 1.0, 1.0, 1.1])) > 1e-3                                # unequal: not
```

## Does it get past the published stopping point
Against `synthesis/graviton-spin2.md`, "What the failures share":
1. "Soft-graviton emission is not computed." Passed at tree level for scalars only, not from the flow.
2. "Equal coupling is put in by coupling matter to one metric, not derived." Same position (row 10).
3. "Where the theorem is shown, it is perturbative about flat space". Same position.

## What would change the verdict
- **To reproduces:** the graviton's spectral function on a trajectory with Standard Model matter showing one massless pole, and soft emission for fermions, vectors and gravitons.
- **To in-tension:** kill condition 5 firing, or a non-minimal coupling fixed at the fixed point that makes soft couplings unequal.
- **Pending:** the verdict leans on assumptions 1 and 3; task 3696 (the Higgs mass) does not bear on it.

## Sources
- `proposals/fixed-point-standard-model/proposal.md`; `survey/asymptotic-safety/graviton-spin2.md`; `constraints/graviton-spin2.md`; `synthesis/graviton-spin2.md`; `project/framework-cell.md`.
- No paper opened for this cell.
