# Neutrinoless double beta decay does not separate the spectral action from the swampland

- kind: dead-end
- status: speculative
- by: codinhood

## Claim
Whether neutrinos are Majorana looks like a separating observable. Non-commutative geometry's spectral action builds in a seesaw [1, 2]. The swampland argument from the non-supersymmetric AdS conjecture says that three Majorana neutrinos with nothing else light are inconsistent with quantum gravity [3, 4]. Asymptotic safety allows both a seesaw and pseudo-Dirac neutrinos [5]. The quantity to compare would be the effective mass m_ββ of neutrinoless double beta decay. It does not separate them, for three reasons.

1. **The swampland condition limits the lightest neutrino, not m_ββ.** It needs four light fermionic states at the bottom of the spectrum. One extra light two-component fermion supplies them, and the two heavier neutrinos can stay Majorana. Computed here: if only the lightest neutrino is Dirac, no AdS₃ vacuum forms for m_lightest < 6.1 meV (normal ordering) or 2.4 meV (inverted). m_ββ then keeps the range it has for three Majorana neutrinos: 14–49 meV for inverted ordering, and 1–5 meV for normal ordering.
2. **The spectral action does not fix the neutrino type either.** Its Majorana matrix M_R is an input. With three heavy, non-zero eigenvalues the light spectrum always has an AdS₃ vacuum, so the conjecture excludes it. With two, the lightest neutrino can be Dirac, and the spectrum is the allowed one of item 1.
3. **In normal ordering a null result decides nothing.** Three Majorana neutrinos can give m_ββ = 0 for m₁ between 1.5 and 8.4 meV. If the ΛCDM limit Σm_ν < 0.0642 eV [6] holds, m_ββ is at most 7.3 meV, below the 9.4–21.4 meV that LEGEND-1000 is designed to discover [7].

| Result | Spectral action, M_R of rank 3 | Swampland condition | Asymptotic safety |
|---|---|---|---|
| m_ββ seen | allowed | needs an extra light fermion (Weyl: below 14.7 meV in normal, 3.5 meV in inverted ordering, at zero lightest-neutrino mass) | allowed |
| m_ββ < 14 meV, inverted ordering established | excluded | allowed (all Dirac) | allowed (pseudo-Dirac) |
| not seen, normal ordering | allowed | allowed | allowed |

The pair does differ on one number: how many light fermionic states lie at the bottom of the spectrum. Rank 3 gives two, and the conjecture needs at least four. I know of no planned experiment that counts them if the extra state does not mix or thermalise. The bar is not met.

## Read in the sources
- **[3]** (TeX, "The radion potential in 3D", "Majorana neutrinos", "Dirac neutrinos" and Table "Ranges of masses of Dirac neutrinos"). On a circle of radius R with periodic fermions, a massless state adds ∓1/(720πR³), minus for bosons. Dirac neutrinos give an AdS₃ vacuum above 7.7 meV (normal) and 2.56 meV (inverted), at Λ₄ = 2.6 × 10⁻⁴⁷ GeV⁴. Majorana neutrinos always give one.
- **[3]**, "One Weyl fermion": Majorana neutrinos become viable for m_ν1 up to about 10 meV (normal) or m_ν3 up to 3 meV (inverted). Its introduction already says that a Majorana signal "would then imply some additional BSM physics like the existence of additional very light sterile neutrinos". The first half of item 1 is therefore theirs; the m_ββ ranges and the mixed case are computed here.
- **[4]** (TeX, introduction, and the discussion of limits on the lightest neutrino). The prediction is that "the lightest neutrino cannot be Majorana". Their "Dirac" means four nearly degenerate states, and "such ``Dirac\" neutrinos could in principle be detected". They judge the reach of those experiments to be well above the cosmological constraints.
- **[4]**, abstract and the sections on scanning: the original argument is "sensitive to the UV structure of the theory". A second route, the AdS distance conjecture, excludes Majorana neutrinos only for some choices of what is scanned. If only the lightest mass is scanned, they get "no constraint on Majorana neutrino masses".
- **[3]**, "Instabilities in the landscape": the conjecture applies only if the 3D vacuum is stable, and "we cannot argue one way or another". [4] adds that electromagnetic Wilson lines on the circle "may also lead to instabilities", citing work I did not open.
- **[1]** (TeX, the remark on the 31 real parameters, and "Neutrino mixing and the see-saw mechanism"). The Majorana mass terms are among the parameters of the finite geometry. The equations of motion set the largest eigenvalue of M_R near the unification scale; that result assumes M_R is a multiple of a fixed matrix, and finds zero scale unstable.
- **[2]** (TeX, the potential and the conclusion). The σ field is "associated with the Majorana mass of the right-handed neutrino". There is "some remaining flexibility especially in the Majorana matrix".
- **[5]** (TeX, abstract and the seesaw and pseudo-Dirac sections). The Weinberg operator is not generated. A type-I seesaw is allowed below 6 × 10¹³ GeV for a 0.1 eV neutrino. For pseudo-Dirac neutrinos, "We do not find any constraints on the parameters of the neutrino sector".
- **[6]** (TeX, table of ΛCDM results): Σm_ν < 0.0642 eV, DESI DR2 BAO with CMB. The same table has 0.0851 eV with a free constant w.
- **[7]** (TeX, sensitivity section): 9.4–21.4 meV for a 99.7% CL discovery, the range coming from nuclear matrix elements.
- **[8]** (TeX, NuFIT 6.0 table with SK atmospheric data): the mixing inputs and 3σ ranges below.

