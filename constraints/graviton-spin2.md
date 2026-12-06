# Massless spin-2 graviton and the soft-graviton theorem

- id: graviton-spin2
- kind: theorem
- status: reviewed

## Statement
**Theorem, given a massless spin-2 particle in a Lorentz-invariant S-matrix about flat space.** An amplitude with one extra graviton of momentum q → 0 factorises as M_{n+1} = S⁽⁰⁾ M_n + O(q⁰), with

**S⁽⁰⁾ = Σ_a E_{μν} k_a^μ k_a^ν / (q·k_a)**, in units 8πG = 1 [1, Eqs. 2–3].

Give particle a its own coupling κ_a. Under E_{μν} → E_{μν} + Λ_μ q_ν + Λ_ν q_μ with Λ·q = 0, the factor changes by 2Λ_μ Σ_a κ_a k_a^μ (computed). This must vanish whenever Σ_a k_a = 0, for generic momenta, so **all κ_a are equal**: the equivalence principle for soft gravitons. With equal couplings it vanishes by momentum conservation [1, Eq. 4].

**Premise, not a theorem:** that gravity's low-energy excitation is such a particle.

```check
# The change of the soft factor under E -> E + Lambda q + q Lambda, worked out
# component by component and compared with 2 Lambda . sum_a kappa_a k_a.
# The momenta are arbitrary test values (the identity holds for any); signature (-,+,+,+).
eta = [-1, 1, 1, 1]
dot = lambda a, b: sum(eta[i] * a[i] * b[i] for i in range(4))
q = [1.0, 0.0, 0.0, 1.0]                      # soft momentum, q.q = 0
Lam = [0.3, 0.7, -0.4, 0.3]                   # Lambda.q = 0
assert dot(q, q) == 0 and abs(dot(Lam, q)) < 1e-12
ks = [[2.0, 0.5, 1.0, -0.3], [3.0, -1.2, 0.4, 0.9], [1.5, 0.2, -0.8, 0.6]]
ks.append([-sum(k[i] for k in ks) for i in range(4)])    # sum_a k_a = 0
dE = [[Lam[m] * q[n] + Lam[n] * q[m] for n in range(4)] for m in range(4)]
low = lambda k: [eta[i] * k[i] for i in range(4)]
def change(kappas):                           # sum_a kappa_a dE_{mu nu} k^mu k^nu / (q.k)
    return sum(kap * sum(dE[m][n] * low(k)[m] * low(k)[n] for m in range(4) for n in range(4)) / dot(q, k)
               for kap, k in zip(kappas, ks))
kappas = [1.0, 0.7, 1.3, 2.1]                 # unequal couplings
stated = 2 * dot(Lam, [sum(kap * k[i] for kap, k in zip(kappas, ks)) for i in range(4)])
assert abs(stated) > 0.1                      # does not vanish for unequal couplings
near(change(kappas), stated, rel=1e-9)
near(change([1.0] * 4), 0.0, abs=1e-9)        # equal couplings: vanishes by momentum conservation
```

## Why it constrains quantum gravity
A Lorentz-invariant theory with a graviton must couple it universally, with nothing left to choose. A theory without one at low energy must explain why gravity looks as if it had one.

## Sources
1. Cachazo & Strominger 2014, arXiv:1404.4091v2, Sec. 1, Eqs. 1–4. States Weinberg's theorem. **Opened.**
2. McGady & Rodina 2014, arXiv:1311.2938v2, Secs. 1, 5.2, Eq. 5.11: four-particle consistency gives identical graviton couplings. **Opened.**
3. Benincasa & Cachazo 2007, arXiv:0705.4305v2, Secs. I and on spin 2, Eqs. 37–38. **Opened.**
4. Weinberg 1964, Phys. Rev. 135, B1049; 1965, Phys. Rev. 138, B988. Originals. **Not opened**; [2] says they give the equivalence principle and the Einstein equations.
5. Deser 1970, arXiv:gr-qc/0411023v3: self-coupling of linear spin 2 leads to the full Einstein equations. **Opened** in part.

## Assumptions and scope
- Four-dimensional flat space, Poincaré invariance, unitarity, and an S-matrix with a massless spin-2 state and 1/(q·k) poles.
- Leading order in q only. [1] offers evidence for a subleading theorem, checked at tree level.
- [2] and [3] assume massless particles and amplitudes built from three-particle ones ("constructible"). Weinberg's soft argument does not need that (judgment).
- [2] and [3] add that several interacting massless spin-2 species decouple, so one graviton per sector. [3, Eqs. 37–38] shows it at four points for spin-2 particles alone, and notes that the same conclusion was proved off shell by BRST methods (its reference to Boulanger et al. 2000, not opened here). [3] does not itself derive equal couplings.
- Not covered: massive gravitons, curved asymptotics, Lorentz-violating theories, and matter that does not couple to gravity at all.

## How a theory is tested against it
1. Find its low-energy spectrum: is there a massless state of helicity ±2, with no ghosts?
2. Compute soft emission from each kind of matter, including gravitons.
3. Compare the couplings.

- **Pass:** one such state, with equal couplings and the pole above.
- **Fail:** unequal couplings, or a pole with a different form, while claiming exact Lorentz invariance.
- **Not applicable:** no graviton, or no Lorentz-invariant S-matrix; then test against `equivalence-principle` and `gr-limit`.
- **Not enough:** a helicity-2 mode in the linearised spectrum with couplings not computed.

## Caveats
- **Not observed:** no single graviton has been detected. Gravitational waves support massless tensor modes (`graviton-mass`, `gw-speed`), not their quantum nature (judgment).
- **Only the leading coupling:** higher-derivative couplings may differ between particles without affecting the pole.
- **From spin 2 to general relativity:** going from the soft theorem to the full equations needs further assumptions, such as locality and the lowest number of derivatives (judgment).
- **Originals:** [4] was not opened, so the attribution rests on [1]–[3].
