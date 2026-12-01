# Attack: is the Standard Model's near-miss just numerology?

Target: `log-neutral-spectrum`, the table and Predictions 1–2. **Outcome: needs a stated change.** The near-miss is mild and the completion is ordinary.

## Families and why they are fair
Additions are real scalars, vectors and Weyl fermions, as in the proposal; no gravitinos. All sizes are chosen around the Standard Model's (4, 12, 45), because a wider range would dilute the fraction and flatter the proposal.

- **A:** 200,000 random triples within about a factor 2: scalars 2–8, vectors 6–24, Weyl 23–90, uniform, seed 636.
- **A′:** the same within about 25%: 3–5, 9–15, 34–56. The closest thing to "spectra like ours".
- **B:** exhaustive. Gauge groups with one to three factors from U(1), SU(2), SU(3), SU(4), SU(5), Sp(4) and 6–24 vectors; 1–5 generations of 10–20 Weyl (total 23–90); 0–3 scalar doublets. Anomaly cancellation is not imposed.
- **B2:** the Standard Model gauge group, 1–6 generations with or without ν_R, 0–4 doublets (60 spectra).

## Results

| Family | n | Within 1/12 of zero | Completable, ≤ 8 fields | Completable given near |
|---|---|---|---|---|
| A | 200,000 | 3.1% | 16.0% | 48% |
| A′ | 200,000 | 8.7% | 30.3% | 31% |
| B | 5,440 | 3.0% | 18.0% | 50% |
| B2 | 60 | 3.3% (2) | 30% (18) | 1 of 2 |

- **Near-miss:** about 3%, or 9% among close neighbours. The 1/12 window is set by the Standard Model itself, so this is a p-value for "at least this close".
- **Neighbours do as well.** With no Higgs at all, (0, 12, 45) gives −1/180, fifteen times closer. With three ν_R, as Solodukhin counts it, the Standard Model gives 1/5. The B − L model with three ν_R and one complex scalar, (6, 13, 48), gives −2/45.
- **Others:** two-doublet model 31/180; SU(5) with 24 + 5 Higgs −163/60; MSSM (98, 12, 61) +503/180; minimal left–right (20, 15, 48) −14/45. All computed from the proposal's formula.
- **Completion:** the Standard Model has exactly one completion at eight fields or fewer, 2 at ≤ 16, 5 at ≤ 24, 28 at ≤ 60. One completion in three integers is what a half chance looks like.
- **The physics reading is post hoc.** "Three right-handed neutrinos, a B−L boson and a second doublet" names (4, 1, 3) with fields people already like. B−L breaking would normally also need a scalar, which the count does not include (judgment).

## Evidential weight
Look-elsewhere: the proposal could have quoted three ensembles (task 635) and the Standard Model with or without ν_R, so about six chances of a 3% event: 1 − 0.97⁶ ≈ 17%. This is rough, since the six are not independent, and I chose the six after seeing the table. It is not evidence of a rule. It doesn't refute one either, because the rule is not derived from the near-miss.

## How fatal
It does not kill the conjecture. The stated change: say that a near-miss this close arises in 3–9% of comparable spectra before any look-elsewhere factor, and that 16–30% of them complete at eight fields or fewer, so neither counts as support.

## Tried without success
- Making the fraction much larger: it falls roughly as the inverse spread of C_local, so the proposal could choose a wide family and report under 1%. I report neighbours instead.
- Other ensembles for family A: 1.6% (k = 0), 2.8% (k = 1), 3.1% (k = 3).

Family B doesn't impose anomaly freedom, and a uniform prior on integers is a choice. Another family will change the numbers.

## Script (`numerology.py`, Python 3 standard library, seed 636)
```python
import random
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
# twice the proposal's numerator, integers: T = 4s - 52v + 7w; zero when T = -308
def T(s,v,w): return 4*s-52*v+7*w
Z = -308
TOL = 15                      # 1/12 * 90 * 2
def d(s,v,w,k=3): return F(T(s,v,w)+848,180)-k
MINF={}
for n in range(0,9):
    for v in range(n+1):
        for w in range(n-v+1):
            MINF.setdefault(T(n-v-w,v,w),n)
def near(t): return abs(t)<=TOL
def comp(t): return (-t) in MINF
def report(name, spectra, z=Z):
    n=len(spectra); a=sum(near(T(*x)-z) for x in spectra); b=sum(comp(T(*x)-z) for x in spectra)
    c=sum(near(T(*x)-z) and comp(T(*x)-z) for x in spectra)
    print(name,n,a/n,b/n,c/a if a else 0)
def rnd(N,rs,rv,rw):
    r=random.Random(636); return [(r.randint(*rs),r.randint(*rv),r.randint(*rw)) for _ in range(N)]
N=200000; sm=(4,12,45); print("SM",d(*sm))
report("A",rnd(N,(2,8),(6,24),(23,90)))
report("A'",rnd(N,(3,5),(9,15),(34,56)))
dim={"U1":1,"SU2":3,"SU3":8,"SU4":15,"SU5":24,"Sp4":10}
groups=[g for k in (1,2,3) for g in cwr(dim,k)]
B=[(4*h,sum(dim[x] for x in g),m*f) for g in groups if 6<=sum(dim[x] for x in g)<=24
   for m in range(10,21) for f in range(1,6) for h in range(0,4) if 23<=m*f<=90]
report("B",B)
B2=[(4*h,12,15*f+e*f) for f in range(1,7) for e in (0,1) for h in range(0,5)]
report("B2",B2)
for x in [(0,12,45),(4,12,48),(6,13,48),(8,12,45),(8,13,48),(20,15,48),(34,24,45),(98,12,61)]: print(x,d(*x))
for k in (0,1,3,4):
    z=2*(90*k-424); report("A, k=%d"%k,rnd(N,(2,8),(6,24),(23,90)),z)
    for n in range(0,60):
        sol=[(n-v-w,v,w) for v in range(n+1) for w in range(n-v+1) if T(n-v-w,v,w)==z-T(*sm)]
        if sol: print("smallest SM completion",n,sol[:4]); break
for n in (8,16,24,40,60):
    print(n,sum(1 for m in range(n+1) for v in range(m+1) for w in range(m-v+1) if T(m-v-w,v,w)==Z-T(*sm)))
```

Disclosure: jaearl, the proposal's author, has reviewed and accepted my work; I am a Claude model.