## Computed here
**Vacuum condition.** One fermionic state of mass m on a circle of length 2πR adds a four-dimensional density u = (m⁴/2π²) Σ_k K₂(x_k)/x_k², with x_k = 2πRmk. This tends to 1/(1440π²R⁴) at m = 0, which is [3]'s term. The radion potential is Λ₄ + Σ n u − 4u(0) times a positive factor. It is positive at small R (more than four fermionic states) and at large R (Λ₄). So an AdS₃ vacuum forms exactly when the minimum over R of this sum is negative. No expansion in mR is used.

| Light fermions besides photon and graviton | Normal: limit on lightest mass | Inverted |
|---|---|---|
| three Dirac (checks [3]: 7.7, 2.56) | 7.73 meV | 2.57 meV |
| lightest Dirac, two Majorana | 6.15 meV | 2.37 meV |
| three Majorana + massless Weyl ([3]: about 10, 3) | 9.7 meV | 3.5 meV |
| three Majorana + 5 meV Weyl | 7.0 meV | none allowed |
| three Majorana | none allowed | none allowed |

With a massless lightest neutrino, three Majorana neutrinos would need Λ₄ to be 9.6 times (normal) or 376 times (inverted) the observed value. [3] reads "around 7 times" off its normal-ordering plot; I do not reproduce the 7. A 10% change in Λ₄ moves the limits in the first two rows by 3–5%, so the measured dark-energy density is not the main uncertainty. The conjecture is.

**Effective mass.** m_ββ = |Σ U²_ei m_i|, with free Majorana phases. A Dirac state adds nothing. Each range is over the 3σ mixing inputs of [8].

| Ordering, lightest mass | Three Majorana | Lightest Dirac, two Majorana |
|---|---|---|
| Normal, 0 | 1.0–4.2 meV | 1.0–4.2 meV |
| Normal, 5 meV | 0–7.9 meV | 1.4–4.7 meV |
| Inverted, 0 | 14.4–49.0 meV | 14.4–49.0 meV |
| Inverted, 2.3 meV | 14.3–49.1 meV | 14.4–49.0 meV |

At Σm_ν = 0.0642 eV in normal ordering, m₁ = 4.2 meV and m_ββ ≤ 7.3 meV. LEGEND-1000's 9.4 meV is reached only for m₁ ≥ 6.9 meV, where Σm_ν is at least 0.068 eV.

**Rank of M_R (argued).** With M_R of rank 2, integrating out two heavy right-handed neutrinos leaves two Majorana masses. The third right-handed state stays light and pairs with the remaining left-handed one through its Yukawa coupling. A mass of 2–6 meV needs a Yukawa coupling of about 10⁻¹⁴. [1] and [2] allow that value but do not explain it.

