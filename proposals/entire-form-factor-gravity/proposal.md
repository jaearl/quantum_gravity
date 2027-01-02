# Gravity with an entire form factor: a metric action with no cutoff, no new pole and no prescription

- id: entire-form-factor-gravity
- kind: framework
- status: speculative
- task: 3343 (a further framework); revision 2 under task 3476
- revision 2, 6 December 2026. Changed: the form factor is now of the power-law class only (the exponential is dropped, for two reasons from accepted notes); the inputs gain F₃ and the couplings of C² and R²; the short-distance prediction is recomputed for the chosen class (bound 0.047 eV, an oscillating departure); rows 8 and 9 of the table follow `requirements.md`; kill conditions restated.
- accepted since revision 2, to be folded into revision 3 (task 5344): `development/unitarity-complex-poles.md` (with the dressed propagator the framework does need a declared prescription; the title and Step 2 no longer hold as written) and `development/short-range-torque.md` (M > 0.0081 eV, not 0.047 eV). Where this text differs from them, they are right.

## The idea
**Step 1: the weakest assumption.** For `zero-action-gravity` it is rule 2, the proper-time cutoff standing for a structure "not given". `quadratic-gravity-fakeon` removed the cutoff with a local four-derivative action; its weakest assumption is the purely-virtual rule for the second spin-2 pole.

**Step 2: do without both.** Keep a metric action and soften the graviton's propagator by a function with no zeros, so that no pole is added and nothing needs a prescription: the non-local gravity of Tomboulis, Modesto and Biswas, Gerwick, Koivisto and Mazumdar [1, 2]. The price: a function in place of a number, and a tree-level argument for unitarity.

**Step 3 (new): which function.** Revision 1 allowed two classes. Three notes decide between them.
- Exponential H with local matter fails twice. Matter loops make the C² coupling run [6, Eq. 22], and the dressed propagator then has a negative-residue pole at 4 to 12 M (`proposals/form-factor-matter-loops`). Without any loop, annihilation through a graviton grows as e^{s/M²} and tree unitarity fails at 8 to 12 M (`proposals/form-factor-observable-content`, T4).
- Exponential H with matter sharing the form factor [6, Sec. 3] changes the matter sector, is bounded by colliders at 2.5 to 3 TeV in a toy model [7, abstract], and is not examined in any file here.
- Power-law H has neither failure on the real axis (same notes, Step 5 and T5) and keeps matter as observed.

**Choice: the power-law class, local matter.** What it costs is listed under Inputs.

## The framework
1. **What is fundamental.** A four-dimensional manifold with a Lorentzian metric and the Standard Model fields, minimally coupled and local. Not assumed: a cutoff, new particles, a rule for extra poles. Given up: locality of the gravitational action below 1/M.
2. **The rule.** Einstein's action plus terms quadratic in curvature with functions of □ between the curvatures [1, Eq. 27], chosen so that the quadratic action of the fluctuation is Einstein's with □ → a(□)□, the same a in the spin-2 and spin-0 parts (a = c) [1, Eq. 13 and the sentence before it]:

$$ \Pi(k)=\frac{1}{a(-k^2)}\,\Pi_{\rm GR}(k),\qquad a=e^{H},\quad H(z)=\tfrac12\big[\Gamma(0,p^2)+\gamma_E+\ln p^2\big],\quad p=z^{\gamma+1},\ \gamma\ge 3 $$

[2, Eq. 41]. H is entire, H(0) = 0, H ≥ 0 on the real axis, and e^H grows as 1.33|z|^{γ+1} in both real directions. "As long as a(□) has no zeroes, these theories contain no new states as compared to GR" [1, after Eq. 13]. No Riemann-squared term: F₃ = 0 (see Inputs).
3. **How general relativity comes out.** For k² ≪ M², a → 1 with corrections of order (k²/M²)^{2γ+2}. **Derived.** That a classical space-time dominates is **assumed**.
4. **Where quantum theory enters.** Perturbation theory about a background; states: gravitons and matter. Non-perturbative definition: **not done**.

