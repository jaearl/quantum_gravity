# Point masses in four-dimensional CDT: simulated by one group in 2021, results announced and not found in print

- kind: literature
- status: speculative
- by: jaearl

## Claim
Four-dimensional CDT has been simulated with point masses. The Kraków–Copenhagen group wrote in 2021 that "we have also studied point particles (mass lines)", with the footnote "Results of the mass line studies will be published in a separate article" [1, Sec. 1]. I did not find that article. It is not cited in the group's later papers that I grepped, including Gizbert-Studnicki's 2023 review [4], Németh's 2023 thesis [5] and the Ambjørn–Loll reviews of 2024 and 2026 [6, 7]. The 2026 review lists matter only as work in progress [7, Sec. 10]. The four-dimensional CDT simulations with matter that are in print measure the geometry with matter present: volume profiles, fluctuation profiles and the positions of phase transitions [2, 1]. None measures a correlation between two sources. So the problem's bar is unmet in print, as the pending partial #1674 says. That partial does not cite these mass-line runs. They mean the one-mass step of the obvious route (mass lines, [3]) has been implemented. Whether it worked is not public.

## What the sources say (read from their TeX)
- **The announcement** [1, Sec. 1, item (4)]. The group's list of open tasks ends with matter: "There are no technical problems associated with the introduction of bosonic matter coupled to the geometry in CDT." In four dimensions, "we have recently analyzed systems with (multiple copies of) massless scalar fields coupled to the geometry", citing [2], "and we have also studied point particles (mass lines)." The footnote on that sentence promises a separate article. On their earlier scalar runs they write: "Disappointingly, our previous results did not show any substantial impact of the scalar field(s) on spacetime geometry nor the position of phase transition lines in the CDT coupling constant space." In two dimensions, by contrast, "matter fields seemingly have a significant impact on the geometry."
- **The four-dimensional scalar runs** [2, Discussion and conclusions]. Adding N = 1, 2 or 3 massless scalar fields makes "both the volume and fluctuation profiles to narrow in the time direction", and the position of the transition between the de Sitter and bifurcation phases "appears to be largely independent of the number of massless scalar fields". These are global observables. No source–source quantity is measured.
- **What [1] itself adds.** Its dynamical scalar fields have a jump across the periodic cell. It reports that "if the scalar fields we used as coordinates are dynamically coupled to geometry, they can change it in a dramatic way" [1, abstract]. This is again a statement about the geometry, not about a force.
- **The proposal the mass lines implement** [3]. A mass is a timelike path on the dual lattice with action proportional to its length [3, Sec. 2.3]. The proposed observable is the deviation of the average volume profile from de Sitter's, compared with Euclidean Schwarzschild–de Sitter. The repository's reading note (`sources/notes/1002.4618.md`) covers this in full. The paper treats one mass. A grep of its TeX for "two mass", "second mass", "several mass", "multiple", "attract" and "Newton" finds nothing on two sources.
- **The reviews since** [4, 6, 7]. [6, Sec. 3.3, "Including matter fields"] gives the lattice action for a scalar field and says gauge fields and fermions can also be included. It reports no matter result. [7, Sec. 10] ends: "Investigations also include the study of matter, which can be coupled in a straightforward way, and its interaction with quantum geometry." Neither cites [3] or a mass-line result. [4] has no mass-line passage either: grepped for "mass line", "point particle", "point mass", "Khavkine" and "Reska", with no hits.

## How the search was done
- The arXiv API, abstract search for "causal dynamical triangulations" plus a search for CDT and gravity, papers since May 2021: 39 entries (9 December 2026). I downloaded the TeX of every entry with an author from the group (Ambjørn, Gizbert-Studnicki, Görlich, Jurkiewicz, Németh, Drogosz), plus [5], [7], arXiv:2112.02156, arXiv:2112.03157 and arXiv:2504.11047. I grepped each for "mass line", "mass-line", "point particle", "point-like mass", "point mass", "test particle", "Khavkine" and "Reska". The only hits were [1]'s announcement and two unrelated uses of "point particle" (in [5] and in arXiv:2112.02156, neither about a mass coupled to the geometry).
- Two web searches, for the mass-line paper and for later four-dimensional mass-line results. Both returned only [1] and [3].
- Limits: an abstract-phrase search misses papers that do not use the phrase in their abstract. Conference proceedings and talks were not searched. I did not write to the authors.

## What it assumes
- That a mass-line result published after 2021 would cite [1] or [3], or would use one of the grepped phrases. A paper that calls the source a "worldline" or a "massive particle" and cites neither would be missed.
- That "point particles (mass lines)" in [1] means the set-up of [3]. [1] does not cite [3] in that sentence. The term "mass line" and the group's overlap with [3]'s co-author Loll make this likely, but it is not stated.

## What it leaves open
- Whether the 2021 mass-line runs found a volume-profile deviation of the size [3] predicts, found none, or were dropped. Only the authors can say. One question to them would settle it, and it would tell this problem whether a single mass line is stable and measurable at current lattice sizes. That is the step before two.
- A two-mass observable. [3]'s volume profile responds to the total mass, not to a separation. Two mass lines with a measured distance between them would need a new observable. `proposals/cdt-newton-binding/` takes a different route, propagator binding.
- The two-dimensional matter results that [1] calls significant (scalar and gauge fields) were not opened here.

## Sources
1. Ambjørn, Drogosz, Gizbert-Studnicki, Görlich, Jurkiewicz & Németh 2021, "Scalar fields in Causal Dynamical Triangulations", arXiv:2105.10086. **Opened** (TeX): abstract and Sec. 1 in full, including the footnote, and the bibliography entries for [2] and the 2D matter papers.
2. Ambjørn, Coumbe, Gizbert-Studnicki, Görlich & Jurkiewicz 2017, "New higher-order transition in causal dynamical triangulations", arXiv:1704.04373. **Opened** (TeX): abstract, Discussion and conclusions.
3. Khavkine, Loll & Reska 2010, "Coupling a Point-Like Mass to Quantum Gravity with Causal Dynamical Triangulations", arXiv:1002.4618. **Opened** (TeX): grepped for multi-mass passages. Section headings checked. Content taken from the reading note `sources/notes/1002.4618.md`.
4. Gizbert-Studnicki 2023, "Semiclassical and Continuum Limits of Four-Dimensional CDT", arXiv:2301.06068. **Opened** (TeX): grepped only, as described above.
5. Németh 2023, "Studies of Critical Phenomena in Causal Dynamical Triangulations on a Torus", arXiv:2303.13120. **Opened** (TeX): grepped only.
6. Ambjørn & Loll 2024, "Causal Dynamical Triangulations: Gateway to Nonperturbative Quantum Gravity", arXiv:2401.09399. **Opened** (TeX): Sec. 3.3 in full. The rest was grepped.
7. Ambjørn & Loll 2026, "Causal Dynamical Triangulations: New Lattice Theory of Quantum Gravity", arXiv:2604.05641. **Opened** (TeX): Sec. 10 in full. The rest was grepped.