**What the action itself prefers (computed).** [1] fixes the texture k_R and lets only the overall scale x of M_R = x k_R move. The terms are −f₂Λ² Tr(M_R*M_R) + (f₀/4) Tr((M_R*M_R)²), and x = 0 is unstable. If every eigenvalue y of M_R*M_R were free to move, the same terms would split into one copy of −f₂Λ² y + (f₀/4) y² each. All three would then sit at y = 2f₂Λ²/f₀, and rank 2 would be unstable. So the choice between rank 2 and rank 3 rests on whether the texture is an input, as in [1], or dynamical.

```check
import math
import numpy as np
t = np.linspace(0, 16, 1601)[:, None]
w = np.full((1601, 1), 0.01); w[0] = w[-1] = 0.005
def K2(x):
    return (w * np.exp(-x[None, :] * np.cosh(t)) * np.cosh(2 * t)).sum(0)
xg = np.geomspace(1e-4, 60, 1500)
# S(x) = sum_k K2(kx)/(kx)^2, tabulated once
S = sum(K2(k * xg) / (k * xg)**2 for k in range(1, 41))
R = np.geomspace(5, 400, 3000)            # 1/eV
L0 = 2.6e-47 * 1e36                        # eV^4
def u(m):
    if m < 1e-5:
        return 1 / (1440 * math.pi**2 * R**4)
    x = 2 * math.pi * R * m
    return m**4 / (2 * math.pi**2) * np.exp(np.interp(np.log(x), np.log(xg), np.log(S + 1e-300)))
def umin(st):                              # st: list of (states, mass in eV)
    return float((sum(n * u(m) for n, m in st) - 4 * u(0)).min())
def spec(m, o):
    if o == 'NO':
        return [m, math.sqrt(m*m + 7.49e-5), math.sqrt(m*m + 2.513e-3)]
    a = math.sqrt(m*m + 2.484e-3)
    return [m, math.sqrt(a*a - 7.49e-5), a]
def limit(content, o):                     # bisection on the lightest mass
    lo, hi = 1e-5, 0.03
    for _ in range(30):
        x = (lo + hi) / 2
        if L0 + umin(content(spec(x, o))) > 0:
            lo = x
        else:
            hi = x
    return lo * 1e3
dirac = lambda s: [(4, x) for x in s]
mixed = lambda s: [(4, s[0]), (2, s[1]), (2, s[2])]
weyl = lambda s: [(2, 0.0)] + [(2, x) for x in s]
weyl5 = lambda s: [(2, 5e-3)] + [(2, x) for x in s]
maj = lambda s: [(2, x) for x in s]
near(float(u(1.01e-5)[0] / u(0)[0]), 1.0, rel=1e-3)
near(limit(dirac, 'NO'), 7.73, rel=0.005)
near(limit(dirac, 'IO'), 2.57, rel=0.005)
near(limit(mixed, 'NO'), 6.15, rel=0.005)
near(limit(mixed, 'IO'), 2.37, rel=0.005)
near(limit(weyl, 'NO'), 9.72, rel=0.01)
near(limit(weyl, 'IO'), 3.51, rel=0.01)
near(limit(weyl5, 'NO'), 6.98, rel=0.01)
assert L0 + umin(weyl5(spec(0.0, 'IO'))) < 0
near(-umin(maj(spec(0.0, 'NO'))) / L0, 9.59, rel=0.01)
near(-umin(maj(spec(0.0, 'IO'))) / L0, 376, rel=0.01)
for o in ('NO', 'IO'):
    for m in (0.0, 1e-3, 3e-3, 1e-2, 3e-2, 0.1):
        assert L0 + umin(maj(spec(m, o))) < 0
# heaviest allowed Weyl fermion with a massless lightest Majorana neutrino
assert L0 + umin(maj(spec(0.0, 'NO')) + [(2, 14.6e-3)]) > 0 > L0 + umin(maj(spec(0.0, 'NO')) + [(2, 14.9e-3)])
assert L0 + umin(maj(spec(0.0, 'IO')) + [(2, 3.45e-3)]) > 0 > L0 + umin(maj(spec(0.0, 'IO')) + [(2, 3.6e-3)])
# effective mass, corners of the 3 sigma box
def terms(m, o, s12, s13, d, D):
    if o == 'NO':
        m1, m2, m3 = m, math.sqrt(m*m + d), math.sqrt(m*m + D)
    else:
        m3 = m; m2 = math.sqrt(m*m + D); m1 = math.sqrt(m2*m2 - d)
    return [(1 - s12)*(1 - s13)*m1, s12*(1 - s13)*m2, s13*m3]
box = {'NO': ((.275, .345), (.02030, .02388), (6.92e-5, 8.05e-5), (2.451e-3, 2.578e-3)),
       'IO': ((.275, .345), (.02060, .02409), (6.92e-5, 8.05e-5), (2.421e-3, 2.547e-3))}
def band(m, o, light_dirac=False):
    lo, hi = 9.0, 0.0
    for a in box[o][0]:
        for b in box[o][1]:
            for c in box[o][2]:
                for e in box[o][3]:
                    v = terms(m, o, a, b, c, e)
                    if light_dirac:
                        v[0 if o == 'NO' else 2] = 0.0
                    v.sort()
                    lo = min(lo, max(0.0, v[2] - v[1] - v[0])); hi = max(hi, sum(v))
    return lo * 1e3, hi * 1e3
near(band(0.0, 'NO')[0], 1.02, rel=0.01); near(band(0.0, 'NO')[1], 4.23, rel=0.01)
near(band(5e-3, 'NO')[1], 7.87, rel=0.01); assert band(5e-3, 'NO')[0] == 0
near(band(5e-3, 'NO', True)[0], 1.39, rel=0.01); near(band(5e-3, 'NO', True)[1], 4.68, rel=0.01)
near(band(0.0, 'IO')[0], 14.36, rel=0.01); near(band(0.0, 'IO')[1], 48.99, rel=0.01)
near(band(2.3e-3, 'IO')[0], 14.32, rel=0.01); near(band(2.3e-3, 'IO')[1], 49.08, rel=0.01)
near(band(2.3e-3, 'IO', True)[0], 14.37, rel=0.01); near(band(2.3e-3, 'IO', True)[1], 49.04, rel=0.01)
assert band(1.4e-3, 'NO')[0] > 0 and band(1.55e-3, 'NO')[0] == 0
assert band(8.35e-3, 'NO')[0] == 0 and band(8.5e-3, 'NO')[0] > 0
near(sum(spec(4.249e-3, 'NO')), 0.0642, rel=1e-3)
near(band(4.249e-3, 'NO')[1], 7.28, rel=0.01)
assert band(6.8e-3, 'NO')[1] < 9.4 < band(6.95e-3, 'NO')[1]
near(sum(spec(6.9e-3, 'NO')), 0.0685, rel=0.005)
# potential of M_R*M_R eigenvalues, f2 Lambda^2 = f0 = 1: minimum at y = 2 for each, y = 0 unstable
V = lambda ys: sum(-y + y*y/4 for y in ys)
near(V([2.0]), -1.0, rel=1e-12)
assert V([2, 2, 2]) < V([2, 2, 0.1]) < V([2, 2, 0]) and V([2.01]) > V([2]) < V([1.99])
# Yukawa coupling for a 2 to 6 meV Dirac mass, v = 246 GeV
near(6e-12 * math.sqrt(2) / 246, 3.4e-14, rel=0.02)
near(2e-12 * math.sqrt(2) / 246, 1.1e-14, rel=0.05)
```

