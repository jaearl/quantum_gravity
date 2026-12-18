# Attack on `form-factor-horizon-entropy`: the correction is right, and it is published; kill conditions 1 and 4 do not fire

Attacker: jaearl (not the author). How fatal: **not fatal to the result; fatal to its novelty.** Outcome needs-change, route prior-work.

**Verdicts.** Kill condition 1 (the identities holding in some reading): **does not fire**; both hold together only in flat space. Kill condition 4 (a consistency condition fixing F₃): **does not fire**; but for non-constant F₃ the formula is evaluated off shell on Schwarzschild, which the note does not say. The note's corrected formula is Eq. 18 of the authors' own later paper [2], and Myung [3] drew the note's conclusion in 2017.

## What the note says

> "[1] then uses (g^{rr}R^{tt} + g^{tt}R^{rr}) = −R and −2R^{rtrt} = R … On Schwarzschild the second identity reads 4Gm/r³ = 0." (S1)

> "So F₃ is free at tree level and enters the entropy." (S1)

## 1. The components (target 1)

Conventions: metric −f dt² + dr²/f + r² dΩ², signature (−,+,+,+), R^ρ_σμν = ∂_μ Γ^ρ_νσ − …, R_μν = R^ρ_μρν (sphere has R > 0). **Computed** with sympy from the Christoffel symbols (check block):

| quantity | value |
|---|---|
| g^{rr}R^{tt} + g^{tt}R^{rr} | f″ + 2f′/r |
| −2R^{rtrt} | −f″ |
| R | −f″ − 4f′/r + 2(1 − f)/r² |

These are the note's. [1] writes (TeX source, below its Eq. 9) "(g^{rr}R^{tt} + g^{tt}R^{rr}) = −g_{ab}R^{ab} = −R" and "−2R^{rtrt} = … g^{ab}g^{cd}R_{dacb} = R", with a, b over t and r only. The first equality of each line is correct; the second replaces a trace over the two normal directions by the full trace, dropping the angular parts.

- **Sign conventions.** Both identities are linear in curvature, so reversing the sign of the Riemann tensor or the signature changes nothing.
- **When each holds.** The first needs f = 1 − c/r (Schwarzschild, both sides zero); the second f = 1 − c/√r. Both: flat space (check block).

## 2. Prior work (target 2)

- **The same authors, six months later** [2, Sec. 3–4] (TeX source). They split R into the normal part g^{ab}R_{ab} and the angular part and reach, for the same action, an entropy with (2F₁ + F₂ + 2F₃) g^{ab}R_{ab} plus "2α(F₁ g^{m̄n̄}R_{m̄n̄} − F₃ g^{ab}g^{m̄n̄}R_{m̄an̄b})". With the table above that bracket is the note's −4F₁G^t_t + 4F₃f′/r (check block). They then argue that on Schwarzschild "all R_{θθ} components will vanish" and drop both terms. The F₃ term is a Riemann component, −2f′/r, and does not vanish; no reason is given, and [2] does not say [1] is corrected.
- **Myung 2017** [3] (TeX source), redoing [1]: the entropy "is not given purely by the area law but includes an additional contribution depending on the power of d'Alembertian operator". With F₁ = F₃ it gives A/4G [1 + 4α(f₀/r_H² − 3f₁/(M²r_H⁴) + 12f₂/(M⁴r_H⁶) − 276f₃/(M⁶r_H⁸) + …)], at lowest order the note's Gauss–Bonnet shift. **Computed** (check block): □ⁿ(r_H/r³) at the horizon is −3/r_H⁴, 24/r_H⁶, −396/r_H⁸, so [3]'s 12 and 276 should be 24 and 396; its own displayed operator for n = 2 gives 24.
- An arXiv search (Wald entropy with infinite derivative) returned no erratum; [1] has one arXiv version.

So S1 is not new; it should cite [2, Eq. 18] and [3].

## 3. Is F₃ fixed? (target 3)

Nothing I opened fixes it: [2, Sec. 2] has the single constraint 2F₁ + F₂ + 2F₃ = 0. But [3, Sec. 2] adds what the note lacks: "if F₃ = 0 … all Ricci-flat spacetimes including the Schwarzschild black hole are exact solutions", and if F₃ is non-local "the Schwarzschild spacetime may not be a solution and thus, the contribution to entropy is considered as an off-shell one". So:

- constant F₃ (with F₁ = F₃, F₂ = −4F₃ it is the Gauss–Bonnet term): Schwarzschild is a solution and the shift 4παf₃₀/G is on shell;
- non-constant F₃: the higher terms are Wald's formula on a metric that does not solve the equations. "Higher orders act on 2Gm/r³ and do not vanish" is then not an entropy.

F₃ is free, but only for constant F₃ is S1 on shell. Not checked: [3]'s source for exactness.

## Changes needed

