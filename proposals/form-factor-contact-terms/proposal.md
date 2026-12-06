# Form-factor gravity with matter is general relativity plus contact terms between stress tensors: the soft factor and light bending

- id: form-factor-contact-terms
- kind: note
- status: speculative
- task: 826 (bears on requirements 10 and 3 of `entire-form-factor-gravity`)

## The idea
`proposals/entire-form-factor-gravity/requirements.md` scores requirement 10 "not met" and names what is missing: "Soft-graviton factors: the argument of `proposals/quadratic-gravity-fakeon/development/soft-factor.md` should carry over since a(0) = 1; not done". Row 3 asks for "any second quantity: light bending at short range".

Both follow from one statement. The field redefinition that removes the form factor from graviton trees [1] does not remove it when matter is present: it turns it into an interaction between two stress tensors, with a kernel analytic at zero momentum. So at tree level the framework is general relativity, minimally coupled, plus contact terms, which have no graviton pole. Hence the soft factor is Weinberg's for every species.

## Assumptions
1. Rules 1 to 3 of `proposals/entire-form-factor-gravity/proposal.md`, F₃ = 0, matter local and minimally coupled. **Assumed.**
2. The action is R + G_μν γ(□) R^μν with γ(□) = (e^{H} − 1)/□, entire [2, Sec. 2]. **From [2].**
3. Tree level throughout. Loops are **not treated** (see "What would kill it").

## Mathematical structure
Conventions: signature (−,+,+,+), κ² = 8πG, a = e^{H} = 1 + γ□, T̄_μν = T_μν − ½g_μν T.

**C1, the redefinition with matter (first order in γ, derived).** [1, Sec. 5] proves: if S′(g) = S(g) + E_i F_ij E_j with E = δS/δg, a redefinition g′ = g + ΔE gives S′(g) = S(g′), so the two have the same tree amplitudes. [1] takes S to be Einstein's action alone, where E ∝ G_μν, and says of matter "which we do not attempt to make here". Take S = S_EH + S_m. Then E^μν = √−g (−G^μν/2κ² + T^μν/2), so on substituting G = κ²T − (2κ²/√−g)E,

$$\frac{1}{2\kappa^2}\int\!\sqrt{-g}\;G_{\mu\nu}\,\gamma(\Box)\,R^{\mu\nu}=\frac{\kappa^2}{2}\int\!\sqrt{-g}\;T_{\mu\nu}\,\gamma(\Box)\,\bar T^{\mu\nu}+(\text{terms with a factor }E).$$

The last terms, linear and quadratic in E, are what a redefinition removes. Left: Einstein's action, the matter action, and 4πG ∫ T γ T̄. (Linearised, the action gives (1 + γ□)G⁽¹⁾ = κ²T, so a = 1 + γ□.)

**C2, the kernel to all orders in γ at order T² (derived).** One-graviton exchange between conserved sources is Einstein's with 1/k² replaced by 1/(k²a) (the proposal's propagator). The difference from Einstein's exchange is

$$S_c=\frac{\kappa^2}{2}\int T_{\mu\nu}\,\frac{\gamma(\Box)}{a(\Box)}\,\bar T^{\mu\nu},\qquad \frac{\gamma}{a}=\frac{1-e^{-H}}{\Box},$$

which agrees with C1 at first order, sign included. Since H is entire and H(0) = 0, the kernel is entire in k²: no pole at k² = 0 or anywhere else.

| class | kernel at small k (units of M) | static contact potential of a point mass |
|---|---|---|
| exponential, H = k² | 1 − k²/2 + … | +(Gm/r) erfc(Mr/2) |
| power law, γ = 3 [3, Eq. 41] | k¹⁴/2 | starts at order (k/M)¹⁶ relative to Newton's |

**C3, the soft factor (argued from C1, C2).** A soft graviton of momentum q can produce 1/(p_i·q) only by attaching to an external line through a vertex that survives on shell. In the redefined variables those vertices are Einstein's minimal ones; the contact terms T(γ/a)T̄ and their covariant completions involve at least two matter stress tensors and carry no massless pole. So