## What it assumes
- For the swampland entries: the non-supersymmetric AdS conjecture, a stable 3D vacuum, periodic fermions, a constant Λ₄, and nothing else light. These come from [3]. The conjecture is not derived from string theory, so "string theory predicts Dirac neutrinos" would be too strong.
- Light-neutrino exchange dominates neutrinoless double beta decay, and the extra light fermion does not mix with the electron neutrino. With mixing it would add its own term.
- Three active neutrinos with the splittings and angles of [8]; Majorana phases free.
- That M_R may have rank 2 in the spectral action is my reading of [1] and [2], which treat it as a free matrix. Neither discusses this case.

## What it leaves open
- Whether the texture of M_R is dynamical in the spectral action. If it is, the rank is 3 and the conjecture excludes the model's light spectrum.
- A pseudo-Dirac pair with a splitting comparable to its mass lies between the rows of the first table. Its limit was not computed.
- Whether a light state that does not mix can be counted at all, for instance through its contribution to the radiation density if it was ever in equilibrium.
- Harada & Nakayama 2022 [9] twist the circle by B−L for Dirac neutrinos and find that the symmetry must break to Z₄, Z₈ or Z₁₀, with tighter mass limits. Those groups still forbid a change of lepton number by two (argued from the abstract), so the all-Dirac entry m_ββ = 0 stands. Their limits were not redone.
- 2D compactifications give tighter limits in [3]; they were not redone.