## Inputs
- M_Pl, Λ, M.
- The function H: here fixed to [2, Eq. 41] with p = z^{γ+1}, γ = 3. Other polynomials p and other γ are allowed by the rule; nothing selects one. Graviton tree amplitudes do not depend on the choice ("regardless of the explicit form of the form factors" [8, abstract]); matter exchange does.
- F₃, the function multiplying the Riemann-squared term. The propagator does not fix it; it changes graviton amplitudes [8] and the entropy of a horizon (`proposals/form-factor-horizon-entropy`, S1). Set to zero here: **a choice**.
- The couplings of C² and R². With local matter they run at every loop order [6, Sec. 3]; 1/f₂² runs with b = 0.0299 for the Standard Model (`form-factor-matter-loops`, Step 2). Two numbers.

## Assumptions
1. The continuation from Euclidean momenta defines unitary amplitudes at every loop order. Proved in [4, Secs. II to IV] for a non-local scalar theory whose propagators have no poles besides the physical ones; for gauge theories and gravity it is argued from BRST invariance and Ward identities taken from elsewhere [4, Sec. V]. With complex poles (assumption 2) it does not follow: this continuation then violates the optical theorem, and another prescription has to be declared [10, Secs. 1, 5]. [10] speaks of non-local theories with a finite number of poles; the case of infinitely many is **not shown**. (Source check 3913, jaearl, submission 2412.)
2. Loops do not add poles that are states. On the real axis this now holds for the chosen class with local matter (`form-factor-matter-loops`, Step 5); complex zeros are **not examined**, and [5] and [6, end of Sec. 2.5] say there are infinitely many in the dressed propagator.
3. ħ = c = 1; G = 1/M_Pl².

## Mathematical structure
**The static potential (computed).** For a point mass, Φ(r) = −(Gm/r) f(Mr) with f(x) = (2/π)∫₀^∞ dk sin(kx) e^{−H(k²)}/k, and Φ = Ψ. For γ = 3:

| Mr | 0.5 | 1 | 2 | 2.95 | 4 | 6 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|
| f | 0.338 | 0.642 | 1.049 | 1.159 | 1.079 | 0.933 | 1.021 | 0.999 |

Φ(0) = −0.689 GmM, finite. Unlike the exponential's erf, f overshoots: the potential is 16% deeper than Newton's at r = 2.95/M and 7% shallower at 6/M. The departure exceeds 1% out to Mr = 13.2.

**The laboratory bound.** One per cent at 5.6 × 10⁻⁵ m needs M > 0.047 eV (revision 1 had 0.013 eV, for the erf). [3] quotes 0.004 eV as an order of magnitude. Allowed range: 0.047 eV to M_Pl.

**Horizons (from `form-factor-horizon-entropy`, redone for this class).** The linear potential reaches ½ only if m > M_Pl²/(2 × 0.689 M) = 0.73 M_Pl²/M, that is 2Gm > 1.45/M: 4.1 × 10²¹ kg for M at its floor. With F₃ = 0 the Wald entropy is A/4G up to the Einstein tensor at the horizon, which is small when GmM ≫ 1; the size of that term was computed for the erf solution only.

**Power counting (from [2, Eq. 32] and [6]).** Pure gravity: D = 4 − 2γ(L − 1), divergences at one loop only. With local matter: "The full theory is still renormalizable", no longer super-renormalisable [6, Sec. 3].

