# A route to 41/(10π) in asymptotic safety

- id: frg-newton-41
- status: speculative

## The idea
Asymptotic safety uses a scale-dependent effective action Γ_k that interpolates between short distance and the full answer at k = 0. The quantum correction to Newton's law is a long-distance, non-analytic effect. Such effects come from the last stretch of the flow, where the theory is ordinary general relativity, so the fixed point should not matter. One part of the number has already been obtained this way. The route is to add the matter lines and take k → 0 before reading off the potential.

## Assumptions
1. The flow reaches, for k well below the Planck scale, the Einstein–Hilbert action with the measured G and negligible Λ, coupled minimally to two heavy scalars.
2. The graviton is the only massless field. Others add their own terms.
3. Gauge (Ward) identities hold at k = 0.
4. The observable is the low-energy scattering amplitude of the two scalars, and its Fourier transform, as in [1]. Units ħ = c = 1.

## Mathematical structure
**Target, diagram by diagram** [1, Eqs. 22, 27, 30, 36, 37, 43, 44]. Writing V = … + c G²m₁m₂/(πr³):

| Diagrams (harmonic gauge) | c |
|---|---|
| Box and crossed box | −47/3 |
| Triangles | +28 |
| Double seagull | −22 |
| Vertex, massive loop | −5/3 |
| Vertex, graviton loop | +26/3 |
| Vacuum polarisation (with ghosts) | −43/30 |
| **Sum** | **−41/10** |

I read the magnitudes from [1]. The signs use c = −(coefficient of log q² in the amplitude)/2 from the amplitudes I could read there, and the sum is an exact check (computed). Without vacuum polarisation the rest is **−8/3** (computed). The split depends on the gauge; the sum should not.

**What the flow has given.** [2] runs the one-loop flow of the non-local form factors of R² and R_{μν}R^{μν}, takes k → 0, and finds Φ = −(MG₀/r)[1 + 43G₀/(30πr²)] [2, Eq. 41]. It says this is the known graviton and ghost vacuum-polarisation result, that vertex terms are absent because the source is classical, and that the choice of gauge parameters (both 1) matters. So one entry of the table is reproduced.

**One-loop flow, all entries (shown here).** In the one-loop approximation the flow is
∂_t Γ_k = ½ STr[(S⁽²⁾ + R_k)⁻¹ ∂_t R_k] = ½ ∂_t STr ln(S⁽²⁾ + R_k),
since S does not run. Integrating from Λ_UV to 0,
Γ₀ = Γ_Λ + ½ STr ln S⁽²⁾ − ½ STr ln(S⁽²⁾ + R_Λ).
The last term has all modes below Λ_UV screened, so it is analytic in external momenta q ≪ Λ_UV, if the heavy fields are regulated too. Its only effect is local. The middle term is the ordinary one-loop effective action. If S contains the two scalars, its 1PI functions include the triangle, seagull, box, vertex and vacuum-polarisation loops. **So the one-loop flow with matter gives the same non-analytic terms as [1], whatever regulator is used.** This step is standard reasoning. It assumes a suitable regulator and the gauge fixing of [1], and I have not checked it diagram by diagram.

**Full flow (argued only).** Contributions from k ≫ q are regulated in the infrared at k and expand in q²/k², giving analytic terms, which are contact terms or corrections suppressed by the Planck scale. Those from k ≲ q occur where assumption 1 holds and G_k − G₀ is of relative order G₀k². Corrections to the coefficient are then of relative order G₀q² and vanish as q → 0.

## The concrete steps
1. Add ½(∂φ)² + ½m²φ² for two scalars, keeping the fluctuation field h distinct from the background.
2. Compute the k → 0 form factors of φφh and φφhh at one loop with the method of [2]. Target, in harmonic gauge: −5/3 + 26/3 from vertices, +28 and −22 from triangles and seagulls.
3. Add the box. Target −47/3 in total, for the full box and crossed box, with no Born subtraction, as in [1, Eq. 22].
4. Check: sum −41/10, and the same sum in a second gauge.
5. Repeat with running G_k in the flow, and test that the coefficient does not move. [2] names this as a first step beyond one loop.

## What it has been checked against
- `newton-quantum-correction`: vacuum-polarisation part matched by [2]; the rest argued through the identity above, not computed.
- `gr-limit`: assumed. `graviton-spin2`: a massless pole is assumed.
- Others: not yet checked.

## How it differs from existing approaches
- [2] is the closest, and does the propagator part. My `asymptotic-safety/newton-quantum-correction` cell missed it when this was written; it now cites it.
- [3] builds amplitudes from form factors and says propagators alone do not fix them, which is the same point as steps 2–3.
- Putting G(k = 1/r) into Newton's law is *not* this route. [4] says it gives the opposite sign. [2] says it reproduces the form for a point source by dimensional analysis only, and in general fails for an extended source.
- Searched: two web searches and the papers already held; no full flow calculation found.

## What it predicts
41/(10π) with gravitons alone, with no free parameter, for every trajectory that satisfies the assumptions. So it can't distinguish asymptotic safety from effective field theory, as the library entry says. Its value is as a test the approach could fail.

## What would kill it
1. Step 4 giving another sum, or a gauge-dependent one.
2. Ward identities not restored at k = 0. [4] says the related shift identities lack a satisfactory solution, and that several Newton couplings can differ at low energy. If the h-couplings to matter and to itself differ, the table's entries are weighted differently and the sum changes.
3. An extra massless mode at k = 0, or non-locality of the 1/□ type.
4. A non-negligible Λ: [2]'s expansion is about flat space. The observed Λ matters only at cosmological distance (judgment), but the order of limits k → 0, Λ → 0 needs care.
5. Reading off the potential at k ≠ 0. [2, Eq. 40] shows the spurious, dominant and oscillating terms this gives.

## Derived, argued, assumed
- **Derived:** the arithmetic; the one-loop identity.
- **From sources:** the table, 43/(30π), the failure of k = 1/r.
- **Argued:** the insensitivity of the full flow.
- **Assumed:** 1–4.

## Sources
1. Bjerrum-Bohr, Donoghue & Holstein 2003, arXiv:hep-th/0211072, Sec. 3, Eqs. 18–44. **Opened.**
2. Satz, Codello & Mazzitelli 2010, "Low energy Quantum Gravity from the Effective Average Action", arXiv:1006.3808v2, Sec. 4, Eqs. 29–44, conclusions. **Opened** in part.
3. Draper, Knorr, Ripken & Saueressig 2020, arXiv:2007.04396v1, Secs. 5.1, 5.4. **Opened** in part.
4. Bonanno et al. 2020, "Critical reflections on asymptotically safe gravity", arXiv:2004.06810, Secs. III E, VII D. **Opened** in part.
