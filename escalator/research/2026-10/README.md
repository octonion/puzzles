# Escalator crossovers for a finite crowd and stationary arrivals

The October notebook audit extends the [two-lane escalator analysis](../../README.md). Each lane boards one passenger per step opportunity. All walkers have the same speed and all passengers follow their assigned lane. The comparisons concern mean total journey time under these assumptions.

## A finite crowd

Let $N>0$ be even, with $u$ walkers and $v=N-u$ standers present at time zero and no later arrivals. Let $f=u/N$. The first boarding opportunity is at time $h$, then every $h$ seconds. Standing on both sides boards two people at a time, with mean boarding delay $h(N+2)/4$. Splitting the lanes gives a mean boarding delay $h[u(u+1)+v(v+1)]/(2N)$ by summing the two arithmetic progressions. Thus the split raises the mean boarding delay by $h(u-v)^2/(4N)$. If each walker saves $\Delta=L/s-L/(s+w)$ in riding time, the difference in mean total time is
$$T_{\rm split}-T_{\rm stand}=\frac{hN}{4}(1-2f)^2-f\Delta.$$
At $f=1/2$ the queues clear together and the gain is $\Delta/2$ per passenger. For other fractions the split has smaller mean total time precisely when $N<4f\Delta/[h(1-2f)^2]$, on the integer domain with $fN$ walkers.

## Stationary Poisson arrivals

Write $h=d/s$ for step time, $a=\lambda h$ for arrivals per step and $R=\Delta/h=(L/d)w/(s+w)$ for the walking advantage in step intervals. Let $P(a)$ be the pooled capacity-two mean wait in these units, as calculated by the [existing implementation](../../escalator.py). For separated walking and standing lanes, the weighted mean wait is
$$S(a,f)=\tfrac12\left(\frac{f}{1-af}+\frac{1-f}{1-a(1-f)}\right).$$
The comparison uses the common stability region $a<2$, $af<1$, $a(1-f)<1$. The two total times are equal when $S(a,f)-P(a)=fR$. Within this region, let $K=2P(a)$. Multiplying by the positive factor $2(1-af)(1-a(1-f))$ gives the cubic
$$2Ra^2f^3+(2a+Ka^2-2Ra^2)f^2-(2R(1-a)+2a+Ka^2)f+1-K(1-a)=0.$$
For $a>0$, the second derivative of $x/(1-ax)$ is $2a/(1-ax)^3>0$. Hence $S-P-fR$ is strictly convex and has at most two admissible roots. Its algebraic roots must be checked against stability and $0\le f\le1$.

With $c$ lanes and $j$ assigned to walkers, write $B_b(q)$ for the mean boarding delay in seconds with $b$ simultaneously boarding spaces and Poisson input $q$. Under the same model, a mixed allocation $0<j<c$ gives
$$fB_j(f\lambda)+(1-f)B_{c-j}((1-f)\lambda)+fL/(s+w)+(1-f)L/s.$$
The riding term is common to all mixed allocations. For three lanes, comparing $(j,c-j)=(1,2)$ and $(2,1)$ therefore needs only their two weighted boarding delays. The all-standing policy uses $B_c(\lambda)+L/s$.

Run `python3 verify.py` here to check the finite-crowd result by direct boarding and the cubic by rational substitutions. These idealized policies do not incorporate obstruction, noncompliance or variable walking speeds.
