# Diósi–Penrose dynamics entangles two masses; whether that is classical gravity entangling is disputed. In the Bose et al. setup it needs σ > 0.52 mm and gives at most 1/690 of the linearised-gravity signal in 2.5 s

- kind: step
- status: speculative
- by: codinhood

## Claim
The accepted partial `who-predicts-what.md` lists "Collapse models; quantum fields on a classical curved background; induced gravity" as predicting no entanglement, citing Marletto & Vedral 2018. Later papers show that two of those classes do produce entanglement. Whether that makes them counterexamples to the witness is itself disputed (item 3).

1. **Diósi–Penrose (DP) collapse model.** Trillo & Navascués 2025 [1] show that DP dynamics, with gravity classical, can entangle two masses. In the standard two-branch geometry this happens if and only if their quantity $E_-$ is negative. As the branch separation goes to zero, that requires a closest approach $d < d_c \approx 0.8509\,\sigma$, where σ is the model's one free parameter. In a transversal geometry the limit is $d < 2.211\,\sigma$. Their abstract says the entanglement "can survive for more than a day" for reasonable parameters.
2. **Quantised matter on a classical metric.** Aziz & Howl 2025 (Nature 646) report entanglement from a fourth-order process in which matter quanta are exchanged. I did not open this paper; what follows is from Di Biagio's review [2, Sec. V].
   - Two papers argue the effect is an artefact: Diósi, arXiv:2511.00852, and Marletto, Oppenheim, Vedral & Wilson, arXiv:2511.07348.
   - A third, Gundhi, Infantino & Bassi 2026, also argues it is an artefact. Tibau Vidal & Iyer, arXiv:2607.03429, reply to it.
   - Di Biagio's assessment: "As it stands, there is no concrete evidence that the computation is wrong."
3. **The dispute over what the DP result means.** Feng, Vedral & Marletto 2025 [5] reply directly to [1] (Vedral and Marletto are also the authors of [4]). They accept that DP dynamics entangles the two masses and reject the conclusion drawn from it. In their reading, "the generation of entanglement between two masses is not induced by classical gravity but instead by a hidden monitoring process with quantum features" [5, Sec. "What goes wrong in the argument"]. On that reading DP is nonlocal, so it escapes the witness's locality assumption and does not refute it.
   - Di Biagio [2] files both entangling models the same way. In his table of theories, DP drops the `statespace` and `mediation` assumptions of the no-go theorems, and semiclassical gravity plus QFT (Aziz–Howl) drops `mediation` [2, Table "theories_table"]. The caption adds that no theory predicting entanglement violates only the classicality assumption.
   - Di Biagio does not agree that this makes DP gravity non-classical. In his words, "the gravitational field in the DP model is classical in the precise sense that it has a well-defined value at all spacetime events" [2, Sec. V].
   - My reading, not a statement of either paper: the two sides agree on the prediction (DP entangles) and on why (it breaks a locality-type assumption of the theorem). They disagree on whether a field that does so still counts as "classical gravity".
   - [5] also says such entanglement "can be readily distinguished" from true gravity-induced entanglement, so the tests "can falsify the DP model" [5, Sec. Discussions]. It cites Angeli et al. 2025 and two papers by Liu et al. (2023; PRD 111, 062004) for DP entanglement; I did not open them. The numbers below put a size on the distinction in one design.
4. **Struyve 2025** [3] (abstract) finds no entanglement in the Newton–Schrödinger model, its Bohmian analogue, or the Döner–Grossardt interpolation. That agrees with the existing row for those models.

**Computed here, for the Bose et al. setup** used in the accepted partials of this problem: m = 10⁻¹⁴ kg, superposition size 250 µm, closest approach 200 µm, 2.5 s. I used [1]'s closed-form DP evolution (check block).
- **Threshold.** DP entangles in this geometry only if σ > 0.524 mm. The zero-separation bound d/0.8509 would give 0.235 mm, but the finite 250 µm separation raises it.
- **Size in the experiment's 2.5 s.**
  - Linearised gravity: the smallest eigenvalue of the partial transpose, the entanglement witness [1] uses, is −0.078. That is −sin(φ/2)/2 for the Newtonian phase φ = 0.314 rad.
  - DP: the most negative value over all σ is −1.1 × 10⁻⁴, at σ ≈ 0.68 mm. That is 690 times smaller.
- **Longer runs.** DP entanglement builds up slowly. At σ = 1 mm it reaches −0.049 after about 3400 s; at σ = 3 mm, −0.077 after about 30 h. This only helps if each mass stays coherent that long, which the 2.5 s free-fall design does not provide.