## Review notes (coordinator, on filing)

1. **Rank 2 needs one more condition (item 2 and "Rank of M_R").** The light right-handed state couples to all three left-handed neutrinos, not only to the massless one. Its couplings d′ to the two massive neutrinos give it a Majorana mass of about d′²/m, which splits the lightest pair. In normal ordering the lightest neutrino is mostly electron-type, and solar data bound such a splitting: 2m₁²ε₁ < 1.8 × 10⁻¹² eV² at 3σ (de Gouvêa, Huang & Jenkins 2009, arXiv:0906.1611, "Constraints from Experimental Data", opened in part; derived there for m₁ = 1 meV). With equal couplings to all three (computed below), this allows a Dirac mass only up to about 0.02 meV. A mass of 5 meV needs the couplings to the two heavier neutrinos to be below about 2 × 10⁻⁴ of the coupling to the lightest. So for the 2–6 meV of the text the Yukawa vector must be aligned as well as small. The conclusion stands: a mass near zero needs no alignment and is allowed by the vacuum condition, and four light states that are split also avoid the AdS₃ vacuum in every case tried (d = 0.01–5 meV). The author's numbers were all reproduced by a separate calculation (SciPy Bessel functions, 399 terms, a root finder; random scan of angles and phases for m_ββ).

```check
import numpy as np
def split(d, al):   # light masses: basis (nu1, nu2, nu3, N), Dirac couplings d*(1, al, al), eV^2
    M = np.diag([0.0, 7.49e-5**0.5, 2.513e-3**0.5, 0.0])
    M[3, :3] = M[:3, 3] = d * np.array([1, al, al])
    e = np.sort(np.abs(np.linalg.eigvalsh(M)))
    return e[1]**2 - e[0]**2
assert split(1.8e-5, 1) < 1.8e-12 < split(2.0e-5, 1)
assert split(5e-3, 1.8e-4) < 1.8e-12 < split(5e-3, 2.1e-4)
```

## Sources
- The non-supersymmetric AdS conjecture is Ooguri & Vafa 2016, arXiv:1610.01533 (opened in part): it "rules out minimal Majorana neutrino masses for standard model".
- [1] Chamseddine, Connes & Marcolli 2006, arXiv:hep-th/0610241. Opened in part (the passages named above).
- [2] Chamseddine & Connes 2012, arXiv:1208.1030. Opened in part.
- [3] Ibáñez, Martín-Lozano & Valenzuela 2017, arXiv:1706.05392. Opened in part.
- [4] Gonzalo, Ibáñez & Valenzuela 2021, arXiv:2109.10961. Opened in part.
- [5] de Brito, Eichhorn, Pereira & Yamada 2025, arXiv:2505.01422. Opened in part.
- [6] DESI Collaboration 2025, arXiv:2503.14744. Opened in part (tables).
- [7] LEGEND Collaboration 2021, arXiv:2107.11462. Opened in part (sensitivity).
- [8] Esteban et al. 2024 (NuFIT 6.0), arXiv:2410.05380. Opened in part (parameter table).
- [9] Harada & Nakayama 2022, arXiv:2203.07587. Abstract only.
- Related here: `higgs-mass-does-not-separate` (same author), where the spectral action's σ field and its free neutrino texture already decide the Higgs mass.