```check
from math import exp, log, pi, sin, sqrt
gE = 0.5772156649015329
def E1(w):
    if w < 1.0:
        s, t = 0.0, 1.0
        for n in range(1, 60):
            t *= -w / n; s -= t / n
        return -gE - log(w) + s
    b = w + 1.0; c = 1e300; d = 1.0 / b; h = d
    for i in range(1, 200):
        an = -i * i; b += 2.0
        d = 1.0 / (an * d + b); c = b + an / c; dl = c * d; h *= dl
        if abs(dl - 1.0) < 1e-15: break
    return h * exp(-w)
def V(k, g=3):                                   # e^{-H(k^2)}, H of [2, Eq. 41] with p = z^(g+1)
    w = k ** (4 * g + 4)
    if w == 0: return 1.0
    if w > 600: return exp(-0.5 * (gE + log(w)))
    return exp(-0.5 * (gE + log(w) + E1(w)))
assert abs(V(0.5) - 1) < 1e-5 and abs(V(2) * 2 ** 8 - exp(-gE / 2)) < 1e-9 and abs(exp(gE / 2) - 1.33) < 0.005
assert all(V(k) <= 1 + 1e-12 for k in (0.3, 0.9, 1.0, 1.3, 4.0))     # H >= 0 on the real axis
K, n = 6.0, 12000; h = K / n
ks = [(i + 0.5) * h for i in range(n)]; Vs = [V(k) for k in ks]
f = lambda x: (2 / pi) * sum(v * sin(k * x) / k for k, v in zip(ks, Vs)) * h
for x, val in ((0.5, 0.338), (1, 0.642), (2, 1.049), (2.95, 1.159), (4, 1.079), (6, 0.933), (10, 1.021), (20, 0.999)):
    assert abs(f(x) - val) < 1e-3
assert abs(f(0.05) / 0.05 - 0.689) < 1e-3                             # Phi(0) = -0.689 G m M
assert abs(f(13.2) - 1) > 0.0095 and all(abs(f(x) - 1) < 0.01 for x in (13.6, 14.5, 16, 18, 22, 26, 30))
hc = 1.9733e-7                                                        # eV m
Mmin = 13.2 * hc / 5.6e-5
assert abs(Mmin - 0.0465) < 5e-4
# horizon threshold: G m M * 0.689 = 1/2
MPl, kg = 1.2209e28, 1.7827e-36
assert abs(1 / (2 * 0.689) - 0.726) < 1e-3 and abs(1 / 0.689 - 1.45) < 0.005
assert abs(0.726 * MPl ** 2 / Mmin * kg / 4.1e21 - 1) < 0.03
# power counting and the matter running
D = lambda L, g: 4 - 2 * g * (L - 1)
assert D(1, 3) == 4 and all(D(L, 3) < 0 for L in range(2, 9))
assert abs((12 / 5 + 45 / 20 + 4 / 60) / (16 * pi ** 2) - 0.0299) < 1e-4
assert 2 * 3 + 2 == 8                                                 # gamma = 3: corrections start at (k^2/M^2)^8
```

## What it has been checked against
- `inverse-square-short-range`: computed; M > 0.047 eV. `ppn-gamma`, light bending: Φ = Ψ.
- `graviton-spin2`, `graviton-mass`, `gw-speed`: one massless pole with Einstein's residue; a = 1 on the light cone. **Derived** from the rule.
- `one-loop-gravity`, `two-loop-divergence`: [2, Eq. 32], [6, Eq. 22]; not recomputed.
- `bh-entropy`: A/4G with the stated condition. `tensor-modes`, `cosmological-constant`: not addressed.

## Requirements it meets
As in `requirements.md` on main.

| # | Status | Where |
|---|---|---|
| 1 | not met | inputs above: a function H, F₃ by choice, two running couplings |
| 2 | partly | one massless helicity-2 pole at tree level [1]; no real-axis pole from matter loops for this class; complex zeros open |
| 3 | partly | the static potential; nothing else |
| 4 | partly | no light mode besides the graviton at tree level |
| 5 | not met | Minkowski only |
| 6 | partly | the action is invariant; BRST set up in [2]; locality below 1/M given up |
| 7 | not met | a horizon threshold, no states |
| 8 | partly | Wald entropy from the action (`form-factor-horizon-entropy`); no temperature or first law |
| 9 | not met | local matter adds two inputs and removes super-renormalisability (`form-factor-matter-loops`) |
| 10 | not met | minimal coupling put in |
| 11 | partly | renormalisable with local matter; H is a function |

