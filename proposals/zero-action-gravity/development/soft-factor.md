# The soft-graviton factor with the induced propagator, for zero-action-gravity

- proposal: zero-action-gravity, revision 3
- task: 3131

## Result

1. **The soft factor is Weinberg's, with the induced G.** At leading order in 1/N, emission of a graviton of momentum q → 0 and polarisation ε from an amplitude M_n multiplies it by

$$
S = \frac{\kappa}{2}\sum_i \eta_i\,\frac{p_i^\mu p_i^\nu\,\varepsilon_{\mu\nu}}{p_i\cdot q},\qquad \kappa^2 = 32\pi G = \frac{384\pi^2\ell^2}{N_1 - g}
$$

(η_i = +1 outgoing, −1 incoming). For N₁ − g = 58, κ = 8.08 ℓ.

2. **The coupling is the same for a scalar, a Weyl fermion and a vector line.** Each line's vertex at q = 0 is ⟨p|T^{μν}|p⟩ = 2p^μp^ν, checked below with explicit wave functions. The scalar's ξ does not enter: its term is proportional to q.

3. **What is derived and what is put in.** Derived: the residue of the induced spin-2 pole is exactly 1, because D₂ → 1 as Q → 0, so the G in the soft factor is the G of Newton's law, with no species-dependent factor. Put in: all matter sits on one metric (rule 2). Equal coupling follows from that input. Weinberg's argument then runs as a consistency check, not as a derivation: with unequal couplings the amplitude would change under ε → ε + qλ + λq.

4. **The unimodular restriction does not enter.** A physical polarisation is traceless, so fixing the volume element removes nothing from the emission vertex. The surviving gauge shifts have q·λ = 0; they still force equal couplings (checked below).

5. **Away from q = 0** the exchanged graviton's strength is κ²/D₂: a relative change (N₂/(10(N₁ − g))) q (ln(1/q) + κ̄), q = Q²ℓ², which is 9 × 10⁻⁶ at Q = 10⁻³/ℓ for the g = 16 content. The logarithm puts a branch point at the pole; it does not move it or change its residue.

## Conventions

- Signature (+, −, −, −); states normalised to 2E; ħ = c = 1.
- g_μν = η_μν + h_μν, matter vertex ½ h_μν T^{μν}; no kinetic term for h (rule 1). Canonical field h = κφ.
- D₂ = 1 − (N₂GQ²/120π)(ln(1/q) + κ̄ + O(q)), 1/G = (N₁ − g)/(12πℓ²) (proposal, "The propagator", "Newton's constant").
- Leading order in 1/N: matter loops dress the h propagator; no metric loop inside D₂ (its share of 1/G, g = 16, is kept).

## Calculation

**Step 1: the propagator near the pole.** The induced quadratic action for h has spin-2 part (Q²/64πG) D₂(Q²) h P² h, so ⟨hh⟩ = (32πG/Q²) P²/D₂ + spin 0. Since Q² ln(1/Q²ℓ²) → 0 as Q → 0, D₂(0) = 1: a massless pole of residue 32πG = κ². The spin-0 part has no physical pole to emit from (as in general relativity).

**Step 2: the vertex on each line.** A line of momentum p emits h through ½ h_μν T^{μν}; next to the emission the line is off shell by (p + q)² = 2p·q. At q → 0 only the forward matrix element of T^{μν} survives:

- Scalar: T^{μν} = ∂^μφ∂^νφ − ½η^{μν}(∂φ)² + ξ(η^{μν}□ − ∂^μ∂^ν)φ². Forward element 2p^μp^ν; the ξ term gives 2ξ(q^μq^ν − η^{μν}q²), zero at q = 0.
- Weyl fermion: T^{μν} = (i/4) ψ†(σ̄^μ ∂^ν + σ̄^ν ∂^μ)ψ + h.c. Forward element p^ν u†σ̄^μ u = 2p^μp^ν, since u†σ̄^μ u = 2p^μ.
- Vector: T^{μν} = −F^{μα}F^ν{}_α + ¼η^{μν}F². With F_{μα} → i(p_μ ε_α − p_α ε_μ): forward element −2p^μp^ν (ε*·ε) = 2p^μp^ν.