1. S1: cite [2] and [3]; drop the claim of a new correction.
2. S1, second bullet: mark the higher-order F₃ terms as off shell.
3. Kill condition 1: remove. Kill condition 4: note the exact-solution condition.

## What was tried

- A convention making both identities hold: none.
- Not done: S2 and S3; Wald's formula for non-local actions (kill condition 3); the published version of [1].

```check
import sympy as sp
t, r, th, ph, c = sp.symbols('t r theta phi c'); f = sp.Function('f')(r)
x = [t, r, th, ph]; g = sp.diag(-f, 1 / f, r ** 2, r ** 2 * sp.sin(th) ** 2); gi = g.inv()
G = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[k]) + sp.diff(g[d, k], x[b]) - sp.diff(g[b, k], x[d])) for d in range(4)) / 2
       for k in range(4)] for b in range(4)] for a in range(4)]
def Rm(a, b, m, n):                                    # R^a_{b m n}
    return sp.diff(G[a][n][b], x[m]) - sp.diff(G[a][m][b], x[n]) + sum(G[a][m][e] * G[e][n][b] - G[a][n][e] * G[e][m][b] for e in range(4))
Ric = sp.Matrix(4, 4, lambda b, n: sp.simplify(sum(Rm(a, b, a, n) for a in range(4))))
R = sp.simplify(sum(gi[i, i] * Ric[i, i] for i in range(4)))
f1, f2 = sp.diff(f, r), sp.diff(f, r, 2)
assert sp.simplify(R - (-f2 - 4 * f1 / r + 2 * (1 - f) / r ** 2)) == 0
A = sp.simplify(gi[1, 1] * gi[0, 0] ** 2 * Ric[0, 0] + gi[0, 0] * gi[1, 1] ** 2 * Ric[1, 1])
assert sp.simplify(A - (f2 + 2 * f1 / r)) == 0
Rrtrt = sp.simplify(gi[1, 1] ** 2 * gi[0, 0] ** 2 * g[1, 1] * Rm(1, 0, 1, 0))     # all indices up
assert sp.simplify(-2 * Rrtrt + f2) == 0
normal = sp.simplify(gi[0, 0] * Ric[0, 0] + gi[1, 1] * Ric[1, 1]); assert sp.simplify(A + normal) == 0
sub = lambda e, F: sp.simplify(e.subs(f, F).doit())
assert sub(A + R, 1 - c / r) == 0 and sub(-2 * Rrtrt - R, 1 - c / r) != 0          # first holds on Schwarzschild, second not
assert sub(-2 * Rrtrt - R, 1 - c / sp.sqrt(r)) == 0 and sub(A + R, 1 - c / sp.sqrt(r)) != 0
assert sub(-2 * Rrtrt - R, 1 - c / r) == sp.simplify(-2 * c / r ** 3 * -1)         # 2c/r^3 = 4Gm/r^3
ang = sp.simplify(R - normal); mixed = -2 * f1 / r                                 # g^{ij}R_ij and R^{ai}_{ai}
Gtt = (r * f1 + f - 1) / r ** 2
assert sp.simplify(2 * ang + 4 * Gtt) == 0 and sp.simplify(-2 * mixed - 4 * f1 / r) == 0
assert sp.simplify(sum(gi[0, 0] * gi[i, i] * g[0, 0] * Rm(0, i, 0, i) + gi[1, 1] * gi[i, i] * g[1, 1] * Rm(1, i, 1, i) for i in (2, 3)) - mixed) == 0
rH = sp.symbols('r_H', positive=True); F = 1 - rH / r
box = lambda e: sp.simplify(sp.diff(r ** 2 * F * sp.diff(e, r), r) / r ** 2)
E = rH / r ** 3
assert [sp.simplify(e.subs(r, rH) * rH ** (2 * n + 4)) for n, e in enumerate((box(E), box(box(E)), box(box(box(E)))))] == [-3, 24, -396]
d1, d2 = sp.diff(E, r), sp.diff(E, r, 2); Fp, Fpp = sp.diff(F, r), sp.diff(F, r, 2)
assert sp.simplify((2 * Fp ** 2 * d2 + (2 * Fp ** 2 / r + Fp * Fpp) * d1).subs(r, rH) - 24 / rH ** 6) == 0   # the operator displayed in [3]
```

## Sources

1. Conroy, Mazumdar & Teimouri 2015, arXiv:1503.05568. **Opened** (TeX source): the metric, Eqs. 9 and 10 and the text between, the constraint and the conclusion.
2. Conroy, Mazumdar, Talaganis & Teimouri 2015, arXiv:1509.01247. **Opened** (TeX source): Secs. 3 and 4 (the entropy), the constraint in Sec. 2 and the appendix.
3. Myung 2017, arXiv:1702.00915. **Opened** (TeX source): in full except the remark on shadows.
4. In this repository: the note attacked.
