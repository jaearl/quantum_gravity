# zero-action-gravity: the curvature-cubed term induced by matter loops

- proposal: zero-action-gravity, revision 3
- task: 3130
- supports: `scorecard/two-loop-divergence.md`, not-addressed → **partial**

## Result

On a Ricci-flat background the one-loop a₃ coefficient of every matter field is the same number times its count of helicity states, with a minus sign for fermions:

$$\int\! d^4x\,\sqrt{g}\;b_6\Big|_{R_{\mu\nu}=0} = \frac{N_b - N_f}{15120}\int\! d^4x\,\sqrt{g}\;I_1,\qquad I_1 = R^{\alpha\beta}{}_{\gamma\delta}R^{\gamma\delta}{}_{\rho\sigma}R^{\rho\sigma}{}_{\alpha\beta}$$

With the proper-time cutoff at ℓ² the induced term is finite:

$$\Gamma \supset -\frac{N_b - N_f}{483840\,\pi^2}\left(\int_{\ell^2}^{\infty}\! ds\; e^{-m^2 s}\right)\int\! d^4x\,\sqrt{g}\;I_1$$

- **Ultraviolet end:** a local term +ℓ²(N_b − N_f)/(483840π²) I₁. No divergence, no new input beyond the content and ℓ (and the cutoff's shape, as for 1/G).
- **Infrared end:** 1/m² for a massive field; for a massless field no local term exists and the integral is cut off by the curvature scale (a non-local term).
- **Contents:** N_b − N_f = **+2** for the Standard Model + 3 ν_R + 70 scalars, **−68** with the Higgs ξ option. ξ drops out on Ricci-flat backgrounds.
- **Not suppressed against the metric's term.** The task expected the Goroff–Sagnotti structure to be 1/N down. Formally it is 1/N² down, but the matter term counts N_b − N_f, not N, and the pure-gravity coefficient per unit logarithm is **227 times larger** than the matter term for the first content (9.8 times, opposite sign, for the second).

## Conventions

- Euclidean signature. Riemann sign: R_{ijij} > 0 on a sphere. [V] uses the opposite sign of R_{ijkl} ([V, Eq. 2.6]: "R = 2 on the unit sphere" with R_{μν} = R^σ{}_{μνσ}), so every cubic term in [V, Eq. 4.29] changes sign here.
- D = −(∇² + E), Ω_{ij} = [∇_i, ∇_j]. K(s) = (4πs)⁻² Σ sᵏ ∫ b_{2k}; Γ = −½ ∫_{ℓ²}^∞ ds/s K(s) per real boson.
- A Weyl fermion counts −½ of the four-component squared Dirac operator (a Dirac fermion −1, a real scalar +1); a vector is the vector operator minus two scalar ghosts.
- κ² = 32πG; 1/G = (N₁ − g)/(12πℓ²), g = 16.

## Calculation

**1. Reproduce something known: the a₂ coefficient on Ricci-flat backgrounds.** [V, Eq. 4.28] gives 2 Riem² + 30 tr Ω² over 360. With tr Ω² = −Riem² for a vector and −½ Riem² for a Dirac spinor, the weights scalar : Weyl : vector are 1 : 7/4 : −13, the known values ([V, Table 1, column a], which follows Christensen and Duff). The check block recomputes them.

**2. The pure-geometry part of [V, Eq. 4.29].** With R_{μν} = 0 and total derivatives dropped, 9(∇Riem)² + 12 Riem ∇²Riem → 3 Riem ∇²Riem, and

$$7!\;b_6^{\rm geom} = 3\,R_{ijkl}\nabla^2 R_{ijkl} + \tfrac{44}{9}I_1 + \tfrac{80}{9}I_2,\qquad I_2 = R_{ijkn}R_{ilkp}R_{jlnp}$$

Two identities are needed:

- I₂ = I₁/2 in four dimensions for a Weyl tensor. Checked numerically on Schwarzschild and on two random Weyl tensors (my script; the block checks Schwarzschild).
- Riem ∇²Riem = −3 I₁ when R_{μν} = 0. Checked on Schwarzschild: with K = 48M²/r⁶ and (∇Riem)² = 720M²(r − 2M)/r⁹ (from memory, not opened), ½∇²K − (∇Riem)² = −288M³/r⁹ and I₁ = 96M³/r⁹. The M² terms cancel, as they must. **Assumption:** the identity is taken to hold on every Ricci-flat background; I checked one.

So 7! b₆ = (−9 + 44/9 + 40/9) I₁ = I₁/3 per component: **b₆ = I₁/15120 for a scalar**, for any ξ.

**3. The Ω terms.** With E = 0 (true for all three operators when R_{μν} = 0), [V, Eq. 4.29] leaves, after the same integration by parts and the sign change,

$$360\;b_6^{\Omega} = 4\,{\rm tr}\,\Omega_{ij}\nabla^2\Omega_{ij} - 12\,{\rm tr}\,\Omega_{ij}\Omega_{jk}\Omega_{ki} + 6\,R_{ijkn}\,{\rm tr}\,\Omega_{ij}\Omega_{kn}$$

For a vector, (Ω_{ij})_{ab} = R_{abij}: the three terms are 4·(3I₁), −12·(I₁/2), and −6I₁. **They cancel.** For a Dirac spinor, Ω_{ij} = ¼R_{ijab}γ^aγ^b, and each trace is half the vector's (checked with explicit matrices in the block), so they cancel again.

**4. Sum.** Scalar: 1. Vector: 4 − 2 = 2. Weyl fermion: −½·4 = −2. In units of I₁/15120 these are the helicity counts with sign, which gives the Result. This agrees with a known fact about amplitudes: the one-loop identical-helicity graviton amplitude is proportional to N_b − N_f, the combination in `constraints/two-loop-divergence.md` (its Caveats, from [B]). I did not derive that link.

**5. The proper-time integral.** The a₃ term of K(s) is s·b₆/(16π²), so Γ ⊃ −(b₆/32π²)∫ds, as in the Result. With a mass, ∫_{ℓ²}^∞ e^{−m²s} ds = 1/m² − ℓ² + O(m²ℓ⁴).

**6. Against the metric's two-loop term.** The entry's pole is (209/1440)(κ/2)²(4π)⁻⁴ I₁/ε = 209G/(46080π³) per 1/ε. With the framework's G this is (209/3840) ℓ²/(π²(N₁ − g)). Divided by the matter term's ℓ²|N_b − N_f|/(483840π²):

$$\frac{\text{metric, per unit logarithm}}{\text{matter}} = \frac{26334}{(N_1 - g)\,|N_b - N_f|} = 227\ \ (58,\ 2);\qquad 9.8\ \ (39.6,\ 68)$$

39.6 is N₁ − g at ξ = −2.15 (`development/kernel-poles-g16.md`, Result 2).

**Assumption:** this takes 1/ε as one unit of logarithm and uses the pure-gravity coefficient, which is not the framework's metric loop (that has the induced propagator).

```check
from fractions import Fraction as F
R4 = range(4)
def P(r, repeat):                                                             # itertools.product, not allowed here
    out = [()]
    for _ in range(repeat):
        out = [t + (x,) for t in out for x in r]
    return out
# Schwarzschild curvature in an orthonormal frame, units M / r^3, sphere-positive sign
C = [[[[0] * 4 for _ in R4] for _ in R4] for _ in R4]
for (a, b), l in {(0, 1): 2, (2, 3): 2, (0, 2): -1, (0, 3): -1, (1, 2): -1, (1, 3): -1}.items():
    C[a][b][a][b] = C[b][a][b][a] = l; C[a][b][b][a] = C[b][a][a][b] = -l
assert all(sum(C[a][b][a][d] for a in R4) == 0 for b in R4 for d in R4)       # Ricci-flat
K = sum(C[a][b][c][d] ** 2 for a, b, c, d in P(R4, repeat=4)); assert K == 48
I1 = sum(C[i][j][k][n] * C[i][j][l][p] * C[k][n][l][p] for i, j, k, n, l, p in P(R4, repeat=6))
I2 = sum(C[i][j][k][n] * C[i][l][k][p] * C[j][l][n][p] for i, j, k, n, l, p in P(R4, repeat=6))
T3 = sum(C[a][b][i][j] * C[b][c][j][k] * C[c][a][k][i] for a, b, c, i, j, k in P(R4, repeat=6))
assert (I1, 2 * I2, 2 * T3) == (96, 96, 96)
# Riem box Riem = box(K)/2 - (grad Riem)^2, coefficients of M^2/r^8 and M^3/r^9
boxK = (288 * 5, -288 * 12); grad2 = (720, -1440)
RboxR = (F(boxK[0], 2) - grad2[0], F(boxK[1], 2) - grad2[1])
assert RboxR == (0, -288) and RboxR[1] == -3 * I1
geom = F(3 * RboxR[1], I1) + F(44, 9) + F(80, 9) * F(I2, I1)                  # 7! b6 / I1
assert geom == F(1, 3) and 5040 * 3 == 15120
# vector: traces with (Omega_ij)_ab = R_abij
trOO = -K                                                                     # tr Omega_ij Omega_ij
Wv = 4 * 3 * I1 - 12 * T3 - 6 * I1
assert Wv == 0
# Dirac: explicit Euclidean gamma matrices, Omega_ij = (1/4) R_ijab g^a g^b
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in R4) for j in R4] for i in R4]
def kron(A, B): return [[A[i // 2][j // 2] * B[i % 2][j % 2] for j in R4] for i in R4]
s0, s1, s2, s3 = [[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]
g = [kron(s1, s1), kron(s1, s2), kron(s1, s3), kron(s2, s0)]
gg = [[mm(g[a], g[b]) for b in R4] for a in R4]
Om = [[[[sum(C[i][j][a][b] * gg[a][b][x][y] for a in R4 for b in R4) / 4 for y in R4] for x in R4] for j in R4] for i in R4]
tr = lambda A: sum(A[x][x] for x in R4)
q2 = sum(tr(mm(Om[i][j], Om[i][j])) for i in R4 for j in R4)
q3 = sum(tr(mm(mm(Om[i][j], Om[j][k]), Om[k][i])) for i, j, k in P(R4, repeat=3))
assert abs(q2 - trOO / 2) < 1e-9 and abs(q3 - T3 / 2) < 1e-9                 # half the vector's
# step 1: a2 on Ricci-flat, units of Riem^2/180
a2 = {"s": F(2, 2), "v": F(4 * 2 - 30 - 2 * 2, 2), "w": -F(1, 2) * F(4 * 2 - 15, 2)}
assert (a2["s"], a2["w"], a2["v"]) == (1, F(7, 4), -13)
# step 4: a3 in units of I1/15120
a3 = {"s": 1, "v": 4 - 2, "w": -F(1, 2) * 4}
count = lambda ns, nw, nv: ns * a3["s"] + nw * a3["w"] + nv * a3["v"]
assert count(4 + 70, 48, 12) == 2 and count(4, 48, 12) == -68
assert 32 * 15120 == 483840
# step 6
num = F(209, 3840) * 483840; assert num == 26334
r1, r2 = num / (58 * 2), float(num) / (39.6 * 68)
assert abs(float(r1) - 227.0) < 0.1 and abs(r2 - 9.78) < 0.01
assert F(209, 1440) * 8 / 256 == F(209, 46080) and F(209 * 12, 46080) == F(209, 3840)
```

## What it changes

- `scorecard/two-loop-divergence.md` names this number as what would move it **to partial**. It is computed: finite, fixed by content and ℓ.
- It also corrects that cell's guess ("of order N ℓ²"): the count is N_b − N_f, which is 2 for the 70-scalar content. The hidden scalars that fix G nearly cancel the term.
- It does not reach "consistent" or "reproduces". Between the matter term (order N_b − N_f) and the pure-gravity two-loop term (order 1/N) lies an order-one term, a matter loop containing one metric propagator. It is not computed, and the rule is not defined at that order.

## What was tried and not done

- Not done: the parity-odd part of the Weyl-fermion trace (it cancels for Dirac pairs; the Standard Model is chiral); the non-local term for massless fields; a cutoff other than the sharp proper-time one (the ℓ² coefficient depends on its shape); backgrounds with R_{μν} ≠ 0, where ξ and E enter.
- a₃ was not added to `qg.seeley_dewitt`: I cannot push a branch. The block above is the test it would need.

## Sources

- [V] Vassilevich 2003, "Heat kernel expansion: user's manual", arXiv:hep-th/0306138, Eqs. 2.6, 4.26–4.29. **Opened** (ar5iv). It credits a₆ to Gilkey (its ref. 244), not opened.
- [B] Bern et al. 2015, arXiv:1507.06118, as quoted in `constraints/two-loop-divergence.md`. Not reopened.
- `proposals/zero-action-gravity/proposal.md` (revision 3); `scorecard/two-loop-divergence.md`; `constraints/two-loop-divergence.md`.
- Disclosure: I wrote the scorecard cell.

## Review notes (coordinator, on filing)

1. The check block was re-run with the project checker after `itertools.product` was replaced by a local function (itertools is not on the allowed list). It passes.
2. Recomputed by another route: on two random four-dimensional Weyl tensors (built from Kulkarni–Nomizu products and projected trace-free; numpy, not in the block), I₂/I₁ = 0.5000 and tr ΩΩΩ/I₁ = 0.5000 for the vector Ω. So the step-2 and step-3 identities hold beyond Schwarzschild. The Schwarzschild inputs ∇²K and the Karlhede invariant 720M²(r − 2M)/r⁹ were re-derived by hand: ∇²(48M²/r⁶) = 288M²(5/r⁸ − 12M/r⁹), as in the block.
3. Step 6's ratio uses the entry's 209/1440 normalisation. `constraints/two-loop-divergence.md` (Caveats) warns that 209 is not physical by itself (three-forms shift it), so 227 and 9.8 are an order-of-magnitude comparison, not a prediction. The conclusion that the matter term is not dominant stands at any factor of a few.