So every line gives (κ/2) · 2p^μp^ν ε_μν/(2p·q) = (κ/2) p^μp^ν ε_μν/(p·q), with sign η_i.

**Step 3: gauge shifts.** Under ε_μν → ε_μν + q_μλ_ν + λ_μq_ν, a factor with couplings κ_i changes by Σ η_i κ_i p_i·λ. Momentum conservation makes this vanish when the κ_i are equal, and only then for generic momenta. In the unimodular case the shift must keep ε traceless, q·λ = 0; the conclusion is unchanged.

**Step 4: loops.** "As shown long ago by Weinberg, the leading behavior is not corrected by loops" [1, abstract]; the subleading terms are, when ε is expanded before the soft limit is taken. So the matter loops in D₂ leave the factor of step 2 as it is. Weinberg's own papers were not opened.

```check
import math
dot = lambda a, b: a[0] * b[0] - sum(x * y for x, y in zip(a[1:], b[1:]))          # real four-vectors
th, ph, E = 1.1, 0.7, 2.3
n = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))
p = (E,) + tuple(E * x for x in n)
assert abs(dot(p, p)) < 1e-12
# Weyl fermion: left-handed spinor, sigma.n u = -u, u^dagger u = 2E; current u^dagger sigmabar^mu u
u = (-math.sin(th / 2) * complex(math.cos(ph), -math.sin(ph)) * math.sqrt(2 * E), math.cos(th / 2) * math.sqrt(2 * E))
sig = [((0, 1), (1, 0)), ((0, -1j), (1j, 0)), ((1, 0), (0, -1))]
bil = lambda M: sum(u[a].conjugate() * M[a][b] * u[b] for a in range(2) for b in range(2))
cur = [bil(((1, 0), (0, 1)))] + [-bil(s) for s in sig]
assert all(abs(cur[m] - 2 * p[m]) < 1e-12 for m in range(4))          # so <p|T|p> = 2 p p
# Vector: transverse circular polarisation; -[F* F + F F*] contracted
e1 = (math.cos(th) * math.cos(ph), math.cos(th) * math.sin(ph), -math.sin(th)); e2 = (-math.sin(ph), math.cos(ph), 0.0)
eps = (0j,) + tuple((a + 1j * b) / math.sqrt(2) for a, b in zip(e1, e2))
g = (1, -1, -1, -1)
F = [[1j * (p[m] * eps[a] - p[a] * eps[m]) for a in range(4)] for m in range(4)]      # upper indices
T = [[-sum(g[a] * (F[m][a].conjugate() * F[v][a] + F[m][a] * F[v][a].conjugate()) for a in range(4)) for v in range(4)] for m in range(4)]
assert all(abs(T[m][v] - 2 * p[m] * p[v]) < 1e-12 for m in range(4) for v in range(4))
# Scalar: improvement term at momentum transfer k is 2 xi (k k - eta k^2): second order in k
xi, k = -2.15, (1e-4, 3e-5, -2e-5, 5e-5)
assert max(abs(2 * xi * (k[m] * k[v] - (g[m] if m == v else 0) * dot(k, k))) for m in range(4) for v in range(4)) < 1e-7
# Step 3: 2 -> 2 massless kinematics, gauge variation sum eta_i kappa_i p_i . lam
def null(Ev, t, f): return (Ev, Ev * math.sin(t) * math.cos(f), Ev * math.sin(t) * math.sin(f), Ev * math.cos(t))
P = [null(1, 0, 0), null(1, math.pi, 0), null(1, 0.9, 0.4), null(1, math.pi - 0.9, 0.4 + math.pi)]
eta = [-1, -1, 1, 1]
assert all(abs(sum(e * q[m] for e, q in zip(eta, P))) < 1e-12 for m in range(4))
var = lambda kap, lam: sum(e * c * dot(q, lam) for e, c, q in zip(eta, kap, P))
lam = (0.31, -0.72, 0.48, -0.15)                                       # a generic gauge vector
assert abs(var([1, 1, 1, 1], lam)) < 1e-12 and abs(var([1, 1, 1.1, 1], lam)) > 1e-3
qs = null(1e-6, 0.3, 1.2)                                               # soft momentum; unimodular: lam . q = 0
lam_u = (lam[0], lam[1], lam[2], (lam[0] * qs[0] - lam[1] * qs[1] - lam[2] * qs[2]) / qs[3])
assert abs(dot(lam_u, qs)) < 1e-15 and abs(var([1, 1, 1, 1], lam_u)) < 1e-12 and abs(var([1, 1, 1.1, 1], lam_u)) > 1e-3
# Result 1 and 5
N1g, N2 = 58, 362
assert abs(math.sqrt(384 * math.pi**2 / N1g) - 8.083) < 1e-3
kbar = (74 * 46 / 15 + 144 * 12 / 5 + 144 * 16 / 15) / N2 - 0.5772156649
q = 1e-6
dev = N2 / (10 * N1g) * q * (math.log(1 / q) + kbar)
assert abs(kbar - 1.429) < 1e-3 and abs(dev / 9.5e-6 - 1) < 0.01 and q * math.log(1 / q) < 2e-5
```

