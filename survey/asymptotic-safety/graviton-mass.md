# Asymptotic safety × graviton-mass

- verdict: consistent

## Basis
Calculations in this approach find a massless graviton. Fehre and others compute the spectral function directly in Lorentzian signature and find a massless one-graviton peak plus a continuum, with no ghost or tachyonic instabilities [1]. Glaviano finds a single pole at q² = 0 [2], and a 2026 review reports analytic work where the spin-2 propagator has only a massless pole [3]. A zero mass passes automatically. Because these are truncated, gauge-fixed results, and I found no general derivation or test against the bound, I chose `consistent`.

## Sources
1. Fehre, Litim, Pawlowski & Reichert 2021, "Lorentzian quantum gravity and the graviton spectral function", arXiv:2111.13232, abstract, cosmological-constant section, conclusion. **Opened** in part.
2. Glaviano 2026, arXiv:2606.13098v2. Preprint. **Abstract and introduction opened.**
3. Eichhorn 2026, arXiv:2606.21522, unitarity section, Fig. 11. Review. **Opened** in part.
4. Bonanno, Denz, Pawlowski & Reichert 2021, arXiv:2102.02217. **Opened** in full (note `sources/notes/2102.02217.md`).
5. Bonanno et al. 2020, "Critical reflections on asymptotically safe gravity", arXiv:2004.06810, Sec. IX. Review by proponents. **Opened** in part.
6. Donoghue 2020, "A Critique of the Asymptotic Safety Program", arXiv:1911.02967v3, Sec. V. **Opened** in part.

## Special cases and limits
- **Mass parameters in the flow:** [1]'s flow has a mass parameter that interpolates between a fixed-point value and −2Λ/k² in the infrared. That is an off-shell effect of expanding around flat space with Λ: it acts like a mass term for AdS, and a negative mass squared for dS. Computed: √Λ for the measured value is about 2 × 10⁻³³ eV in mass units, some ten orders of magnitude below the entry's bound. It is not a graviton mass.
- **Heavy extra modes:** a local four-derivative action has a massive spin-2 ghost and, with R², a scalar. [5] says that truncations at finite order in momenta generically show such modes, and that they are not suitable for judging unitarity. If real they would be separate particles, tested by `inverse-square-short-range`.
- **Why massless in general:** diffeomorphism invariance forbids a mass term, if it survives the regulated flow (judgment). [5] says the Ward identities that control this do not have a satisfactory solution at present.
- **Frequency band:** none of these papers discusses 10–1000 Hz. A massless pole implies no dispersion there beyond higher-curvature terms (my inference; see `gw-speed`).

## Disputes
- **Propagators or physics?** [4] proves the background graviton's spectral function must have negative parts, if it has a spectral representation, and argues that the fluctuating one enters cross sections. The fluctuating one has a massless peak, but as an input: [4] sets the cosmological constant to zero (Sec. V B). [5] says unitarity is "currently unclear" and that gauge-field spectral functions need not be positive.
- **Continuation:** [6] warns that truncations without tachyons will likely have poles that obstruct continuation from Euclidean to Lorentzian signature. [1] works in Lorentzian signature and reports no propagator poles in its on-shell flows at Λ = 0; in its off-shell AdS computation the flow of f_h diverges, a continuum effect the authors expect to vanish on-shell.
- I found no published claim that asymptotic safety predicts a nonzero graviton mass.

Searched 30 November 2026.
