# entire-form-factor-gravity x graviton-spin2

- verdict: partial
- framework: entire-form-factor-gravity, revision 2

## Basis
`proposals/entire-form-factor-gravity/proposal.md` (revision 2, rule 2) gives the propagator as Einstein's divided by a(−k²), a = e^H, with H(0) = 0 and the same a in the spin-2 and spin-0 parts. So the tree-level spectrum about flat space is one massless helicity-±2 state with Einstein's residue and nothing else (checked below). Matter is local and minimally coupled to the one metric (rule 1). From these two rules the soft factor for emission from a scalar is derived below: it is the entry's S⁽⁰⁾, and the form factor does not enter. For emission from gravitons the note `proposals/form-factor-observable-content/proposal.md` (T1) quotes a published result that on-shell graviton tree amplitudes are Einstein's. **Partial**: tree level, flat space, one kind of matter computed; equal coupling is put in by rule 1, not derived.

## What the test asks
`constraints/graviton-spin2.md`: "is there a massless state of helicity ±2, with no ghosts?"; soft emission "from each kind of matter, including gravitons"; pass with "one such state, with equal couplings and the pole above". "Not enough: a helicity-2 mode in the linearised spectrum with couplings not computed."

## Calculation
Signature (−,+,+,+); the entry's normalisation of S⁽⁰⁾.

1. **The state.** The residue of Π at k² = 0 is Einstein's times 1/a(0) = e^{−H(0)} = 1. On the real axis e^H ≥ 1, so no other real pole; e^H has no zero anywhere, H being entire. Tree level only.
2. **The external leg.** An emitted graviton is on shell, k² = 0, where a = 1: its wave function and polarisation E_{μν} (transverse, traceless) are Einstein's.
3. **Emission from a scalar line.** The vertex from minimal coupling is E_{μν} k^μ k′^ν with k′ = k + q, and the line it joins has the local propagator 1/(k′² + m²) = 1/(2 q·k). Since E_{μν} q^ν = 0, the pole term is E_{μν} k^μ k^ν/(q·k) times the amplitude without the graviton, with the same coefficient for every scalar. No graviton propagator appears in the pole term, so a does not.
4. **Gauge check.** Under E → E + Λq + qΛ the sum over legs changes by 2Λ·Σ_a k_a = 0.
5. **Not computed here:** fermions, vectors; emission from an external graviton (T1, quoted); the O(q⁰) term, where internal lines with a ≠ 1 enter; loops.

```check
import mpmath as mp
H = lambda z, g=3: (mp.gammainc(0, z ** (2 * g + 2)) + mp.euler + mp.log(z ** (2 * g + 2))) / 2
assert abs(H(mp.mpf('1e-3'))) < 1e-40                       # a(0) = 1: Einstein's residue
assert all(mp.exp(H(mp.mpf(x))) >= 1 for x in (-3, -1, -0.5, 0.5, 1, 3))
eta = [-1, 1, 1, 1]
dot = lambda a, b: sum(eta[i] * a[i] * b[i] for i in range(4))
q = [1.0, 0.0, 0.0, 1.0]
e = [0, 2 ** -0.5, 1j * 2 ** -0.5, 0]                       # helicity +1 vector; E = e e has helicity +2
E = lambda a, b: dot(e, a) * dot(e, b)
assert dot(q, q) == 0 and abs(dot(e, q)) < 1e-15 and abs(dot(e, e)) < 1e-15   # transverse, traceless
m = 0.7
def onshell(p): return [-(m * m + sum(x * x for x in p)) ** 0.5] + p           # incoming, k.k = -m^2
ks = [onshell([0.5, 1.0, -0.3]), onshell([-1.2, 0.4, 0.9])]
for k in ks:
    kp = [k[i] + q[i] for i in range(4)]
    assert abs(dot(k, k) + m * m) < 1e-12
    assert abs(dot(kp, kp) + m * m - 2 * dot(q, k)) < 1e-12                    # the propagator is 1/(2 q.k)
    assert abs(E(k, kp) - E(k, k)) < 1e-12                                     # E.q = 0
Lam = [0.3, 0.7, -0.4, 0.3]
assert abs(dot(Lam, q)) < 1e-12
legs = [[2.0, 0.5, 1.0, -0.3], [3.0, -1.2, 0.4, 0.9], [1.5, 0.2, -0.8, 0.6]]
legs.append([-sum(k[i] for k in legs) for i in range(4)])
change = sum(2 * dot(Lam, k) * dot(q, k) / dot(q, k) for k in legs)            # (Lam q + q Lam) k k / (q.k)
assert abs(change) < 1e-12
```

## Does it get past the published stopping point
On one of three points (`synthesis/graviton-spin2.md`, "What the failures share"). Point 1: a soft factor is computed, for scalars at tree level. Not point 2: equal coupling is put in by coupling matter to one metric. Not point 3: perturbative about flat space, with no infrared treatment.

## What would change the verdict
- **To reproduces:** the soft factor for fermions, vectors and gravitons from the framework's own vertices, and the statement at loop level.
- **To in-tension:** the dressed propagator's complex poles (pending attacks, tasks 3466 and 3473) counted as states, which would break "no ghosts".

## Sources
- `proposals/entire-form-factor-gravity/proposal.md` (revision 2); `proposals/form-factor-observable-content/proposal.md`; `constraints/graviton-spin2.md`; `synthesis/graviton-spin2.md`; `project/framework-cell.md`.
- No paper opened.
