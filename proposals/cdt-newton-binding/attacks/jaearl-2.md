# CDT binding design: curvature radius and usable time

**Outcome: needs-change. Route: inconsistency.** The proposal says “I take ‘17 to 28 Planck lengths in size’ [2] as a diameter” and “At R of about 30 the window is 0.6–0.8 m_P.” The first is an identifiable conversion error; the second is a candidate range for simulations, not a demonstrated measurement window.

**Independent table check.** In Planck units the reduced mass is m/2 and the coupling is m². Thus a=2/m³, E₁=m⁵/4, and the ratio of potential magnitudes at a is q=2/(m¹⁰R²). Values below give (R,m): a, E₁/m, q, 2a/(πR).

    (10,.50): 16.000, .01563, 20.480, 1.019
    (10,.70):  5.831, .06003,   .708, .371
    (10,.85):  3.257, .13050,   .102, .207
    (14,.70):  5.831, .06003,   .361, .265
    (14,.85):  3.257, .13050,   .052, .148
    (30,.70):  5.831, .06003,   .079, .124
    (60,.50): 16.000, .01563,   .569, .170
    (60,.70):  5.831, .06003,   .020, .062

All eight rows agree to rounding. The potential ratio is not the force ratio: differentiating the two potentials gives 2q. At R=30,m=.60 this gives q=.368 and a force ratio .735. At the same point the full pole-to-pole time πR spans only πR m⁵/4=1.83 inverse binding energies. Even this optimistic extent exceeds the available central fitting interval. These diagnostics do not establish a plateau.

**Which diameter?** Ambjørn et al., arXiv:0712.2485, Fig. 1, Eq. (3), and discussion following Eq. (13), give V₄=(√5/96)N₄ a_lat⁴=8π²R⁴/3, and ℓ_P≈.47 a_lat. Substituting N₄=45,500 and 362,000 gives R/ℓ_P=5.36 and 9.00. Their quoted 17–28 equals πR (intrinsic antipodal distance), not 2R. At their spacing the m=.85 orbit spans only 1.53 lattice spacings; m=.70 spans 2.74. Dai et al., arXiv:2102.04492, immediately before Sec. V, give ℓ_P=(3.9±.7) fiducial spacings and finest spacing ≈ℓ_P/6, confirming the proposal's distinct Euclidean inputs.

**Reach.** At the largest calibrated 2007 ensemble, R=30 needs (30/9.00)⁴≈123 times the four-volume: 4.47×10⁷ total simplices, or 7.15×10⁸ at R=60. Ambjørn et al., Phys. Rev. D 110, 126006 (2024), plot up to 720,000 (4,1)-type simplices at Δ=0. Those are a subset and the bare couplings differ. This is not a like-for-like record; neither paper demonstrates the target radius. Recalibrate R and ℓ_P for each ensemble before costing a run.

**Wick rotation.** Khavkine, Loll & Reska, arXiv:1002.4618, Sec. 3, give the Euclidean static metric with f=1−2GM/r−r²/R². Rotating static time changes the signature, not the relative signs inside f. This one-source geometry supplies no two-body Euclidean binding shift: derive the shift for the proposed slice correlator or measure it on matched control geometries. For T counted in steps, its log-slope is a_t E_b, so divide by the proper time step to quote physical energy. The manuscript's multiplication has incorrect dimensions.

**What survived.** The hydrogen calculation, tabulated potential ratios and fourth-power volume scaling hold. The independent-G comparison remains worth testing. A costed radius calibration, a control for curvature, and evidence of a time plateau must precede a feasibility claim.