$$M_{n+1}\to\sqrt{8\pi G}\sum_i\frac{\varepsilon_{\mu\nu}p_i^\mu p_i^\nu}{p_i\cdot q}\,M_n$$

for every external species, with M_n the framework's own hard amplitude (which contains H: `form-factor-observable-content`, T3). In the original variables the same follows as in the fakeon file's Step 5: the cubic vertex from GγR contains the linearised Ricci tensor of the nearly on-shell leg, ∝ k² = 2p·q, and the propagator's residue at k² = 0 is 1 because a(0) = 1. The remainder is of relative order (p·q)γ(0): (p·q)/M² for the exponential, (p·q)⁸/M¹⁶ for γ = 3.

**C4, light bending (computed).** Φ = Ψ, so a ray passing a point mass at impact parameter b is deflected by twice the Newtonian angle, α = 2∫∂_bΦ dz. With Φ̃(k) = −4πGm e^{−H}/k²,

$$\alpha(b)=\frac{4Gm}{b}\,g(Mb),\qquad g(x)=x\int_0^\infty J_1(kx)\,e^{-H(k^2)}\,dk .$$

| Mb | 0.5 | 1 | 2 | 3 | 4 | 6 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|
| g, exponential: 1 − e^{−x²/4} | 0.061 | 0.221 | 0.632 | 0.895 | 0.982 | 1.000 | 1.000 | 1.000 |
| g, power law γ = 3 | 0.073 | 0.276 | 0.857 | 1.280 | 1.310 | 0.850 | 1.113 | 0.981 |

The angle is largest at Mb = 2.2 (exponential, 0.32 × 4GmM) and 2.5 (power law, 0.44 × 4GmM). For γ = 3 the bending overshoots Einstein's by 31% at b = 4/M and oscillates, like the potential. The ratio to the bending of a slow particle is Einstein's 2 at every b.

```check
import numpy as np
from scipy import integrate, special
gE = 0.5772156649015329
def eH(k):                                            # e^{-H}, power law gamma = 3, k in units of M
    w = k ** 16
    if w == 0: return 1.0
    return np.exp(-0.5 * (gE + np.log(w) + (special.exp1(w) if w < 600 else 0.0)))
def g(x, V):
    f = lambda k: special.j1(k * x) * V(k) * x
    tot, a = integrate.quad(f, 0, 3, limit=400)[0], 3.0
    for z in [z for z in special.jn_zeros(1, 1500) / x if z > 3]:
        tot += integrate.quad(f, a, z)[0]; a = z
    return tot
for x, ge, gp in ((0.5, 0.061, 0.073), (1, 0.221, 0.276), (2, 0.632, 0.857), (3, 0.895, 1.280),
                  (4, 0.982, 1.310), (6, 1.000, 0.850), (10, 1.000, 1.113), (20, 1.000, 0.981)):
    assert abs(g(x, lambda k: np.exp(-k * k)) - (1 - np.exp(-x * x / 4))) < 1e-6      # closed form
    assert abs(1 - np.exp(-x * x / 4) - ge) < 6e-4 and abs(g(x, eH) - gp) < 6e-4
xs = np.linspace(1.5, 3.5, 21)
assert abs(xs[np.argmax([(1 - np.exp(-x * x / 4)) / x for x in xs])] - 2.2) < 0.11
vp = [g(x, eH) / x for x in xs]
assert abs(xs[np.argmax(vp)] - 2.5) < 0.11 and abs(max(vp) - 0.44) < 0.01 and abs((1 - np.exp(-1.21)) / 2.2 - 0.32) < 0.005
for r in (0.5, 1.0, 2.0, 4.0):                        # contact potential: (2/pi) int sin(kr)(1-e^{-k^2})/k dk -> erfc(r/2)
    I = integrate.quad(lambda k: np.sin(k * r) * np.exp(-k * k) / k, 0, 12, limit=400)[0] * 2 / np.pi
    assert abs((1 - I) - special.erfc(r / 2)) < 1e-7
for k in (0.3, 0.5): assert abs((1 - eH(k)) / k ** 2 / (k ** 14 / 2) - 1) < 1e-3   # kernel k^14/2
# C1 and C2 agree at first order: (1/a - 1)/k^2 = -gamma/a, a = 1 + gamma k^2 (Euclidean)
import sympy as sp
gm, k2 = sp.symbols('gamma k2'); a = 1 + gm * k2
assert sp.simplify((1 / a - 1) / k2 + gm / a) == 0 and sp.series(gm / a, gm, 0, 2).removeO() == gm
# scalar soft identity, exact (signature -,+,+,+ ; e.q = e.e = 0)
rng = np.random.default_rng(1); eta = np.diag([-1.0, 1, 1, 1]); dot = lambda u, v: u @ eta @ v
m = 0.7; pv = rng.normal(size=3); p = np.array([np.sqrt(m * m + pv @ pv), *pv])
q = np.array([1.0, 0, 0, 1.0]) * 1e-3; e = np.array([0, 1, 1j, 0]); pp = p + q
Vv = sum(e[i] * e[j] * (p[i] * pp[j] + p[j] * pp[i]) for i in range(4) for j in range(4))   # trace term drops: e.e = 0
assert abs(Vv / (2 * dot(p, q)) - (e @ eta @ p) ** 2 / dot(p, q)) < 1e-9 * abs(Vv / dot(p, q))
```