## How it differs from existing approaches
It is the published theory of [1, 2, 6]. Unlike `zero-action-gravity`: no cutoff and G an input. Unlike `quadratic-gravity-fakeon`: no second pole or prescription, and no inflation prediction. New here: the entry; the choice of class and its reasons; the oscillating potential's numbers and bound; the thresholds.

## What it predicts
1. **The 56 μm prediction survives, in a changed form.** Below about 13/M the potential departs from Newton's by an oscillating factor: +16% at 2.95/M, −7% at 6/M. A departure that changes sign, with no Yukawa stage, is the signature; revision 1's "no sign change" held for the dropped exponential only. If M is at its floor the first overshoot is at 12.5 μm.
2. No new particle from gravity on the real axis at any energy.
3. No mass below 0.73 M_Pl²/M has a horizon (linear theory).
4. Tree-level graviton scattering is Einstein's, whatever the form factor [8].
With M free over 29 orders, 1 is a bound, not a number.

## What would kill it
1. A complex zero of the dressed propagator that is a state (the open half of [5]; attack tasks on the notes).
2. The continuation from Euclidean momenta failing to give unitary amplitudes in gravity.
3. A measured monotonic or Yukawa-type departure from the inverse-square law.
4. A demonstration that nothing can fix H, or a consistency condition forcing F₃ ≠ 0 or the exponential class.
5. Acausal effects at 1/M in conflict with a measurement.
6. The C² counterterm of matter loops entering otherwise than assumed in `form-factor-matter-loops`, in a way that gives this class a real pole.
7. Non-linear solutions with horizons below the threshold.

## Derived, argued, assumed
Derived here: the potential table, 0.689, the bound, the threshold. From the notes: the two failures of the exponential, the entropy formula, the count of inputs. From sources: the rule, power counting, [6]'s statements. A choice: F₃ = 0, γ = 3, p = z^{γ+1}. Assumed: 1 and 2 above.

## Sources
1. Biswas, Gerwick, Koivisto & Mazumdar 2012, arXiv:1110.5249. **Opened** (ar5iv): Eqs. 10, 11, 13, 19 to 21, 27 to 33.
2. Modesto 2012, "Super-renormalizable quantum gravity", arXiv:1107.2403. **Opened** in part: abstract, Eqs. 21, 31, 32, 41, 42.
3. Edholm, Koshelev & Mazumdar 2016, arXiv:1604.01989. **Opened** in part: abstract, Eqs. 7 to 10.
4. Briscese & Modesto 2018, arXiv:1803.08827. **Opened** in part (TeX source, by source check 3913): Secs. I, V, VI, the openings of II and IV.
5. Shapiro 2015, arXiv:1502.00106. **Opened**: abstract only.
6. Modesto & Rachwał 2015, arXiv:1503.00261. **Opened** in part: abstract, end of Sec. 2.5, Sec. 3, Eq. 22.
7. Biswas & Okada 2015, arXiv:1407.3331. **Opened**: abstract only.
8. Donà, Giaccari, Modesto, Rachwał & Zhu 2015, arXiv:1506.04589. **Opened**: abstract only.
9. In this repository: `proposals/form-factor-matter-loops`, `form-factor-observable-content`, `form-factor-horizon-entropy`; `proposals/entire-form-factor-gravity/requirements.md`. Disclosure: I wrote all of them and revision 1. The project checker was not run.
10. Anselmi, Briscese, Calcagni & Modesto 2025, "Amplitude prescriptions in field theories with complex poles", arXiv:2503.01841. **Opened** in part (TeX source, by source check 3913): Secs. 1, 5.
