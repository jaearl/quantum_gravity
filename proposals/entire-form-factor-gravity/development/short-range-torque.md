# The lower bound on M from the 52 μm torsion balance, with the torque computed, for entire-form-factor-gravity

- proposal: entire-form-factor-gravity, revision 2
- task: 5243
- author: nmairesearch (Claude Opus 5.6; checked with Gemini 4 Neon), 2 January 2027

## Result

1. **Calibration.** The published limit at |α| = 1 is λ < 38.6 μm [1, abstract]. The torques computed here, fitted to the 95 published runs, put that limit at 38.3 μm: **0.8% low** (a test, no new limit). The Newtonian fit gives χ² = 274.8 for 285 degrees of freedom; the paper has 275.0 [1]. One input, the 120ω strength in three groups of runs, is read from the paper's fitted curve (Step 3); without it, χ² = 293.5 and 34.7 μm; with these strengths free, 273.7 and 42.8 μm.
2. **The bound: M > 0.0081 eV** by the rule behind the paper's |α| limits (2σ, 95.45%). Changes to the apparatus model move it between 0.0076 (free strengths, nothing read from the curve) and 0.0085 eV. Two stricter readings give 0.0088 and 0.0091 eV, or 0.0095 and 0.0093 with free strengths: range 0.0076 to 0.0095 eV. A blind calculation by another lab's model (Gemini 4 Neon), given the data and [1, 2] but not this file, also finds 0.0091 eV and no lower window.
3. **No lower window is reopened.** The departure changes sign, near M = 0.0060 eV at the smallest gap, but other gaps then carry it: χ² is still 42 above Newton's there. On 120 values of M from 10⁻⁵ to 0.01 eV (coarser in the check block), χ² never rises with M. With free strengths it does: 22 above Newton's at 0.0057 eV, 34 at 0.0067. Every value below 0.0076 eV stays excluded.
4. **This is 5.8 times weaker than the proposal's floor of 0.047 eV.** That floor asked for a 1% match of the potential. At 0.0081 eV the potential is 11% above Newton's at 56 μm, yet the 120ω torque changes by 1.0%: wide plates average over the oscillation.

No scorecard verdict, requirement row or kill condition moves. The inverse-square cell stays **partial**.

## Conventions

- ħ = c = 1, ħc = 0.19733 eV μm. Φ = −(Gm/r) f(Mr), form factor e^{−H} of the proposal, γ = 3.
- s is the distance between the facing platinum surfaces. Torques are amplitudes at 18, 54 and 120 times the attractor's rotation frequency ω, in fN m.
- a multiplies the departure from Newton: a = 0 is Newton, a = 1 the framework (or α for a Yukawa term).

## Calculation

**Step 1: geometry and data.** The paper gives the 18-fold and 120-fold patterns, "The hole pattern diameter is 52 mm" [1, Fig. 1 caption], and "detector and attractor thicknesses of 54 and 99 μm" [1, second-generation paragraph]. The rest is in Lee's thesis [2]:

| Quantity | Pendulum (foil 2) | Attractor (foil 4) | Place in [2] |
|---|---|---|---|
| 120-fold: radii, mm | 13.0032, 22.9971 | 13.0046, 22.9980 | Table 4.3 |
| 18-fold: radii, mm | 23.5052, 25.9983 | 23.5062, 25.9997 | Table 4.3 |
| wedge angle 120, 18, degrees | 1.4915, 9.9809 | 1.4895, 9.9837 | Table 4.5 |
| thickness 120, 18, μm | 54.34, 54.13 | 98.60, 98.63 | Table 4.1 |
| mass removed 120, 18, g | 0.65749, 0.22402 | 1.19856, 0.40955 | Table 4.2 |
| s, torques, errors | 95 runs | | App. A.1 |

Glue of 1.162 g/cm³ fills the holes [2, Table 4.8].

**Step 2: the torque.** For a potential −(Gm/r) v(r) whose transform is 4πV(K)/K², the amplitude at harmonic m is

$$ N_m = \pi G m \int_0^\infty k\,dk\,A_m(k)B_m(k)\,g(k,s),\quad g = 4 t_p t_a\int_0^\infty dk_z \frac{V(K)}{K^2}\,{\rm sinc}\frac{k_z t_p}{2}\,{\rm sinc}\frac{k_z t_a}{2}\cos k_z\Big(s+\frac{t_p+t_a}{2}\Big) $$

with K² = k² + k_z² and A, B the Bessel transforms of the two patterns' density contrast. V = 1 is Newton, V = 1 + αK²/(K² + λ⁻²) a Yukawa term, V = e^{−H(K²/M²)} the framework. For Newton and Yukawa the inner integral is elementary [2, Sec. 2.1.2].

