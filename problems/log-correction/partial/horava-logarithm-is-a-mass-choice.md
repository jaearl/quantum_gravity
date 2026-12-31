# Hořava–Lifshitz gravity: the Kehagias–Sfetsos logarithm is classical and depends on which mass enters the first law

- kind: step
- status: speculative
- by: codinhood

## Claim
Hořava–Lifshitz gravity has one published logarithm for an asymptotically flat, Schwarzschild-like hole. It is S = A/4 + (π/ω) ln(A/4) for the Kehagias–Sfetsos (KS) black hole (λ = 1, softly broken detailed balance, parameter ω of dimension 2), first obtained by Castillo & Larrañaga [9] (as πr₊² + 4πα ln r₊ with α = 1/(2ω) and S₀ = 0) and written in this form by Myung [2, Eq. 28] with S₀ = (π/ω) ln π. It is not a microstate count, and it cannot be set against Sen's Euclidean coefficient (212/45 for pure gravity), for three reasons:

1. **The order in ħ is different.** With ħ restored, the coefficient is π/(ωħ) (π/(ωℓ_P²) with G = c = 1). It scales as ħ⁻¹, like the area term, so it is a classical deformation of the area law. Sen's coefficient is ħ⁰ (one loop). Wang et al. make the same point. Numerically the two coincide only when ωℓ_P² = 45π/212 = 0.667, and that is a coincidence of parameters, not a match.
2. **The coefficient depends on a convention.** It comes from integrating dS = dm/T with m the integration constant of the KS metric. Use instead Wang et al.'s redefined mass M (their Eq. 325), which for α = 3π/8 is Myung's later ADM mass. Then dM/T = 2πr₊ dr₊ exactly, for every α: the entropy is A/4 and the logarithm is zero. The two masses differ by M − m = 1/(2ωr₊) − 1/(4ω²r₊³) + …. That 1/(ωr₊) difference is the whole logarithm: (dm − dM)/T = (2π/(ωr₊)) dr₊ = (π/ω) d ln A. So the published Hořava values are π/ω or 0, depending on whether m or M is held to be the energy.
3. **Pradhan's reported failure is a bookkeeping error.** Pradhan (2016) reports that the first law and the Smarr–Gibbs–Duhem relation fail for the KS hole. This comes from pairing S = A/4 with the mass m and the Hawking temperature. With m fixed as the energy, T dS_BH/dm = ωr₊²/(1 + ωr₊²), and the missing fraction 1/(ωr₊²) is exactly what the logarithm supplies. Pradhan's Smarr residual (5ωr₊² + 2)/(8ωr₊(1 + ωr₊²)) is reproduced here. It comes from two things: the Hawking T is used where his own "Effective surface tension" is needed (4𝒯 = T(1 + 1/(ωr₊²))), and the ω term gets weight +1 where its length dimension requires −2. With his own 𝒯 and the dimensional weight, m = 2𝒯A − 2Φ_ω ω holds identically. With Myung's logarithmic entropy and dimensional weights, the relation picks up exactly πT/ω: m/2 − TS + Φ_ω ω = πT/ω. That is the Euler-scaling trace of the logarithm itself, since S(λr₊, ω/λ²) = λ²S + (π/ω)λ² ln λ².

No paper read here counts Hořava microstates, or computes a one-loop (ħ⁰) logarithm for this hole. The Hořava row of this problem therefore stays "no count". The one published logarithm is classical and convention-dependent.

## Read in the source
- Kehagias & Sfetsos 2009 [1], Sec. 3 (Eq. 3.5 and the lines after it): f = N² = 1 + ωr² − √(r(ω²r³ + 4ωM)) at λ = 1, with ω = 16μ²/κ², ω of dimension 2 and M of dimension −1. Horizons r± = M(1 ± √(1 − 1/(2ωM²))); "The conventional GR arises when" ωM² ≫ 1.
- Myung 2009 [2], Sec. 3: M(r₊) = (1 + 2ωr₊²)/(4ωr₊) and T = (2ωr₊² − 1)/(8πr₊(ωr₊² + 1)), both from his earlier paper [7, Sec. 2]. From dM = TdS he gets S = π[r₊² + (1/ω) ln r₊²] + S₀, and with S₀ = (π/ω) ln π, Eq. 28: S = A/4 + (π/ω) ln[A/4], with G = 1. Abstract: the entropy is found "by using the first law of thermodynamics". In the Discussion he declines to read it as evidence that the GUP underlies Hořava's construction, while still claiming a duality with the GUP-corrected Schwarzschild entropy: it "does not represent a definite signal that the GUP is a underlying principle of Ho\v{r}ava construction" (the misspelling and macro are as printed).
- Wang, Jing, Ding & Chen 2010 [3]: Eq. 105 is the same entropy, and their objection in Sec. 1 to dm = TdS is that "it should be modified with a work term". Eq. 316 gives m = 2TS + (1 + 4ωr₊²)/(4ωr₊(1 + ωr₊²)) with S = A/4. Eqs. 318–319 treat ω as a state variable, and Eq. 325 gives the new mass M = r₊/2 − (3/(4√ω)) arctan(r₊√ω) + α/√ω, "the same as the mass" of Myung's ADM paper [5] for α = 3π/8. Eq. ad1 restores ħ: S = A/(4ħ) + (π/(ωħ)) log r₊² + S₀, and "it is inappropriate for one to view the logarithmic term as a higher order quantum correction". Their Sec. IV brick-wall entropy equals A/4 only after a cutoff choice (δ/(ε(ε + δ)) = 90β), so it fixes nothing; it is recorded here, not used.
- Pradhan 2016 [4]: abstract, the first law and Smarr–Gibbs–Duhem relations "not hold for this BH". It works with entropy A/4 (Eq. etpks). Eqs. M16–M17 give 𝒯 = ∂𝓜/∂𝒜 and Φ^ω = −1/(4ω²r±) (Eq. M18), and Eq. sgd1 gives the residual 𝓜/2 − TS − Φ^ω ω/2 = (2 + 5ωr²)/(8ωr(1 + ωr²)).

