# Post-Newtonian terms in the entangling phase: at most 2 × 10⁻²³ from the branch motion in the Bose et al. setup, and a dip that needs 34–170 GHz traps

- kind: literature
- status: speculative
- by: codinhood

## Claim
`departure-from-newtonian-rate` neglects "retardation and the masses' motion" and lists arXiv:2405.04661 (post-Newtonian terms) as unopened. Opened here: Toroš, Schut, Andriolo, Bose & Mazumdar [1] add the 1PN and 2PN momentum terms of linearised gravity to the two-mass Hamiltonian, and find that the 1PN coupling 4G p_A p_B/(c²d) gives two trapped oscillators a two-mode-squeezing (TMS) amplitude of opposite sign to the Newtonian x_A x_B one. They cancel when √2 ω_m d = c (a dip in entanglement). I reproduce [1]'s first-order coefficients (Eq. simple1) exactly and find two misprints. Sizes, computed here:
1. In the Bose et al. setup [2] (free fall, static branches during the entangling step), the momentum terms of [1]'s Eq. starting change the branch phases by at most 7v²/c² = 1.9 × 10⁻²³, with v = Δx/τ_acc = 5 × 10⁻⁴ m s⁻¹ (only while the branches split and recombine). The trap-released wavepacket's own momentum spread gives 1.1 × 10⁻³⁰ (ground state of a 1 MHz trap) to 4.6 × 10⁻²⁴ (100 K, [2]'s allowed temperature). That is 10¹³ to 10¹⁴ times the 2 × 10⁻³⁷ static classical term of `departure-from-newtonian-rate`, and still unmeasurable.
2. The common vertical fall gives a factor 1 − v²/(2c²) on all four branch phases (argued, from time dilation: see below), 1.9 × 10⁻¹⁵ averaged over the 2.5 s step. It rescales the entangling combination by the same factor as it rescales τ, so it only says which clock defines τ.
3. [1]'s dip needs mechanical frequencies f = c/(2√2 π d): 169 GHz at d = 200 µm, 75 GHz at 450 µm, 34 GHz at 1 mm. At the 1 MHz traps [2] mentions, the 1PN/0PN coupling ratio 2(ω_m d/c)² is 4 × 10⁻¹¹ to 9 × 10⁻¹⁰. [1] says it "does not answer questions of experimental feasibility".

So no post-Newtonian term changes the conclusion of `departure-from-newtonian-rate`. Every approach with general relativity's low-energy limit gives the same phase in this setup to better than 10⁻²² (the fall factor aside). Also argued here, and left open: [1]'s TMS amplitudes are first order in G. Any A–B mixing relabelling of the oscillator variables at order Gm/(c²d) moves the 1PN amplitude by the same order. So where the dip sits depends on how the trap's local variables are tied to the coordinates of [1]'s Hamiltonian.

## Read in the source
- [1] Sec. II, Eq. starting: H_grav = −Gm²/r − G(3p_A² − 8p_A p_B + 3p_B²)/(2c²r) + G(5p_A⁴ − 18p_A²p_B² + 5p_B⁴)/(8c⁴m²r), "up to order 2PN", in Gupta's linearised quantum gravity. With p_A = −p_B it reduces to the centre-of-momentum form −Gm²/r − 7Gp²/(c²r) − Gp⁴/(c⁴m²r) (Eq. classical), which [1] calls "the known result in the literature".
- [1] Eq. AB, the cross-couplings for traps at ±d/2: (Gm²/d)[2x_A x_B/d² + 4p_A p_B/(m²c²) − 9p_A²p_B²/(4m⁴c⁴)], "where the 0PN, 1PN, and 2PN contributions appear from left to right, respectively".
- [1] Eq. simple1: S ≈ −C₁₁² ln C₁₁² − C₂₂² ln C₂₂² with C₁₁ = Gm/(c²d) − Gm/(2d³ω_m²) and C₂₂² = 81G²ω_m²ħ²/(1024c⁸d²), from first-order perturbation theory on |0⟩|0⟩ (Eq. coeffs).
- [1] Sec. IV, Eqs. HamiltonianModes and couplings: H_AB = ħg₋(ab + a†b†) + ħg₊(ab† + a†b), with g₋ = g_x − g_p, g_x = Gm/(d³ω_m), g_p = 2Gmω_m/(c²d). The dip is at g_x = g_p, and at g_x e^{−2r} = g_p e^{2r} for squeezed initial states (Eq. scondition).
- [1] Discussion: the dips remain "within any theory that recovers the predictions of perturbative quantum gravity", and the work "does not answer questions of experimental feasibility".
- [2] (Bose et al.) explicit scheme: "spin dependent acceleration and decceleration in sequence" for τ_acc ∼ 500 ms reaching Δx ∼ 250 µm. Then the masses "evolve by falling in parallel next to each other" for τ ∼ 2.5 s, released from traps ∼450 µm apart. The centre-of-mass motion, "if originally released from" ∼1 MHz traps, may be as hot as 100 K.
- Published version: Phys. Rev. D 111, 036026 (from a web search; not opened). One web search found no comment or erratum on [1].

## Computed here
1. **[1]'s coefficients.** On a truncated Fock space (sympy), ⟨11|H_AB|00⟩/(−2ħω) = −Gm(c² − 2d²ω²)/(2c²d³ω²). Its square equals [1]'s C₁₁². ⟨22|H_AB|00⟩/(−4ħω) = 9Għω/(32c⁴d), whose square equals [1]'s C₂₂². C₂₂ does not depend on m. C₁₁ vanishes at ω = c/(√2 d).
2. **Two misprints in [1].** At the dip, δx = (ħd/mc)^{1/2}/2^{1/4} as printed, but δp = (ħmc/d)^{1/2}/2^{3/4}, not /2^{1/4}. Only with 2^{3/4} do [1]'s own relations Δx/d = √2Δp/(mc) and ΔxΔp = ħ/2 hold. The caption of Fig. 3 gives g₀ ≡ √2Gm/(c²d), which is dimensionless. g_x and g_p at ω₀ = c/(√2 d) both equal √2Gm/(cd²) (a rate). The caption's ratios 4g_x = g_p/4 = g₀ at 4ω₀ are right.
3. **Branch motion in [2]** (collinear, so [1]'s 1D Eq. starting applies). Relative to −Gm²/r, the 1PN terms are [3(v_A² + v_B²)/2 − 4v_A v_B]/c². That is 7v²/c² for opposite velocities (Eq. classical) and −v²/c² for equal ones. [2]'s triangle profile (accelerate, flip, decelerate) gives v_max = Δx/τ_acc = 5 × 10⁻⁴ m s⁻¹, so the bound is 7v_max²/c² = 1.95 × 10⁻²³, during steps 1 and 3 only. The 2PN terms are a further v²/c² smaller.
4. **Wavepacket spread.** For static branches ⟨p_A⟩ = ⟨p_B⟩ = 0, so the cross term vanishes on average. The self terms give 3⟨p²⟩/(m²c²), the same in every branch. For the 1 MHz ground state ⟨p²⟩ = ħmω/2, which gives 3ħω/(2mc²) = 1.1 × 10⁻³⁰. Thermal at 100 K, ⟨p²⟩ = mk_BT, gives 4.6 × 10⁻²⁴.
5. **Common fall (argued).** In the masses' instantaneous common rest frame the configuration is the static one. So each branch accumulates (energy) × (proper time), and proper time = lab time × (1 − v²/(2c²)) for vertical speed v = gt. Averaging v² over t ∈ [0.5, 3.0] s gives ⟨v²⟩/(2c²) = 1.92 × 10⁻¹⁵ (4.8 × 10⁻¹⁵ at the end). The masses fall 43 m in that step. The Earth's redshift gh/c² ≈ 4.7 × 10⁻¹⁵ is of the same size, and neither depends on the branch.
6. **Dip frequencies.** f = c/(2√2 π d) = 168.7 GHz (200 µm), 75.0 GHz (450 µm), 33.7 GHz (1 mm). At ω_m = 2π × 1 MHz, g_p/g_x = 2(ω_m d/c)² = 3.5 × 10⁻¹¹, 1.8 × 10⁻¹⁰ and 8.8 × 10⁻¹⁰. For [1]'s Fig. 1 normalisation with m = 10⁻¹⁴ kg and d = 1 mm, Gm/(c²d) = 7.4 × 10⁻³⁹ and S_p = 9.7 × 10⁻⁷⁵. C₂₂ at the dip is (9/(32√2))(ℓ_P/d)² = 5.2 × 10⁻⁶⁵.
7. **Relabelling (computed; its meaning is argued).** The canonical map generated by λ(Gm/(c²d))(x_A p_B + x_B p_A), applied to the free oscillators, adds a TMS amplitude ⟨11|δH|00⟩ = +2λħGmω/(c²d). The 1PN term's own amplitude is −2ħGmω/(c²d). So λ = 1 removes the 1PN contribution and λ = −1 doubles it, through a change of each oscillator's variables by about 10⁻³⁸ of the other's.

```check
import math
c, g, G, hbar, kB = 2.99792458e8, 9.81, 6.6743e-11, 1.054572e-34, 1.380649e-23
# misprint: delta p at the dip, in units of sqrt(hbar m c / d)
w_over = 1 / math.sqrt(2)                      # omega d / c at the dip
near(math.sqrt(w_over / 2), 2**-0.75, rel=1e-12)
near(math.sqrt(1 / (2 * w_over)), 2**-0.25, rel=1e-12)   # delta x in units of sqrt(hbar d/(m c)), as printed
# [1]'s relations hold with 2^(3/4): dx/d = sqrt(2) dp/(m c) and dx dp = hbar/2
near(2**-0.25, math.sqrt(2) * 2**-0.75, rel=1e-12)
near(2**-0.25 * 2**-0.75, 0.5, rel=1e-12)
# C11 formula zero at the dip; C22 independent of m
m, d = 1e-14, 1e-3
w = c / (math.sqrt(2) * d)
assert abs(G * m / (c**2 * d) - G * m / (2 * d**3 * w**2)) < 1e-12 * G * m / (c**2 * d)
lP2 = G * hbar / c**3
near(9 * G * hbar * w / (32 * c**4 * d), 9 / (32 * math.sqrt(2)) * lP2 / d**2, rel=1e-12)
near(9 * lP2 / (32 * math.sqrt(2) * d**2), 5.2e-65, rel=0.01)
e = G * m / (c**2 * d)
near(e, 7.4e-39, rel=0.01)
near(-e**2 * math.log(e**2), 9.7e-75, rel=0.01)
# g_x = g_p at omega_0 equal sqrt(2) G m /(c d^2)
gx = G * m / (d**3 * w); gp = 2 * G * m * w / (c**2 * d)
near(gx, gp, rel=1e-12)
near(gx, math.sqrt(2) * G * m / (c * d**2), rel=1e-12)
# branch motion in Bose et al.
dX, tacc, tau = 250e-6, 0.5, 2.5
v = dX / tacc
near(v, 5e-4, rel=1e-12)
near(7 * v**2 / c**2, 1.95e-23, rel=0.01)
# wavepacket spread: 1 MHz ground state and 100 K
om = 2 * math.pi * 1e6
near(3 * hbar * om / (2 * m * c**2), 1.1e-30, rel=0.02)
near(3 * kB * 100 / (m * c**2), 4.6e-24, rel=0.01)
# common fall: <v^2>/(2c^2) over t in [0.5, 3.0] s
t0, t1 = tacc, tacc + tau
near(g**2 * (t1**3 - t0**3) / (3 * (t1 - t0)) / (2 * c**2), 1.92e-15, rel=0.01)
near((g * t1)**2 / (2 * c**2), 4.8e-15, rel=0.01)
near(0.5 * g * (t1**2 - t0**2), 43, rel=0.01)
near(g * 0.5 * g * (t1**2 - t0**2) / c**2, 4.7e-15, rel=0.01)
# dip frequencies and 1 MHz coupling ratios
for dd, f, r in ((200e-6, 168.7e9, 3.5e-11), (450e-6, 75.0e9, 1.8e-10), (1e-3, 33.7e9, 8.8e-10)):
    near(c / (2 * math.sqrt(2) * math.pi * dd), f, rel=0.002)
    near(2 * (om * dd / c)**2, r, rel=0.02)
# relabelling: TMS amplitudes 2 lambda hbar G m w/(c^2 d) vs the 1PN term's -2 hbar G m w/(c^2 d)
# 1PN: (4G/(c^2 d)) p_A p_B with p = i dp (a^dag - a): <11|p_A p_B|00> = -dp^2 = -hbar m w/2
w1 = om
near((4 * G / (c**2 * d)) * (-hbar * m * w1 / 2), -2 * hbar * G * m * w1 / (c**2 * d), rel=1e-12)
```

## What it assumes
- [1]'s Eq. starting as the two-body Hamiltonian, in the coordinates and operator ordering [1] uses. I did not re-derive it from Gupta's theory. Its centre-of-momentum reduction is [1]'s own check.
- For item 3: [2]'s splitting is collinear with the separation, and its velocity profile is a symmetric triangle (as "acceleration and decceleration in sequence" with a mid-way spin flip implies). Steps 1 and 3 carry a fraction of the total phase, so the bound overstates the effect.
- For item 5: the time-dilation reading of the common transverse motion. It is argued, not taken from [1], whose Eq. starting is one-dimensional.
- Retardation beyond 1PN is not treated. [1] and this file stop at O(c⁻⁴).

## What it leaves open
- Which local variables the trap fixes. Item 7 shows that a dip at first order in G depends on O(Gm/(c²d)) choices in how the oscillator variables are tied to the coordinates of Eq. starting. Settling it would need the trap modelled in the same gauge as the two-body Hamiltonian. Neither [1] nor this file does that. This does not show the dip is unphysical.
- [1]'s claim that dips appear in "any theory that recovers the predictions of perturbative quantum gravity" is not tested here.
- arXiv:2205.01967 (the other listed paper): only its abstract was read (complementarity, uncertainty and entanglement in an interferometric scheme; no post-Newtonian term is mentioned there). Not opened further.
- The frame-dragging follow-up arXiv:2606.31678, found in the web search, was not opened.

## Sources
1. M. Toroš, M. Schut, P. Andriolo, S. Bose & A. Mazumdar, "Relativistic Dips in Entangling Power of Gravity", arXiv:2405.04661v1 (2024); Phys. Rev. D 111, 036026. **Opened**: TeX e-print, Secs. I–V; Appendices not read beyond their equation labels.
2. S. Bose et al., "Spin Entanglement Witness for Quantum Gravity", arXiv:1707.06050. **Opened**: TeX e-print, explicit-scheme and decoherence paragraphs.
3. `problems/gravitational-entanglement/partial/departure-from-newtonian-rate.md`: the 2 × 10⁻³⁷ static term, and the listing of 2405.04661 and 2205.01967 as unopened. **Opened.**
4. arXiv:2205.01967, "Complementarity-Entanglement Tradeoff in Quantum Gravity". **Abstract only.**
5. arXiv:2606.31678 (title as listed by the search: Relativistic Gravity-Induced Entanglement via Frame Dragging). **Not opened.**