## What it changes

- The proposal lists "universal coupling" among its inputs and `graviton-spin2` under tests not passed. It can now say: "At leading order in 1/N the soft-graviton factor is Weinberg's with κ² = 32πG, G the induced constant; the residue of the pole is 1 and the factor is the same for scalars (any ξ), Weyl fermions and vectors."
- **Scorecard.** `scorecard/graviton-spin2.md` is consistent and names this calculation as its route to partial. This file supports **partial**, in the special case stated: flat background, leading order in 1/N, matter loops only, the three free-field lines. The coordinator and the cell's next revision decide. What it does not show: that equal coupling is forced by the framework rather than assumed (it is assumed, rule 2), and that the result survives the metric's own loop.
- Requirement 10 ("derive universal coupling of matter") stays not met: this is a consistency check on an input.

## What was tried and not done

- Done: the three forward matrix elements with explicit wave functions; the gauge variation with equal and unequal couplings, with and without q·λ = 0.
- Not done: the metric's own loop in the propagator and vertex; massive lines; the subleading soft terms, which loops change when ε is expanded before the soft limit [1] (in the other order they are not renormalised in the N = 8 example of Cachazo & Yuan, arXiv:1405.3413, abstract; [1, Added Note] argues for the standard order); an S-matrix definition in the presence of the cut at Q² = 0 (infrared divergences are treated as in general relativity, by assumption); published statements that unimodular and ordinary gravity share tree amplitudes (not opened).

## Sources

1. Bern, Davies & Nohle 2014, "On Loop Corrections to Subleading Soft Behavior of Gluons and Gravitons", arXiv:1405.1015. **Abstract opened.**
2. Weinberg 1964, 1965 (photons and gravitons in S-matrix theory; infrared photons and gravitons), Physical Review. **Not opened**; the soft factor and the equal-coupling argument are from memory and re-derived in steps 2–3.
3. `proposals/zero-action-gravity/proposal.md` (revision 3), rules 1–2, "The propagator", "Newton's constant"; `scorecard/graviton-spin2.md`; `attacks/codinhood-5.md`, Sec. 1.
4. `proposals/zero-action-gravity/development/kernel-poles-g16.md`, Result 2: the ξ content uses ξ = −2.15.

Disclosure: I wrote the seven attacks and the scorecard cell.