## Computed here
Derived (sympy, then the numerical check below), in units G = c = ħ = 1:
- f(r₊) = 0 with m(r₊) = (1 + 2ωr₊²)/(4ωr₊), using √(ω²r₊⁴ + 2ωr₊² + 1) = 1 + ωr₊². T = f′(r₊)/4π reproduces Myung's T exactly.
- dm/(T dr₊) = 2πr₊ + 2π/(ωr₊). Its integral is πr₊² + (π/ω) ln r₊², which differs from Myung's printed form only by the constant −(π/ω) ln π (his S₀). So the ln A coefficient is π/ω.
- Wang et al.'s M: dM/(T dr₊) = 2πr₊ identically in α, so S = A/4 with no logarithm. Their Eq. 316 is an identity. At large r₊, M − m = 1/(2ωr₊) − 1/(4ω²r₊³) + O(r₊⁻⁵) for α = 3π/8.
- Pradhan: M16 is an identity. 4𝒯/T = 1 + 1/(ωr₊²). His residual (sgd1) is reproduced. m − 2𝒯A + 2Φ_ω ω = 0 identically. m/2 − T·(A/4) + Φ_ω ω = πT/ω. With Myung's S and Φ_ω taken at fixed S, m/2 − TS + Φ_ω ω = πT/ω as well.
- Coincidence value: π/ω = 212/45 at ω = 45π/212 = 0.6668 (Planck units).

Argued (not derived): the ħ⁻¹ order, from T = ħκ/2π with m and r₊ classical lengths and ω a classical coupling. Wang et al.'s Eq. ad1 states the same.

```check
import math
pi = math.pi
def m_(r, w): return (1 + 2*w*r*r)/(4*w*r)
def f_(r, w, m): return 1 + w*r*r - math.sqrt(r*(w*w*r**3 + 4*w*m))
def T_(r, w): return (2*w*r*r - 1)/(8*pi*r*(w*r*r + 1))
def Mw_(r, w, a): return r/2 - 3/(4*math.sqrt(w))*math.atan(r*math.sqrt(w)) + a/math.sqrt(w)
def S_my(r, w): return pi*r*r + (pi/w)*math.log(pi*r*r)
h = 1e-6
for (r, w) in [(1.3, 1.0), (2.0, 0.7), (5.0, 3.0), (40.0, 0.05)]:
    m = m_(r, w)
    assert abs(f_(r, w, m)) < 1e-9                                # horizon
    fp = (f_(r + h, w, m) - f_(r - h, w, m))/(2*h)
    assert near(fp/(4*pi), T_(r, w), rel=1e-6)                     # Myung's T
    dm = (m_(r + h, w) - m_(r - h, w))/(2*h)
    dS = (S_my(r + h, w) - S_my(r - h, w))/(2*h)
    assert near(dm/T_(r, w), dS, rel=1e-6)                         # first law with m gives the log entropy
    assert near(dS, 2*pi*r + 2*pi/(w*r), rel=1e-6)
    for a in [3*pi/8, 0.2, 2.0]:
        dM = (Mw_(r + h, w, a) - Mw_(r - h, w, a))/(2*h)
        assert near(dM/T_(r, w), 2*pi*r, rel=1e-6)                 # Wang's mass: S = A/4, no log
    assert near(m, 2*T_(r, w)*pi*r*r + (1 + 4*w*r*r)/(4*w*r*(1 + w*r*r)), rel=1e-12)  # Wang Eq. 316
    assert near((dm - dM)/T_(r, w), 2*pi/(w*r), rel=1e-5)          # the log is the mass difference
    A = 4*pi*r*r
    assert near(m*m, A/(16*pi) + pi/(4*w*w*A) + 1/(4*w), rel=1e-12)  # Pradhan M16
    tau = dm/(8*pi*r)
    Phi = -1/(4*w*w*r)                                              # Pradhan M18
    assert near((m_(r, w + h) - m_(r, w - h))/(2*h), Phi, rel=1e-6)
    assert near(4*tau/T_(r, w), 1 + 1/(w*r*r), rel=1e-6)
    assert near(m/2 - T_(r, w)*pi*r*r - Phi*w/2, (5*w*r*r + 2)/(8*w*r*(1 + w*r*r)), rel=1e-12)  # sgd1
    assert abs(m - 2*tau*A + 2*Phi*w) < 1e-6*m                      # exact Euler relation
    assert near(m/2 - T_(r, w)*pi*r*r + Phi*w, pi*T_(r, w)/w, rel=1e-12)
    # Myung's S with Phi at fixed S
    dSdw = (S_my(r, w + h) - S_my(r, w - h))/(2*h)
    PhiS = Phi - dm*dSdw/dS
    assert near(m/2 - T_(r, w)*S_my(r, w) + PhiS*w, pi*T_(r, w)/w, rel=1e-5)
# large-r difference M - m at alpha = 3 pi/8
w = 1.0
for r in [30.0, 100.0]:
    assert near(Mw_(r, w, 3*pi/8) - m_(r, w), 1/(2*w*r) - 1/(4*w*w*r**3), rel=1e-4)
assert near(45*pi/212, 0.6668, rel=1e-4)
```