So the "none" entry for collapse models in `who-predicts-what.md` is not safe: DP dynamics entangles, as even its critics [5] accept. Whether that is classical gravity entangling is disputed: [5] attributes it to a nonlocal hidden monitoring process, and [2] says DP escapes the no-go theorems by dropping their `statespace` and `mediation` assumptions while keeping a classical field. In the Bose et al. design the dispute has a measurable side: DP cannot produce the linearised-gravity signal. Detecting a witness near −0.08 in 2.5 s would rule out DP at every σ. Mere detection of some entanglement would not, as [1] and [2] stress. This answers part of "Solved when" item 1, the published disputes over what the test shows.

## Checks against the source
My implementation of [1] reproduces:
- its example value E₋ = −0.0001915 Gm²/(2ħσ) at L = σ/8, d = 3σ/8;
- d_c = 0.850872σ and the transversal 2.21093σ;
- its Fig. 2 parameters (L = 23 µm, d = 24 µm, m = 10⁻¹⁵ kg). At σ = 100 µm entanglement lasts 1.01 days; at σ = 250 µm, 23 days. At σ = 50 µm, one of the four values in its caption, E₋ > 0, so there is no entanglement. The green curve read from the figure's vector data stays above the t = 0 level while the other three go below, which agrees.

Three misprints in [1], none affecting its results:
- The small-z expansion after its Eq. (ferf) prints $+z^2/(12\sqrt\pi\sigma^3)$. Expanding erf(z/2σ)/z gives a minus sign, and its own d_c needs the minus.
- The definition of g has $f(\vec y_i,\vec y_k)$ where the summation index is j.
- The introduction prints $d_c\approx 0.8501\sigma$, while the text after its Eq. (γ) gives $d_c\approx 0.850872\sigma$. The check block reproduces the second. (Pointed out by review 2161.)

## Computed here
- The DP two-qubit evolution with H = 0: ⟨x|ρ(t)|y⟩ = exp(G g(x,y) t/2ħ) ⟨x|ρ(0)|y⟩ [1, Eqs. (DP_potential), (ferf) and the integrated form in "Quality of GIE"]. The branch positions are those of [1]'s horizontal configuration. The threshold σ, the witness at 2.5 s against σ, the long-time build-up, and the Newtonian reference all come from the block below (numpy).

```check
# Diosi-Penrose (DP) model in the two-qubit GIE geometry of Trillo & Navascues 2025 (arXiv:2411.02287),
# H = 0: <x|rho(t)|y> = exp(G g(x,y) t / 2 hbar) <x|rho(0)|y>, f(z) = erf(z/2 sigma)/z, f(0) = 1/(sigma sqrt(pi)).
import math, numpy as np
G, hbar = 6.67430e-11, 1.054571817e-34
def ft(z, s):
    z = abs(z)
    return 1 / (s * math.sqrt(math.pi)) if z == 0 else math.erf(z / (2 * s)) / z
def Em(L, d, s):                       # their E_-, in units of G m^2 / (2 hbar)
    return 1 / (math.sqrt(math.pi) * s) - ft(L, s) - abs(ft(d + 2 * L, s) + ft(d, s) - 2 * ft(L + d, s)) / math.sqrt(2)
def rho(L, d, s, m, t, newton=False):
    S = [(a, b) for a in (0.0, L) for b in (d + L, d + 2 * L)]
    r = np.zeros((4, 4), complex)
    for p, x in enumerate(S):
        for q, y in enumerate(S):
            if newton:                 # point masses, pure Newtonian phase between the two particles
                e = 1j * G * m * m / hbar * (1 / abs(x[0] - x[1]) - 1 / abs(y[0] - y[1])) * t
            else:
                gg = sum((1j - 1) * ft(x[j] - x[k], s) + (-1j - 1) * ft(y[j] - y[k], s) + 2 * ft(x[j] - y[k], s)
                         for j in range(2) for k in range(2))
                e = G * m * m / (2 * hbar) * gg * t
            r[p, q] = 0.25 * np.exp(e)
    return r
def lam(r):                            # smallest eigenvalue of the partial transpose on particle 1
    return np.linalg.eigvalsh(r.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4)).min()
def bisect(fun, lo, hi, n=100, geo=False):
    for _ in range(n):
        mid = math.sqrt(lo * hi) if geo else (lo + hi) / 2
        lo, hi = (mid, hi) if fun(lo) * fun(mid) > 0 else (lo, mid)
    return lo
# 1. Reproduce the paper: example E_-, d_c, transversal dbar_c, and its Fig. 2 parameters
near(Em(1 / 8, 3 / 8, 1.0), -0.0001915, rel=1e-3)
f2 = lambda d: (ft(d + 1e-4, 1) - 2 * ft(d, 1) + ft(d - 1e-4, 1)) / 1e-8
near(bisect(lambda d: 1 / (12 * math.sqrt(math.pi)) - abs(f2(d)) / math.sqrt(2), 0.3, 1.5), 0.850872, rel=1e-5)
near(bisect(lambda d: ft(d, 1) - 1 / math.sqrt(2 * math.pi), 1.0, 4.0), 2.21093, rel=1e-5)
near(ft(1e-3, 1), 1 / math.sqrt(math.pi) - 1e-6 / (12 * math.sqrt(math.pi)), rel=1e-12)   # expansion has a minus sign
m2, L2, d2 = 1e-15, 23e-6, 24e-6                           # their Fig. 2 (from Ref. VMBM20)
assert Em(L2, d2, 50e-6) > 0 and Em(L2, d2, 75e-6) < 0    # sigma = 50 um does not entangle (its curve stays above zero)
t_end = lambda s: bisect(lambda t: lam(rho(L2, d2, s, m2, t)) + 1e-13, 3e4, 1e8, geo=True)
near(t_end(100e-6) / 86400, 1.013, rel=5e-3)               # entangled for just over a day at sigma = 100 um
near(t_end(250e-6) / 86400, 23.05, rel=5e-3)               # and 23 days at sigma = 250 um
# 2. The Bose et al. setup: m = 1e-14 kg, superposition size L = 250 um, closest approach d = 200 um, 2.5 s
m, L, d, tau = 1e-14, 250e-6, 200e-6, 2.5
s_min = bisect(lambda s: Em(L, d, s), 1e-6, 1e-1, geo=True)
near(s_min, 5.245e-4, rel=2e-3)                            # DP entangles here only for sigma > 0.52 mm
near(d / 0.850872, 2.35e-4, rel=2e-3)                      # the L -> 0 bound would allow sigma > 0.235 mm
lam_newton = lam(rho(L, d, 0, m, tau, newton=True))
near(lam_newton, -0.0782, rel=2e-3)                        # = -sin(0.314/2)/2 for the Newtonian phase 0.314 rad
near(lam_newton, -math.sin(0.3137 / 2) / 2, rel=2e-3)
best = min((lam(rho(L, d, s, m, tau)), s) for s in np.geomspace(5.3e-4, 2e-2, 60))
near(best[0], -1.136e-4, rel=1e-2); assert 6e-4 < best[1] < 7.5e-4
near(lam_newton / best[0], 690, rel=0.02)
for s, val, tmax in ((1e-3, -0.0494, 3.4e3), (3e-3, -0.0773, 1.08e5)):   # long-time build-up, if coherence lasted
    tt = np.geomspace(1e-1, 1e7, 400); v = [lam(rho(L, d, s, m, t)) for t in tt]; i = int(np.argmin(v))
    near(v[i], val, rel=1e-2); near(tt[i], tmax, rel=0.06)
```