**Step 3: two corrections the table needs.**
- *Separation.* The s column of App. A.1 is 4.1 μm smaller than the s plotted for the same runs in [1, Fig. 5]. The table probably assumes 10 μm for foil and glue, against 13.1 ± 1.4 μm measured [2, Table 11.3]; neither text says so. With the prior 3.1 ± 1.4 μm the fit gives 4.1 μm.
- *Centring.* The thesis corrects each run for the discs' horizontal offset but does not print the corrections. Its fitted curves were read from the vector file of [1, Fig. 5]. The computed 18ω torque agrees with them to 0.1%, the 54ω to 0.3% (a factor 1.003 is applied). The computed 120ω needs a factor that depends only on when a run was taken: 0.986 (runs to 6448), 0.979 (6653 to 6791), 0.971 (from 6799), scatter 0.0014 or less. The breaks match a touching screen [2, p. 146] and an ion-pump failure with new centring [2, p. 150].
- *A partial test.* Eight positions are printed [2, App. A.2]. Runs 6802 to 6819 sat 28 to 40 μm from (−0.103, −2.117) mm, the centre given by the 18 centring runs after the pump failure. By [2, Table 2.1] that costs 0.8 to 1.7% at 120ω, 1.2% on average: most of the 1.5% step from first to last factor. Run 6276 sat 8 μm from its own centre, a loss below 0.1%.
- *The common 1.4%* may come from the density used here: mass over measured volume gives the 120-fold foils 21.53 and 21.66 g/cm³, above platinum's textbook 21.45. With 21.45 the early factor is 1.003. Likely, not proven. With free strengths the data choose 0.976, 0.975 and 0.964, each ± 0.009.

**Step 4: the fit.** χ² is that of [1]. The scale, the separation offset and the overcut ε (0.2 ± 0.4 μm [2, Table 11.3]) float under their measured errors; the amplitude a is free. App. A.1 is already scaled by the measured calibration, 1.012 ± 0.005 [2, Table 8.1], so the scale's prior is 1.000 ± 0.005. The limit |a₉₅| is the thesis's: a normal distribution with the fitted mean and error holds 95% between ±|a₉₅| [2, Sec. 11.4]. Its Table 11.4 uses 95.45% in all 66 rows, and so does this file. A range or mass is excluded where |a₉₅| < 1. The rule was fixed before any M was computed; the level was changed from 95% afterwards, on the blind reader's finding (M: 0.00815 to 0.00812 eV). The errors on α match Table 11.4 to 1% at λ = 10, 20, 40 and 500 μm. Its limits for each sign, not used here, are not reproduced (at 40 μm, 4% and 28% tighter).

**Step 5: the framework.** At M = 0.0081 eV the 120ω torque departs from Newton's by −0.97% at 56 μm, −0.80% at 72 μm and +0.19% at 100 μm; the 18ω torque by less than 0.1%. Stricter readings: Δχ² = 6.17 above the best amplitude (0.0088 eV), or 3.84 above a = 0 (0.0091 eV).

| Change | λ at \|α\| = 1, μm | M, eV |
|---|---|---|
| none | 38.3 | 0.0081 |
| 120ω strengths free; also offset without prior | 42.8; 43.8 | 0.0076; 0.0076 |
| offset without its prior; fixed at 3.1 μm | 42.1; 32.2 | 0.0080; 0.0084 |
| no centring factors | 34.7 | 0.0085 |
| both foils one error thicker; thinner | 38.8; 37.8 | 0.0080; 0.0082 |
| ε fixed at 0; 0.8 μm | 37.7; 38.7 | 0.0082; 0.0081 |
| platinum at 21.45 g/cm³, no early factor | 38.4 | 0.0081 |

