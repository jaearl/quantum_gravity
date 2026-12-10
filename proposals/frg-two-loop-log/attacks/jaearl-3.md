# Attack on frg-two-loop-log, revision 2: the factor of two, the matter test, and what is left

- attacker: jaearl
- outcome: needs-change
- route: prior-work

## What the proposal says
"The factor of two between them is unresolved, probably normalisation." "Separate infrared logarithms: repeat with a different infrared regulator, and compare matter contents, where b should change as N_b − N_f." "The number to beat is −43/42". "What I keep as new is the target stated as −K/4, the non-local route, the infrared step and the matter test."

## 1. Eqs. 42 to 45 are as stated
In [1]: g_C3 = [G_N k²](A − 43/(645120π³) ln G_N k²) (Eq. 42), A = −3.988 × 10⁻⁶ (Eq. 43), perturbative ∂_t g_C3 = 2g_C3 + g_N/(7680π³) (Eq. 44), flow −43 g_N/(322560π³) (Eq. 45). Eq. 45 follows from Eq. 42 with ∂_t g_N = 2g_N: the slope is −2 · 43/645120 (computed). 43 · 7680/322560 = 43/42.

## 2. The factor of two is not the action's normalisation
Derived from the entry's −K/4. One insertion of c_R3 √−g R³ gives M(++++) = −60 i c_R3 (κ/2)⁴ T² stu [2, Eq. 6]. The two-loop amplitude has −(κ/2)⁶ (i/(4π)⁴) stu T² (N_b − N_f)/8 · ln μ² [2, Eq. 13]. Writing the second as a μ-dependent c_R3:

c_R3 = (κ/2)² (N_b − N_f) ln μ² / (480 (4π)⁴), so μ ∂c_R3/∂μ = (κ/2)² (N_b − N_f)/(240 (4π)⁴).

That is [2, Eq. 14]. With κ² = 32πG [2, Eq. 1] it is G (N_b − N_f)/(7680π³), and 2G/(7680π³) = G/(3840π³) for pure gravity. Check: 60 · 209/1440 = 209/24, the pole in [2, Eq. 8].

The two actions are normalised alike. [2, Eqs. 1, 5]: −(2/κ²)√−g R + c_R3 √−g R³, and −2/κ² = −1/(16πG). [1, Eq. 6]: −R/(16πG_N) + G_C3 C³, same contraction, neither coupling rescaled. On Ricci-flat metrics Weyl equals Riemann. Both slopes are per ln of the scale (μ ∂/∂μ; t = ln k). No factor of two comes from the action or the operator.

[1, Eq. 44] equals [2, Eq. 14] with N_b − N_f = 1, or its derivative with respect to ln μ² instead of ln μ. [1] shows no derivation, so I can't tell which. If [2] is right, the ratio is **−43/84**, not −43/42: the flow's slope is about half the perturbative one.

**Sign not established.** Eq. 14's sign reads the amplitude's explicit ln μ² as the coupling's running; requiring the sum of loop and counterterm to be μ-independent gives the opposite sign for the renormalised coupling. [2] is Lorentzian (+−−−) and [1] Euclidean; I did not check their curvature conventions. "Opposite sign" rests on [1]'s Eq. 44 alone.

## 3. The matter test can't separate infrared logarithms
The logarithm comes from a two-particle cut: one-loop all-plus amplitude times a tree [2, Sec. III]. The one-loop amplitude is proportional to N_b − N_f [2, Eq. 16], and so is the cut's normalisation [2, Eq. 19]. The cut "has an infrared divergence" from soft graviton exchange, and the subtracted soft terms carry the same factor [2, Eqs. 22–23]. So the infrared singularity scales as N_b − N_f, as b does. Changing the matter content rescales both together; step 4's second half separates nothing.

## 4. What is left of the four items
- **The target as −K/4.** Not new: [1, Eq. 44] is that target, given with citations to [2] and its predecessor; section 2 shows −K/4 and the slope are one statement.
- **The non-local route.** The need is published twice. [1]: a comparison "requires approximation schemes other than a derivative expansion". [3] finds for scalar scattering that a derivative expansion "fails quantitatively to predict the correct Wilson coefficients in massless theories", that it can fail for "purely gravitational couplings", and that "only momentum-dependent computations can resolve these issues". The four-graviton slope is not computed in [1], or in [3] as far as its abstract says.
- **The infrared step.** It came from attack jaearl-2; [3] reports that "gravitational logarithms can dominate the infrared regime".
- **The matter test.** Fails (section 3).

What remains is a work plan for one uncomputed number.

## How fatal
Needs a stated change.

1. Replace "probably normalisation" by section 2, and give the number to beat as −43/42 on [1]'s Eq. 44 or −43/84 on [2]'s Eq. 14. Say that the sign is unchecked.
2. Drop the matter test as a separator, or say what in it distinguishes the soft term.
3. Claim only the plan as new; cite [3].

## What I tried that did not work
- Did not fix the sign, and did not read [3] beyond its abstract.
- No new search for a momentum-dependent four-graviton flow.

## Sources
1. Baldazzi, Falls, Kluth & Knorr 2023, arXiv:2312.03831 (ar5iv HTML), Eqs. 6, 30, 37–38, 42–45 and the text around them. **Opened**; those parts read.
2. Bern, Chi, Dixon & Edison 2017, arXiv:1701.02422 (ar5iv HTML), Secs. II–IV, Eqs. 1–36. **Opened**; read.
3. Knorr 2026, arXiv:2602.21285v2. **Opened**, abstract only.