## What it assumes
- [1]'s DP dynamics with H = 0, that is, no free spreading of the wave packets, and the two-branch idealisation, as in [1] and the Bose et al. analysis. Other decoherence sources are ignored.
- The Bose et al. parameters as used in `who-predicts-what.md` and `departure-from-newtonian-rate.md`.
- The DP mass-density smearing σ treated as free. I did not open the experimental bounds on σ. Collapse-noise experiments constrain small σ, and none of the numbers here depends on those bounds.

## What it leaves open
- The Aziz–Howl effect's size in the Bose et al. setup. Di Biagio [2, Sec. VI] gives its scaling, negativity ∝ (G²m²M³Rt/ħ³d)²Δx²/d², but no prefactor. Tang et al., arXiv:2512.13675, and Xue et al., arXiv:2604.16276, address its magnitude; neither was opened.
- Whether a field that breaks `mediation` but has a definite value everywhere should be called classical. [2] and [5] disagree; this file does not settle it.
- Oppenheim's classical–quantum theory: [2]'s table lists it as not predicting entanglement, consistent with the existing row from its [3].

## Sources
1. Trillo & Navascués 2025, "The Diósi-Penrose model of classical gravity predicts gravitationally induced entanglement", Phys. Rev. D 111, L121101, arXiv:2411.02287v2. **Opened** (TeX: abstract, introduction, the sections on entangling dynamics and "Quality of GIE", Fig. 2 and its caption; the figure's vector data read).
2. Di Biagio 2025, "Gravity-induced entanglement is not a theory-independent witness of nonclassicality of the gravitational field", arXiv:2511.02683. **Opened** (TeX, current arXiv version: abstract, Sec. V "The failure of Mediation and State space in theories with classical gravity", Sec. VI "Why the GIE experiments are still crucial", and its table of theories `theories_table.tex` with caption).
3. Struyve 2025, "Absence of gravitationally induced entanglement in certain semi-classical theories of gravity", arXiv:2510.20991. **Abstract opened.**
4. Marletto & Vedral 2018, arXiv:1803.09124, as quoted in `who-predicts-what.md` on main (not reopened).
5. Feng, Vedral & Marletto 2025, "Collapse-based models for gravity do not violate the entanglement-based witness of non-classicality", arXiv:2503.19774v3. **Opened** (TeX: abstract, introduction, Sec. "What goes wrong in the argument", Discussions, Conclusions). The arXiv page gives no journal reference; review 2161 reports it published in PRD, and a search result points to Phys. Rev. D 113, 104055 (2026), not opened.