## What it has been checked against
- C2 against the proposal's potential: Newton's plus the contact term is −(Gm/r) erf(Mr/2) (check block).
- C1 against C2: same kernel at first order in γ.
- [4, abstract]: in local effective theories "no local operators can modify the subleading soft graviton theorem", and the leading theorem yields "the Einstein equivalence principle" as a consistency condition. The kernels here are analytic, not local; whether [4] covers them was **not checked**.
- Not checked: the covariant completion of S_c beyond order T²; C1 at second order in γ; spin ½ and 1 explicitly (the fakeon file's Steps 3 and 4 use only the minimal vertices, the same here).

## Requirements it meets

| # | Status | Where |
|---|---|---|
| 10 | partly | C3: at tree level the 1/q coupling of the graviton is the same for every species, given a massless pole with a(0) = 1. That matter couples at all, and through one metric, is still put in |
| 3 | partly, one more quantity | C4 |

## How it differs from existing approaches
[1] proves the equivalence for gravitons only and sets matter aside. `form-factor-observable-content` quotes [1]'s abstract and computes one matter exchange. This note extends the redefinition to matter, gives the kernel, and draws the soft factor and the deflection from it. An arXiv abstract search for soft graviton theorems in non-local or infinite-derivative gravity found none.

## What it predicts
1. Light bending by a point mass at b of order 1/M: the table of C4. With M above 0.047 eV, 1/M is below 4.2 μm: not testable now.
2. No violation of the universality of free fall at any range at tree level: every body's source is its stress tensor, in the pole and in the contact term.

## What would kill it
1. A term in the covariant completion of S_c with a single stress tensor and gravitons only: it would add a non-universal 1/q piece.
2. Loops giving the dressed propagator complex poles with different couplings to different species (the poles exist: attacks on `entire-form-factor-gravity` and `form-factor-matter-loops`).
3. The redefinition failing at second order in γ in a way C2 does not capture.

## Derived, argued, assumed
Derived: C1 at first order, C2, C4, the tables. Argued: C3. From sources: the theorem [1], the action [2]. Assumed: 1 and 3.

## Sources
1. Donà, Giaccari, Modesto, Rachwał & Zhu 2015, arXiv:1506.04589. **Opened** (TeX source): abstract, introduction, Sec. 5 (the theorem, its proof, the Jacobian remark).
2. Modesto & Rachwał 2015, arXiv:1503.00261. **Opened** (TeX source): Sec. 2, the action.
3. Modesto 2012, arXiv:1107.2403. **Not opened**; Eq. 41 as used in the proposal's check block.
4. Elvang, Jones & Naculich 2017, arXiv:1611.07534. **Abstract only.**
5. In this repository: `proposals/entire-form-factor-gravity/` (revision 2), `proposals/form-factor-observable-content/proposal.md`, `proposals/quadratic-gravity-fakeon/development/soft-factor.md`. Disclosure: I have attacked `entire-form-factor-gravity`, `form-factor-matter-loops` and `form-factor-horizon-entropy` (pending).
