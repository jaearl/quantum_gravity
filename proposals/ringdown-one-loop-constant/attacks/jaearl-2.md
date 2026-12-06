# Attack 2 on ringdown-one-loop-constant: the state and the mass are part of the number

- attacker: jaearl (not the note's author; attack 1, `jaearl-1.md`, is on prior work and the background), 6 December 2026, task 3354
- verdict: **weakened** (outcome needs-change, route inconsistency). κ is not one number until the state of the fields and the definition of M are fixed, and only part of it is then measurable.

Units: $G=c=1$ in formulas; $\varepsilon_1\equiv(l_P/GM)^2/(120\pi)$ is the note's unit per field, so the note's claim is $\delta\omega/\omega=(\kappa N_2^L+\kappa_g)\,\varepsilon_1$.

## 1. The state (kill condition 2): it fires as worded
The note asks whether the shift depends on "the state of the fields (Unruh against Hartle–Hawking) at this order". The two states have stress tensors that differ at order $\hbar/M^4$ everywhere outside the hole, and a stress tensor of that size moves the metric by a fraction $(l_P/GM)^2$: the note's order.

- **Hartle–Hawking.** For a conformal scalar in Page's approximation the energy density is $3p_\infty[1+2(2M/r)+\dots]$ with $p_\infty=\hbar/(90(16\pi)^2(2M)^4)$ [1, Eqs. 8, 12]. It does not fall off. The mass of this bath inside radius $r=nGM$, from the leading term, is

$$\frac{\delta M}{M}=\frac{4\pi r^3p_\infty}{M}=\frac{n^3}{768}\,\varepsilon_1 .$$

One whole unit by $r=9.2\,GM$, and without limit beyond. In this state M has no value at the precision the note needs unless a radius is given: a second input.
- **Unruh.** The flux at infinity is $L/(4\pi r^2)$, and at the horizon "an inward flux of negative energy" [2, Eq. 1, Sec. 2.3]. The mass falls: $-dM/dt=10^{-5}M^{-2}(8.1830\,n_{1/2}+3.3638\,n_1+0.3836\,n_2)$ in Planck units [3, Eq. 19]. Over one damping time of the 220 mode, $1/0.0890=11.2\,GM$ [5, Sec. 4.1], the photon term changes M, and so ω, by a fraction $0.143\,\varepsilon_1$; the graviton term by $0.016\,\varepsilon_1$. Small beside a κ of order one, but the same power of $l_P/GM$: in this state the shift is a function of time.
- The two differ near the hole too. Hartle–Hawking is regular there, $p_\infty\,\mathrm{diag}(36,36,12,12)$ [1, Eq. 17]; Unruh has the negative ingoing flux and no incoming bath.

So the answer to the note's own question is yes. My judgment: the value of κ differs between the states by an amount of order one; I did not compute either value. The state reached by collapse is Unruh's (standard; not quoted from a source here), and assumption 2 already picks an old collapsed hole, so the note can be repaired by saying so. Its step 1 leans on [the note's ref. 1], a static eternal solution, which is neither state.

## 2. The mass (task line 4): Re κ is a convention
Let $M'=M(1+a\,\varepsilon_1)$ with $a$ real. Then $\omega=f_n/M=f_n(1+a\varepsilon_1)/M'$ and every mode's κ moves by the same real $a$:

$$\kappa_n N_2^L+\kappa_g\;\to\;\kappa_n N_2^L+\kappa_g+a .$$

Section 1 gives two such $a$ that are not zero: the bath inside the radius where M is read, and the mass lost between the time M is read and the ringdown. Attack 1 gave a third (horizon radius against mass at infinity). The mass cannot be measured to $10^{-80}$ by other means, so the real part of one mode's κ is not a prediction. What does not move:

- the imaginary part, through the quality factor $Q=\omega_R/(2|\omega_I|)$: $\delta Q/Q=-\mathrm{Im}\,\kappa\,(\omega_I/\omega_R+\omega_R/\omega_I)\,\varepsilon=4.44\,\mathrm{Im}\,\kappa\;\varepsilon$ for the 220 mode;
- differences $\kappa_n-\kappa_m$ between modes.

"One complex number, κ" should read: Im κ, and κ differences. For Kerr, spin is a second fitted parameter and removes one more.

## 3. The graviton's loop (task line 1): not settled, not found
Kirilin's abstract says of the one-loop metric of a point mass that one published set of diagrams "is not invariant" under a change of field variables and that the complete set "satisfies the requirement of the invariance" [4, abstract only]. So a metric-level statement is safe only with the complete set. I found no paper that shows it for a quasinormal frequency. $\kappa_g$'s gauge independence is plausible (a pole of a response function) and unproved.

## 4. Collapse memory (task line 3)
`proposals/zero-action-gravity/development/collapse-exterior.md` gives a $t^{-2}$ decay of the matter-sourced tail "by analogy", not by computation. Kill condition 4 does not fire on that, but the Unruh flux is itself a memory of collapse that never decays: it is what distinguishes a collapsed hole from the eternal one of step 1.

## Not done
- Neither state's κ computed; the size of their difference is power counting.
- Page's approximation is for a conformal scalar; I did not scale it to photons.
- [2] read to Sec. 2.7, [3] to Sec. 2, [5] to Sec. 4.1, [4] abstract only.

```check
from math import pi
eps1 = 1/(120*pi)                                    # per unit (l_P/GM)^2
p_inf = 1/(90*(16*pi)**2*2**4)                        # [1, Eq. 12], hbar = G = M = 1
assert near(4*pi*p_inf/eps1, 1/768)                   # bath mass inside r = n GM, per n^3
assert near(768**(1/3), 9.2, rel=0.01)
wR, wI = 0.3737, -0.0890                              # [5, Sec. 4.1]
tau = 1/abs(wI)
assert near(tau, 11.2, rel=0.01)
assert near(3.3638e-5*tau/eps1, 0.143, rel=0.01)      # photon, [3, Eq. 19]
assert near(0.3836e-5*tau/eps1, 0.016, rel=0.03)      # graviton
# mass redefinition shifts Re kappa of every mode equally and leaves Q alone
kap, a, e = complex(0.7, -0.4), 2.5, 1e-6
w = complex(wR, wI)*(1 + kap*e)
w2 = complex(wR, wI)*(1 + (kap + a)*e)
Q = lambda z: z.real/(2*abs(z.imag))
Q0 = Q(complex(wR, wI))
assert abs(Q(w) - Q(w2)) < 1e-10                      # equal to first order in e
assert near((Q(w)/Q0 - 1)/e, -kap.imag*(wI/wR + wR/wI), rel=1e-3)
assert near(-(wI/wR + wR/wI), 4.44, rel=0.01)
```

## Sources
1. Visser 1996, "Gravitational vacuum polarization I: Energy conditions in the Hartle-Hawking vacuum", arXiv:gr-qc/9604007. **Opened**: Secs. I to VIII; Eqs. 7 to 17.
2. Visser 1997, "Gravitational vacuum polarization IV: Energy conditions in the Unruh vacuum", arXiv:gr-qc/9703001. **Opened**: Secs. 1 to 2.7; Eqs. 1, 27, 35, 43.
3. Page 2005, "Hawking Radiation and Black Hole Thermodynamics", arXiv:hep-th/0409024. **Opened**: Secs. 1, 2; Eqs. 19 to 21.
4. Kirilin 2007, "Quantum corrections to the Schwarzschild metric and reparametrization transformations", arXiv:gr-qc/0601020. Abstract only.
5. Berti, Cardoso & Starinets 2009, "Quasinormal modes of black holes and black branes", arXiv:0905.2975. **Opened**: Secs. 1 to 4.1; the value $M\omega=0.3737-0.0890i$ is in the text after Eq. 52.
6. `proposals/ringdown-one-loop-constant/proposal.md`; `proposals/zero-action-gravity/development/collapse-exterior.md`.