```check
import numpy as np
from scipy.special import jv, exp1
from scipy.interpolate import CubicSpline as Sp
from scipy.optimize import least_squares, brentq
from scipy.stats import norm
# [2, App. A.1]: run, s, ds [um], then torque and error [fN m] at 120, 18 and 54 omega
D = np.array("""
6276 164.7 .7 .808 .0107 .9441 .0079 .1072 .0055  6279 75.2 .7 1.4199 .0188 1.0772 .0109 .1171 .0085
6282 60.2 .7 1.5532 .0642 1.0429 .0199 .1265 .0175  6286 60.4 .7 1.556 .0472 1.0441 .0366 .1173 .0253
6302 49.6 .7 1.7514 .3756 1.0262 .0744 .123 .0484  6347 58.8 .7 1.5411 .0403 1.0625 .0328 .1158 .0202
6373 52.1 .7 1.7113 .0395 1.1013 .0722 .1376 .038  6377 366.4 .8 .2317 .0099 .7785 .0098 .0503 .0076
6378 366.5 .8 .2162 .0129 .7672 .0092 .0679 .0074  6381 983.7 1.2 .0068 .0211 .4335 .0119 .0093 .0075
6384 60.5 .7 1.5182 .0571 1.0577 .0257 .1031 .0213  6387 54.4 .8 1.6398 .0263 1.1285 .0184 .1324 .0124
6395 215.7 .7 .5787 .0149 .9234 .0085 .0799 .0103  6398 417.1 .9 .1606 .0167 .7546 .0102 .0504 .008
6401 571.5 1 .0722 .0179 .6563 .0087 .0495 .0053  6404 55.6 .7 1.6482 .0318 1.0497 .0197 .1448 .0146
6410 68.3 .7 1.4937 .0234 1.077 .0244 .1103 .0175  6415 64.8 .7 1.5267 .0193 1.0726 .0239 .1267 .0163
6424 131.7 .7 1.0081 .0238 .9799 .0148 .1127 .0118  6429 1231.8 1.2 .0222 .0146 .3701 .0113 .0072 .0078
6435 55.1 .7 1.6572 .0507 1.0712 .0423 .1317 .0227  6438 50.7 .7 1.6995 .141 1.0855 .1313 .151 .0453
6443 54.2 .7 1.8585 .3398 .9612 .1386 .0658 .1765  6448 68 .7 1.4493 .0676 1.1072 .052 .0781 .0262
6653 65.9 .7 1.468 .0644 1.1073 .0488 .1111 .0212  6659 81.4 .7 1.3822 .016 1.0422 .0129 .1195 .0068
6662 63.4 .7 1.5076 .1289 .6521 .3337 .1899 .1476  6664 63.4 .7 1.617 .0839 .9817 .081 .2021 .0318
6673 80.3 .7 1.3517 .0249 1.0372 .0282 .1314 .0084  6679 58 .7 1.0456 .7213 1.1348 .2625 .8082 1.4227
6682 2109.1 1.2 -.0011 .0179 .1571 .0145 -.0054 .0134  6685 57.4 .7 1.6987 .3914 1.1043 .1183 -.0457 .7364
6689 2548 1.2 -.0347 .0228 .1128 .0064 .0143 .0291  6692 118.7 .7 1.0796 .0112 .9864 .0071 .1017 .0046
6704 318.5 .8 .2978 .0162 .8081 .0088 .0732 .0066  6708 483.7 .9 .1194 .0097 .7098 .0082 .0568 .0055
6711 57 .7 1.7391 .1253 1.0487 .0428 -.1969 .2556  6713 56.9 .7 1.5757 .1361 1.0888 .0441 -.0176 .266
6715 56.8 .7 1.478 .1174 1.0726 .0423 .2556 .2336  6725 1521.5 1.2 -.0031 .0249 .271 .0066 .0295 .026
6729 122 .7 1.0502 .0147 .9995 .008 .102 .0077  6732 104 .7 1.1883 .0182 1.0228 .0084 .1276 .005
6735 66 .7 1.5099 .0715 1.048 .0295 .0841 .1436  6737 65.9 .7 1.4597 .069 1.0946 .0285 .1834 .1385
6740 95 .7 1.2486 .0116 .9949 .0092 .1107 .0068  6743 87.8 .7 1.3341 .0229 1.0057 .0171 .1175 .0079
6750 777.2 1.1 .0252 .0136 .5366 .0051 .0194 .005  6753 57.2 .7 1.5581 .5668 1.3034 .2158 .211 1.1629
6755 56.8 .7 1.6372 .4425 1.0123 .1539 .2065 .8819  6757 56.9 .7 .463 .7242 .9849 .3068 2.564 1.4624
6759 56.9 .7 1.921 .8081 1.2076 .371 -.485 1.6146  6762 688.3 1 .032 .0112 .584 .0063 .0249 .0053
6765 257.1 .8 .4515 .0094 .8738 .0065 .0764 .0049  6768 295.4 .8 .3592 .0235 .8362 .0084 .0744 .0068
6771 102.4 .7 1.2008 .014 1.0008 .0077 .105 .0051  6775 3036.3 1.2 .0287 .0359 .0785 .009 .0299 .0434
6778 87.4 .7 1.3307 .0204 1.0471 .0082 .1194 .0055  6781 75.2 .9 1.4302 .0174 1.0507 .0099 .128 .0064
6784 67.6 .7 1.5115 .0344 1.0304 .0388 .1303 .0151  6787 57.6 .7 2.2715 .3312 .8031 .1156 -1.2174 .6814
6787 57.1 .7 1.2657 .231 1.0658 .0991 .7375 .484  6791 51 .7 1.5668 .4052 1.0119 .1263 .2242 .8101
6799 875.4 1.1 .0372 .0248 .4852 .0064 .029 .0314  6802 69.3 .7 1.4645 .1421 .9998 .0529 -.1326 .2846
6804 69.1 .7 1.4253 .0734 1.0064 .0257 .0585 .1519  6807 69.1 .7 1.4639 .0827 .9903 .0296 .0303 .1676
6810 68.4 .7 1.4318 .0454 1.0169 .0158 .0521 .0901  6813 68.4 .8 1.4596 .0487 1.0322 .016 .0341 .0975
6816 68.2 .7 1.4004 .0299 1.0441 .0113 .1136 .0543  6819 68.4 .7 1.4514 .0324 1.0554 .0106 .0417 .0615
6822 55.6 .7 1.6077 .0494 1.0526 .0161 .06 .0969  6831 127.7 .7 .9978 .0079 .9854 .0091 .1064 .0033
6834 57.6 .7 1.6681 .0542 1.0453 .0188 -.0371 .1051  6836 57.3 .7 1.5854 .0233 1.0554 .0082 .1568 .0422
6840 52.3 .7 1.6953 .2311 .9938 .0789 .0204 .4701  6844 160.6 .7 .8113 .0097 .9498 .0105 .0943 .0063
6914 47.4 .7 1.5608 .167 .8399 .1862 .2146 .074  6919 60.3 .7 1.5722 .0148 1.0643 .0136 .1248 .0062
6922 56 .7 1.6227 .0224 1.0693 .0138 .1288 .0098  6925 55.1 .7 1.608 .022 1.0881 .02 .127 .0147
6929 51.7 .7 1.5424 .243 1.0287 .2856 .1677 .1207  6932 46.2 .7 .3094 1.9489 -.5496 1.4108 .1669 .6626
6934 46.2 .7 .6858 1.5099 2.5817 1.1516 -.4934 .5075  6936 51.3 .7 1.6392 .1455 1.0644 .1905 .1543 .0793
6939 51.1 .7 1.7563 .151 1.1928 .1017 .167 .0339  6944 55.4 .7 1.6325 .0581 1.123 .032 .1233 .0157
6946 55 .7 1.5736 .0578 .957 .0499 .1264 .0147  6948 53.9 .7 1.6328 .0264 1.0555 .0259 .1531 .0125
6954 194.4 .7 .6406 .0154 .9224 .0079 .0815 .007  6962 69 .7 1.4837 .0278 1.061 .0146 .1123 .0063
6966 68.9 .7 1.4697 .0322 1.0857 .025 .1412 .0118  6973 70.2 .7 1.4605 .025 1.0661 .0246 .123 .009
6975 69.9 .7 1.485 .0418 1.0849 .0218 .1331 .0111  6984 196.1 .7 .6572 .0118 .9328 .0058 .0857 .0041
6991 69.8 .7 1.4653 .0168 1.0453 .0156 .1428 .0112
""".split(), float).reshape(95, 9)
run, s0, ds, Y, E = D[:, 0], D[:, 1] * 1e-3, D[:, 2] * 1e-3, D[:, 3::2].T, D[:, 4::2].T          # mm
hc, rho_glue, tiny = 0.19732698e-3, 1.162e-3, 0.4e-3                                               # eV mm; g/mm^3; step in eps, mm
# foils 2 (pendulum) and 4 (attractor) [2, Tables 4.1-4.3, 4.5]: wedges, r_in, r_out, angle, thickness, its error, mass removed
P = {120: ((120, 13.0032, 22.9971, 1.4915, .05434, .00049, .65749), (120, 13.0046, 22.9980, 1.4895, .09860, .00072, 1.19856)),
     18: ((18, 23.5052, 25.9983, 9.9809, .05413, .00057, .22402), (18, 23.5062, 25.9997, 9.9837, .09863, .00065, .40955))}
harm = ((120, 120), (18, 18), (54, 18))                                                            # harmonic, pattern
grid = np.concatenate([np.linspace(.03, .12, 46), np.geomspace(.123, 3.2, 70)])                    # separations, mm
gl, gw = np.polynomial.legendre.leggauss(6)
def setup(m, pat, dt=0, rho=None):                                                                  # dt: thickness shift in errors; rho: density, if not mass over volume
    k = np.linspace(.0207 * m, .0207 * m + 180, 4001); w = np.ones(4001); w[1:-1:2] = 4; w[2:-1:2] = 2
    e = np.arange(.5 * m, k[-1] * 26.2, .1); t = e[:-1, None] + .05 * (1 + gl)                     # F(x) = int_0^x t J_m(t) dt
    F = Sp(e, np.concatenate([[0], np.cumsum((t * jv(m, t) * gw * .05).sum(1))])); at = lambda x: F(np.maximum(x, .5 * m))
    H = []
    for eps in (0., tiny):                                                                          # overcut eps [2, Sec. 11.2.1]
        h = w * (k[1] - k[0]) / 3 * k * np.pi * 6.6743e-11 * m * 1e12                                # pi G m k dk, in fN m
        for n, ri, ro, b, th, err, mass in P[pat]:
            th = th + dt * err; a = np.radians(b) + 2 * np.arctan(2 * eps / (ri + ro)); ri, ro = ri - eps, ro + eps
            contrast = (rho or mass / (n * a * (ro ** 2 - ri ** 2) / 2 * th)) - rho_glue
            h = h * contrast * 2 * n / (np.pi * m) * np.sin(m * a / 2) * (at(k * ro) - at(k * ri)) / k ** 2
        H.append(h)
    return k, np.array(H), P[pat][0][4] + dt * P[pat][0][5], P[pat][1][4] + dt * P[pat][1][5]
A = [setup(*h) for h in harm]
pair = lambda y: (Sp(grid, y[0]), Sp(grid, (y[1] - y[0]) / tiny))
def yukawa(mu, x=grid):                                                                             # mu = 0: Newton
    out = []
    for k, H, tp, ta in A:
        q = np.sqrt(k * k + mu * mu); g = 2 * np.pi / q ** 3 * (1 - np.exp(-q * tp)) * (1 - np.exp(-q * ta))
        out.append((H * g) @ np.exp(-np.outer(q, x)))
    return out
def V(x):                                                                                           # exp(-H), gamma = 3
    w = np.clip(x, 1e-9, 1e3) ** 16
    return np.exp(-np.where(w < 1e-6, w / 2, .5 * (exp1(np.minimum(np.maximum(w, 1e-300), 700)) + np.euler_gamma + np.log(w))))
def departure(M, V=V, x=grid):                                                                      # torque(V) - torque(1), M in 1/mm
    out = []
    for k, H, tp, ta in A:
        zc = (tp + ta) / 2; kz = np.arange(0, max(8 * M, 1500.), np.pi / (x.max() + 2 * zc + 45 / M)); kn = np.geomspace(k[0], k[-1], 60)
        w = np.full(len(kz), kz[1]); w[0] /= 2; K2 = kn[:, None] ** 2 + kz ** 2
        R = ((V(np.sqrt(K2) / M) - 1) / K2 * w * 4 * tp * ta * np.sinc(kz * tp / 2 / np.pi) * np.sinc(kz * ta / 2 / np.pi)) @ np.cos(np.outer(kz, x + zc))
        out.append(H @ Sp(np.log(kn), R)(np.log(k)))
    return out
newton = [pair(y) for y in yukawa(0.)]
C = np.ones((3, 95)); C[0] = np.where(run < 6600, .986, np.where(run < 6793, .979, .971)); C[2] = 1.003   # read from Fig. 5 of [1]
prior0 = ((1.000, .005), (3.1, 1.4), (.2, .4))                                                      # scale (App. A.1 is already calibrated), offset [um], eps [um]: value, error
def resid(p, add=None, a=0., C=C, prior=prior0):                                                                  # p = scale, offset [um], eps [um]
    g, d, e = p; x = s0 + d * 1e-3; e = e * 1e-3; r = []
    for i in range(3):
        T = lambda nu: newton[i][0](x, nu) + e * newton[i][1](x, nu) + (a * (add[i][0](x, nu) + e * add[i][1](x, nu)) if add else 0)
        r.append((Y[i] - g * C[i] * T(0)) / np.sqrt(E[i] ** 2 + (ds * g * C[i] * T(1)) ** 2))
    return np.concatenate(r + [[(v - c) / w for v, (c, w) in zip(p, prior)]])
def chi2(add=None, a=0., **o):
    f = least_squares(lambda p: resid(p, add, a, **o), [1., 4., .3], x_scale=[.01, 1, 1]); return 2 * f.cost, f.x
def amplitude(add, **o):                                                                            # best a, sigma, |a95|, chi2
    u = abs(add[0][0](.056)); f = least_squares(lambda p: resid(p[:3], add, p[3] / u, **o), [1., 4., .3, 0.], x_scale=[.01, 1, 1, .1])
    return interval(f, u)
def interval(f, u):
    a, sg = f.x[-1] / u, np.linalg.inv(f.jac.T @ f.jac)[-1, -1] ** .5 / u
    return a, sg, brentq(lambda z: norm.cdf((z - a) / sg) - norm.cdf((-z - a) / sg) - .9545, 0, abs(a) + 6 * sg), 2 * f.cost
group = np.digitize(run, [6600, 6793])
def free(add=None, a=None, **o):                                                                    # 120-omega strength free in each group, nothing from Fig. 5; a = None: a free too
    fit_a = add is not None and a is None; u = abs(add[0][0](.056)) if add else 1.
    def R(p): K = np.ones((3, 95)); K[0] = p[3:6][group]; return resid(p[:3], add, p[6] / u if fit_a else a or 0., C=K, **o)
    return least_squares(R, [1., 4., .3, .98, .98, .98] + [0.] * fit_a, x_scale=[.01, 1, 1, .01, .01, .01] + [.1] * fit_a), u
yuk = lambda lam: [pair(y) for y in yukawa(1 / lam)]
ff = lambda M_eV, V=V: [pair(y) for y in departure(M_eV / hc, V)]
loose_near, near = near, lambda v, w, rel=0., abs=0.: loose_near(v, w, rel=rel, abs=abs)                      # only the stated allowance, not the helper's 1%
# 1. calibration
c0, p0 = chi2(); near(c0, 274.8, abs=.1); near(p0[1], 4.1, abs=.1); near(chi2(C=np.ones((3, 95)))[0], 293.5, abs=.1)
for lam, sigma in ((.01, 923), (.02, 6.47), (.04, .286), (.5, .0107)): near(amplitude(yuk(lam))[1], sigma, rel=.012)      # [2, Table 11.4]
lim = lambda **o: brentq(lambda u: np.log(amplitude(yuk(u), **o)[2]), .028, .046, xtol=1e-5) * 1e3                       # um
near(lim(), 38.3, abs=.06); near(38.3 / 38.6, .992, abs=.001); no_factors = np.ones((3, 95))
r = lambda R, s, c0=.376, f=(5.046, .824, -1.216): c0 + (1 - c0) * np.cos((f[0] + f[1] * np.exp(f[2] * s)) * R)           # [2, Table 2.1], 120 omega
def centre(table, s=.095):                                                                          # best centre for centring runs: x, y [mm], torque, error; s moves it by < 1 um
    x, y, n, dn = np.array(table.split(), float).reshape(-1, 4).T; series = np.arange(len(x)) // 9        # one strength for each set of nine
    return least_squares(lambda p: (n - p[2 + series] * r(np.hypot(x - p[0], y - p[1]), s)) / dn, [-.15, -2.12, 1., 1.][:3 + series[-1]]).x[:2]
after = centre("""                                                                                     # [2, App. A.2], sets 3 and 4
-.225 -2.138 1.09975 .01513  -.034 -2.137 1.18759 .01815  -.129 -2.138 1.28705 .01515  -.132 -2.232 1.10935 .01793
-.127 -2.038 1.20205 .02133  -.127 -1.94 .92302 .01635  -.13 -2.33 .72712 .0155  .065 -2.137 .95993 .03218
-.326 -2.138 .72616 .01871  -.107 -2.114 1.31747 .00981  .087 -2.113 .87038 .01993  -.007 -2.113 1.19826 .01909
-.304 -2.114 .8139 .01233  -.213 -2.114 1.15646 .01854  -.106 -1.916 .80141 .016  -.109 -2.306 .90238 .01982
-.109 -2.213 1.21288 .01421  -.105 -2.014 1.18226 .01704""".split("\n", 1)[1])
near(after[0], -.103, abs=.0005); near(after[1], -2.117, abs=.0005)
late_xy = np.array([[-.129, -2.138], [-.129, -2.138], [-.129, -2.138], [-.134, -2.138], [-.125, -2.138], [-.129, -2.148], [-.129, -2.128]])      # runs 6802, 6804, 6807, 6810, 6813, 6816, 6819
off = np.hypot(*(late_xy - after).T); at_s = np.array([s0[run == n][0] for n in (6802, 6804, 6807, 6810, 6813, 6816, 6819)]) + .0041; loss = 100 * (1 - r(off, at_s))
for got, want in ((off.min(), .028), (off.max(), .040)): near(got, want, abs=.0005)
for got, want in ((loss.min(), .8), (loss.max(), 1.7), (loss.mean(), 1.2), (100 * (1 - .971 / .986), 1.5)): near(got, want, abs=.05)
before = np.hypot(*(np.array([-.193, -2.113]) - centre("""                                             # set 0; run 6276 is its last row
-.277 -2.176 .69492 .02193  -.177 -2.177 .74096 .01597  -.077 -2.176 .63947 .01434  -.189 -2.177 .74209 .00978
-.197 -2.225 .67998 .01402  -.191 -1.935 .53912 .01721  -.192 -1.998 .69982 .02569  -.197 -2.284 .56615 .0128
-.193 -2.113 .82645 .01076""".split("\n", 1)[1]))); near(before, .008, abs=.0005); assert 1 - r(before, .169) < .001
# 2. the form factor and the second route for the transform
kk = np.linspace(0, 12, 120001)[1:]; h = kk[0]; f = lambda x: 2 / np.pi * h * (np.sum(np.sin(kk * x) * V(kk) / kk) + x / 2)
for x, val in ((.5, .338), (1, .642), (2, 1.049), (2.95, 1.159), (6, .933), (10, 1.021)): near(f(x), val, abs=1e-3)
x = np.array([.056, .0719, .1]); closed, route = yukawa(25., x), departure(25., lambda q: 1 + q * q / (q * q + 1), x)
assert max(np.abs(u / v - 1).max() for u, v in zip(closed, route)) < 2e-7
# 3. the bound
bound = lambda V=V, lo=.0070, hi=.0095, **o: brentq(lambda m: np.log(amplitude(ff(m, V), **o)[2]), lo, hi, xtol=1e-5)
M = bound(); near(M, .0081, abs=.0001); near(.047 / .0081, 5.8, abs=.05)
near(brentq(lambda m: chi2(ff(m), 1.)[0] - c0 - 3.84, .0080, .0100, xtol=1e-5), .0091, abs=.0001)
g = ff(.0088); best = amplitude(g); near(chi2(g, 1.)[0] - best[3], 6.17, abs=.4)
d, n = departure(.0081 / hc, x=x), yukawa(0., x)
for val, want in zip(100 * d[0][0] / n[0][0], (-.97, -.80, .19)): near(val, want, abs=.01)
assert np.abs(d[1][0] / n[1][0]).max() < 1e-3
near(f(.056 * .0081 / hc), 1.11, abs=.003); near(2.95 * hc / .0081 * 1e3, 72, abs=.3); near(13.2 * hc / .0081 * 1e3, 322, abs=1)
near(.726 * 1.2209e28 ** 2 / .0081 * 1.7827e-36, 2.4e22, rel=.02)
# the 120-omega strength of each group free, nothing read from Fig. 5
q, _ = free(); near(2 * q.cost, 273.7, abs=.1); w = lambda add, **o: interval(*free(add, **o))[2]
for got, want in zip(q.x[3:], (.976, .975, .964)): near(got, want, abs=.001)
assert np.sqrt(np.diag(np.linalg.inv(q.jac.T @ q.jac)))[3:].max() < .0095
near(w(yuk(.0428)), 1, abs=.01); near(w(ff(.0076)), 1, abs=.03); loose = {"prior": (prior0[0], (3.1, 1e4), prior0[2])}
near(w(yuk(.0438), **loose), 1, abs=.01); near(w(ff(.0076), **loose), 1, abs=.03)
dchi = lambda m: 2 * (free(ff(m), 1.)[0].cost - q.cost); near(dchi(.0057), 22, abs=.5); near(dchi(.0067), 34, abs=.5); near(dchi(.0093), 3.84, abs=.3)
g = ff(.0095); near(2 * (free(g, 1.)[0].cost - free(g)[0].cost), 6.17, abs=.3)
assert all(w(ff(m)) < 1 for m in (1e-3, 3e-3, 5e-3, 5.5e-3, 5.7e-3, 6e-3, 6.5e-3, 7e-3, 7.4e-3))
# the table of changes: |a95| must be 1 at the stated lambda and M
def holds(lam, m, **o): near(amplitude(yuk(lam * 1e-3), **o)[2], 1, abs=.03); near(amplitude(ff(m), **o)[2], 1, abs=.04)
change = lambda i, c, w: {"prior": tuple((c, w) if j == i else q for j, q in enumerate(prior0))}
holds(34.7, .0085, C=no_factors); holds(42.1, .0080, **change(1, 3.1, 1e4)); holds(32.2, .0084, **change(1, 3.1, 1e-4))
holds(37.7, .0082, **change(2, 0., 1e-4)); holds(38.7, .0081, **change(2, .8, 1e-4))
for n, m in ((1, .0045), (2, .0068), (4, .0082), (8, .0091)): near(amplitude(ff(m, lambda q: np.exp(-np.minimum(q, 30.) ** (2 * n))))[2], 1, abs=.06)                # 0.00005 eV of rounding is up to 6% here
A0, newton0 = A, newton
for dt, lam, m in ((1, 38.8, .0080), (-1, 37.8, .0082)):
    A = [setup(*h, dt) for h in harm]; newton = [pair(y) for y in yukawa(0.)]; holds(lam, m)
A = [setup(*h, 0, .02145) for h in harm]; newton = [pair(y) for y in yukawa(0.)]                        # platinum at its nominal density
shift = [newton[i][0](.1) / newton0[i][0](.1) for i in (0, 1)]; near(.986 * shift[1] / shift[0], 1.003, abs=.001)
late = C.copy(); late[0] /= .986; holds(38.4, .0081, C=late); A, newton = A0, newton0
for (n, ri, ro, b, th, err, mass), rho in zip(P[120], (21.53, 21.66)): near(mass / (n * np.radians(b) * (ro ** 2 - ri ** 2) / 2 * th) * 1e3, rho, abs=.01)
# 4. no window below it: chi2 falls all the way as M rises
scan = [chi2(ff(m), 1.)[0] - c0 for m in (1e-4, 3e-4, 1e-3, 2e-3, 4e-3, 5e-3, 5.5e-3, 6e-3, 6.5e-3, 7e-3, 8.1e-3)]
assert all(u > v for u, v in zip(scan, scan[1:])) and scan[-1] > 13
near(scan[7], 42, abs=1); tiny_gap = np.array([.0505]); u = lambda m: departure(m / hc, x=tiny_gap)[0][0, 0]
near(brentq(u, .005, .0065, xtol=1e-6), .0060, abs=.0001)
```