## What it assumes
- The KS metric of [1] (λ = 1; the lapse is N(r), so non-projectable; detailed balance broken by μ⁴R). Whether this theory has a consistent general-relativity limit is disputed (`survey/horava-lifshitz/gr-limit.md`).
- Thermodynamics at the Killing horizon with T = f′/4π. In Hořava gravity the causal boundary may instead be a universal horizon (`survey/horava-lifshitz/bh-entropy.md` [2]–[5]). Nothing here addresses it.
- ω treated as a constant coupling (item 1) or as a state variable (Wang et al., Pradhan). Which mass is the physical energy is not settled by a derivation. Myung [5] (Secs. 1, 5, 6) argues, by analogy with Einstein–Born–Infeld black holes and isolated horizons, for the area law with the horizon mass (α = 0) or the ADM mass (α = 3π/8). But [5] also identifies m, the 1/r coefficient, with the quasilocal energy at infinity (Sec. 5), and [5]'s ADM mass comes from the first law with S = A/4 assumed, not from the asymptotic metric, so it is no evidence for S = A/4 (source check 5111, submission 2515, and its review 2599).

## What it leaves open
- A Wald or Hamiltonian entropy for the KS hole. Myung [7] (end of Sec. 3) obtains no entropy, and says the Wald or entropy-function formalism "may be applied to the Ho\v{r}ava-Lifshitz action", which has R² and R_ijR^ij terms. He applies neither. It would decide between π/ω and 0 without choosing a mass by hand.
- Any ħ⁰ logarithm in Hořava gravity: a one-loop Euclidean computation with the theory's anisotropic graviton (and its extra scalar for λ ≠ 1). This is what would compare with Sen.
- Liu & Lu [6] get the same π/α ln(A/4) from tunnelling with self-gravitation (abstract only). If their energy is m, it is item 2's first convention, not an independent derivation; their text was not opened.
- Cai, Cao & Ohta's curved-horizon logarithm (`survey/horava-lifshitz/bh-entropy.md` [1], Eq. 47) is for asymptotically AdS-like holes and is not redone here.

## Sources
1. Kehagias & Sfetsos 2009, "The black hole and FRW geometries of non-relativistic gravity", arXiv:0905.0477 (TeX e-print horava10.tex). **Opened** (Sec. 3, "The black hole solution": Eq. 3.5 to the horizon condition).
2. Myung 2009/2010, "Entropy of black holes in the deformed Hořava-Lifshitz gravity", arXiv:0908.4132 (TeX e-print), PLB 684, 158. **Opened** (abstract, Secs. 3–5).
3. Wang, Jing, Ding & Chen 2010, "First laws of thermodynamics in IR Modified Hǒrava-Lifshitz gravity", arXiv:0912.4832 (TeX e-print). **Opened** (whole text: Secs. 1, 3, 4, conclusion).
4. Pradhan 2016, arXiv:1605.01186 (TeX e-print). **Opened** (abstract, Sec. 2 with its Smarr subsection: Eqs. hl–hl3, etpks, M9, M14–M18, sgd1).
5. Myung 2010, "ADM mass and quasilocal energy of black hole in the deformed Hořava-Lifshitz gravity", arXiv:0912.3305, PLB 685, 318. **Opened** (whole TeX, by source check 5111).
6. Liu & Lu 2011, "Logarithmic Entropy of Kehagias-Sfetsos black hole with Self-gravitation in Asymptotically Flat IR Modified Horava Gravity", arXiv:1107.5878. Abstract only.
7. Myung 2009, "Thermodynamics of black holes in the deformed Hořava-Lifshitz gravity", arXiv:0905.0957 (TeX e-print). **Opened** (end of Sec. 3, the Wald remark).
8. Sen 2012, arXiv:1205.0971, Eq. 1.2 (212/45). **Not opened this run**; used as checked in `partial/sen-coefficient-by-size.md`.
9. Castillo & Larrañaga 2009, "Entropy for Black Holes in the Deformed Horava-Lifshitz Gravity", arXiv:0906.4380. **Opened** (TeX: the entropy integral and S₀ = 0), added from source check 5106.
