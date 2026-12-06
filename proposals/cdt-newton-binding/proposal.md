# Measuring the force between two masses in causal dynamical triangulations

- id: cdt-newton-binding
- status: speculative

## The idea
If causal dynamical triangulations contain gravity as we know it, two light particles living on the simulated universe should bind as Newton says. In the Euclidean sister approach such a binding energy has been measured and grows with the fifth power of the mass, within errors. The same can be done here, with one extra obstacle. The causal universe is a small de Sitter space whose expansion pulls particles apart, and at present sizes that pull rivals the attraction.

## Assumptions
1. Quenched scalars: the geometries are generated without matter. [1] argues this does not affect tree-level attraction.
2. Non-relativistic masses, m well below the Planck mass m_P. Units ħ = c = G = 1.
3. The background is de Sitter with radius R (= 1/H). I take the "linear size", "in between 17 and 28 Planck lengths" [2, abstract], as a diameter, so R about 10–14.
4. Physics after Wick rotation. [3] says relating Euclidean and Lorentzian results for a massive particle is subtle.

## Mathematical structure
**Newtonian target.** Two equal masses: reduced mass m/2, Bohr radius a = 2/m³, ground-state binding **E₁ = m⁵/4** (computed from the hydrogen formula; [1] uses exponent 5).

**Observable.** For a scalar of renormalised mass m on one triangulation, let L = dual-lattice Laplacian + m₀². G(x, y) = (L⁻¹)_{xy}. As in [1, Eqs. 8–18]:
- average ⟨G⟩(r) over pairs at separation r;
- average ⟨G²⟩(r), the two-particle propagator with both particles at each end;
- F(r) = ⟨G²⟩(r)/⟨G⟩(r)² ~ exp(E_b r)/r^γ, so ln F = E_b r − γ ln r + const.

**Causal version.** Use *time* separation: average G over all simplices x in slice t and y in slice t + T near the centre of the blob (the region of largest volume), and define C₁(T) = ⟨Σ_y G⟩ and C₂(T) = ⟨Σ_y G²⟩. Summing over a slice projects on small spatial momentum, and T is the proper-time label that has a transfer matrix. Then

E_b = lim_T (1/T) ln [C₂(T)/C₁(T)²] × (time step),

with both masses' energies cancelling. I define C₂ with both particles meeting at each end, as in [1]. A plateau in T is required. A second observable, for cross-check, uses r = geodesic distance as in [1].

Both correlators must be averaged over geometries *before* taking the ratio, since binding arises only from fluctuations of the shared geometry: on one fixed geometry free particles don't interact.

## The background problem (computed)
De Sitter adds a potential −½μH²r² in relative motion, μ = m/2. At r = a its ratio to m²/a is **a³/(4mR²)**.

| R (l_P) | m/m_P | a (l_P) | E₁/m | de Sitter / Newton at a | a ÷ (πR/2) |
|---|---|---|---|---|---|
| 10 | 0.50 | 16 | 0.016 | 20 | 1.0 |
| 10 | 0.70 | 5.8 | 0.060 | 0.71 | 0.37 |
| 10 | 0.85 | 3.3 | 0.13 | 0.10 | 0.21 |
| 14 | 0.70 | 5.8 | 0.060 | 0.36 | 0.27 |
| 14 | 0.85 | 3.3 | 0.13 | 0.05 | 0.15 |
| 30 | 0.70 | 5.8 | 0.060 | 0.08 | 0.12 |
| 60 | 0.50 | 16 | 0.016 | 0.57 | 0.17 |
| 60 | 0.70 | 5.8 | 0.060 | 0.02 | 0.06 |

Non-relativistic requires E₁/m small; a static background requires the fifth column small; and a must exceed the lattice spacing. After Wick rotation the de Sitter term's sign changes for imaginary time, so it must be fitted, not assumed (judgment).

**Conclusion:** at R = 10–14 only m of about 0.8–0.9 m_P works, where binding is already 10% of the mass and E₁ ∝ m⁵ is not trustworthy. At R of about 30 the window is 0.6–0.8 m_P. A range of masses wide enough to fit an exponent needs R of 60 or so. At fixed spacing the four-volume grows as R⁴: (30/14)⁴ ≈ 21 to (30/10)⁴ = 81 times the present one, and several hundred or more for R = 60.

The Euclidean study's fiducial spacing was about ¼ of a Planck length and its finest about 1/6; its full ensemble set also had coarser spacings, up to about 0.41 Planck lengths [1, Table I], i.e. it resolves short distance better. Causal simulations with spacing near the Planck length cannot resolve a = 3.

## Separating signal from background
1. **Control:** repeat with the Newtonian coupling switched off as far as possible: compute C₂/C₁² on (i) smooth de Sitter triangulations of the same volume, and (ii) factorised averages, G from *different* configurations for the two particles. (ii) has de Sitter and finite-volume effects but no mutual attraction. The signal is the difference. (This control is my suggestion.)
2. **Scaling:** at fixed m vary R. The background term goes as R⁻², the Newton term does not.
3. **Fit:** E_b(m, R) = A m^α + B/(mR²)·… with α free, then extrapolate in volume and spacing as [1] does.

## What it has been checked against
- `gr-limit` (Newton's law): a design, not a result. `inverse-square-short-range`, `newton-quantum-correction`: far out of reach. Others: not applicable.

## How it differs from existing approaches
- [1] (Euclidean): α = 4.6(9), G = 15(5) in its lattice units, Planck length 3.9(7) fiducial spacings. Spectral dimension below four on its lattices makes α smaller before extrapolation: it expects about m² in three dimensions.
- [4] (causal): derives how a point mass changes the volume profile and discusses implementation. It is a one-mass observable, with an upper bound on the mass.
- [5] lists Newtonian gravity as untested here. Reported earlier matter work: a particle's loop on causal triangulations with N₄ = 20,000 [3].
- Searched: the papers held for the survey and the earlier cells' searches.

## What it predicts
General relativity: α = 5 and a coefficient G²/4, with the *same* G that the de Sitter volume profile's fluctuations give. The last part is the new, sharp test: two independent measurements of G on one lattice.

## What would kill it
- **The approach fails** if, after volume and spacing extrapolation, α is incompatible with 5 at 3σ while the large-scale dimension is 4; if E_b is negative (repulsion); or if G from binding differs from G from the volume profile.
- **The design fails** if the factorised control shows the same "binding", if no plateau in T appears before the blob ends (T ≲ πR), or if larger volumes don't separate background and signal.
- **Not failure:** α of about 2–4 on present lattices, expected if the effective dimension there is about three [1].

## Not done
No simulation was run. The R-dependence of the background is classical and crude. I did not cost the computer time.

## Sources
1. Dai, Laiho, Schiffer & Unmuth-Yockey 2021, "Newtonian Binding from Lattice Quantum Gravity", arXiv:2102.04492, abstract, Secs. II–III, V, Eqs. 8–23, Table I. **Opened** in part.
2. Ambjørn, Görlich, Jurkiewicz & Loll 2007, arXiv:0712.2485v2. **Abstract opened** for the survey.
3. Loll 2019, arXiv:1905.08669v1, Secs. 2 and on Wilson loops. Review. **Opened** in part.
4. Khavkine, Loll & Reska 2010, arXiv:1002.4618v2, abstract, Sec. 5. **Opened** in part.
5. Cooperman 2014, arXiv:1410.0670, closing pages. **Opened** in part for the survey.