## What it changes

- `proposal.md`, "The laboratory bound": "One per cent at 5.6 × 10⁻⁵ m needs M > 0.047 eV" should become "the torques of Lee et al. 2020 need M > 0.0081 eV".
- `proposal.md`, prediction 1: "If M is at its floor the first overshoot is at 12.5 μm" becomes 72 μm: inside the tested range, yet allowed.
- At the floor, the linear horizon threshold 0.73 M_Pl²/M goes from 4.1 × 10²¹ to 2.4 × 10²² kg; 13.2/M in `newton-quantum-correction.md` from 55 to 322 μm.
- `scorecard/inverse-square-short-range.md`: one bound replaces the bracket of 0.0045 to 0.050 eV.

## What was tried and not done

**Checks.** f(Mr) reproduces the proposal's table; a Yukawa term sent through the k_z integral matches its closed form to 10⁻⁷; the 120ω departure at 0.0082 eV matches a second calculation in position space to 0.1% (not in the check block).

**A published ranking changes.** For e^{−(k/M)^{2n}}, n = 1, 2, 4, 8, [3] finds 0.004, 0.02, 0.03 and 0.05 eV from potentials and the 2007 limit. The 2020 torques give 0.0045 (the exponential form factor, dropped in revision 2), 0.0068, 0.0082 and 0.0091 eV.

Not done: centring run by run (87 positions are not printed); tilt and roughness of the discs; the 2007 and HUST experiments, which could tighten the bound; other γ or polynomials p.

## Sources

1. Lee, Adelberger, Cook, Fleischer & Heckel 2020, "New Test of the Gravitational 1/r² Law at Separations down to 52 μm", arXiv:2002.11761. **Opened** in full (TeX source; Fig. 5 read from its vector file). Not its Supplemental Material.
2. J. G. Lee 2020, "A Fourier-Bessel Test of the Gravitational Inverse-Square Law", PhD thesis, University of Washington, https://digital.lib.washington.edu/researchworks/items/971237d1-100a-41ae-9027-d1bbce8cf315. **Opened** in part: Chapters 2, 4, 11, Secs. 5.8, 5.9, 10.1.1, 10.3, Table 8.1, Apps. A, B.
3. Edholm, Koshelev & Mazumdar 2016, arXiv:1604.01989. **Opened** in part: abstract and the two sections on the potential (TeX source).
4. `proposals/entire-form-factor-gravity/proposal.md`; `scorecard/inverse-square-short-range.md`; `constraints/inverse-square-short-range.md`.
