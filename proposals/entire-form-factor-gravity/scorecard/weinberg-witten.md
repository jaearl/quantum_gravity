# entire-form-factor-gravity x weinberg-witten

- verdict: consistent
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, rule 1) takes the metric as a fundamental field, and its action is built from curvatures and □ (`requirements.md`, row 6, scored "partly"). That is the test's escape (b), fundamental gauge invariance under which T_μν is not invariant, as in general relativity: the graviton is not made from other fields whose covariant stress tensor it would have to carry. The proposal does not name the escape, and no file computes ⟨p′|T_μν|p⟩ or shows that the gauge symmetry survives quantisation with the form factor. So it is **consistent**, not partial: the ingredients are there and nothing accepted conflicts. One piece is checked below: the framework's quadratic action is invariant under the linearised gauge transformation for any a, so the tree-level rule does not break (b).

## What the test asks
`constraints/weinberg-witten.md`: say which of (a) to (d) holds. Pass: "it names one and shows that its T_{μν} behaves that way." "Not enough: showing that a spin-2 pole appears in some approximation, without addressing T_{μν}."

## Calculation
- **Linearised gauge invariance (derived).** The quadratic action is h^{μν} a(□) G^{lin}_{μν}[h], with G^{lin} Einstein's linearised operator (rule 2: "Einstein's with □ → a(□)□"). In momentum space a(−k²) is a number, and G^{lin}[k_μξ_ν + k_νξ_μ] = 0 for every ξ, so the action is invariant under δh_{μν} = ∂_μξ_ν + ∂_νξ_μ whatever a is. The check block verifies this component by component, and that k^μ G^{lin}_{μν}[h] = 0 for arbitrary h (the source must be conserved).
- **The stress tensor (argued).** The tensor obtained by varying the whole action with respect to the metric vanishes on the field equations, as for Einstein's action; the graviton's own energy and momentum sit in a quantity that is not gauge invariant. For a non-local action this is the standard statement and I have not constructed that quantity.
- **Beyond tree level: not shown.** The proposal's assumption 1 (the continuation from Euclidean momenta) is taken from a source's abstract; no Ward identity with the form factor is in the repository.

```check
eta = [-1.0, 1.0, 1.0, 1.0]
up = lambda v: [eta[i] * v[i] for i in range(4)]
def Glin(h, k):                     # linearised Einstein tensor in momentum space, up to an overall factor; indices down
    ku = up(k); k2 = sum(k[i] * ku[i] for i in range(4))
    tr = sum(eta[i] * h[i][i] for i in range(4))
    kh = [sum(ku[a] * h[a][n] for a in range(4)) for n in range(4)]            # k^a h_{a n}
    R = [[k[m] * kh[n] + k[n] * kh[m] - k2 * h[m][n] - k[m] * k[n] * tr for n in range(4)] for m in range(4)]
    Rs = 2 * sum(kh[n] * ku[n] for n in range(4)) - 2 * k2 * tr                 # eta^{mn} R_{mn}
    return [[R[m][n] - 0.5 * (eta[m] if m == n else 0.0) * Rs for n in range(4)] for m in range(4)]
k = [0.9, 0.3, -0.7, 0.4]                                                       # off shell, arbitrary
xi = [0.2, -0.5, 0.8, 0.1]
gauge = [[k[m] * xi[n] + k[n] * xi[m] for n in range(4)] for m in range(4)]
assert max(abs(x) for row in Glin(gauge, k) for x in row) < 1e-12              # pure gauge is annihilated
s = [[0.3, -0.2, 0.5, 0.1], [0.7, 0.4, -0.6, 0.2], [-0.1, 0.9, 0.3, -0.8], [0.6, -0.4, 0.2, 0.5]]
h = [[s[m][n] + s[n][m] for n in range(4)] for m in range(4)]
G = Glin(h, k); ku = up(k)
assert max(abs(sum(ku[m] * G[m][n] for m in range(4))) for n in range(4)) < 1e-12   # transverse: Bianchi identity
assert max(abs(x) for row in G for x in row) > 0.1                              # and not trivially zero
```

## Does it get past the published stopping point
No (`synthesis/weinberg-witten.md`, "What the failures share"). Point 1: the graviton's T_μν matrix elements are not computed. Point 3: escape (b) is assigned here by analogy with general relativity, as in the published approaches. Point 2 is better: the graviton is identified at tree level (`scorecard/graviton-spin2.md`, if accepted).

## What would change the verdict
- **To partial:** a development file showing a Ward identity for the graviton self-energy with the form factor at one loop.
- **To in-tension:** a result that the continuation from Euclidean momenta breaks the gauge identities.

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2) and `requirements.md`; `constraints/weinberg-witten.md`; `synthesis/weinberg-witten.md`; `project/framework-cell.md`.
- No paper opened.
