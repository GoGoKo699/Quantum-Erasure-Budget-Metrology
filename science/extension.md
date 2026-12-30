# Fixed loss counts permit both kinds of precision

A calibrated experiment needs large sensitivity near a known phase. A survey over the full circle needs a probe that distinguishes widely separated phases. Fixing the loss count instead of just its expectation makes these goals compatible even for one loss.

## Statement

Keep the [parallel model](model.md), with exactly $`t\ge1`$ erasures at arbitrary announced positions. For each **fixed** t there are symmetric pure probes on the sensors alone such that

```math
\frac{F_N}{F^*(N,t)}\longrightarrow1,\qquad
R_N=O_t(N^{-2}),\qquad
F^*(N,t)=\frac{N^2}{(1+\sqrt{t(N-1)/(N-t)})^2}.
```

Here $`F_N`$ is worst-pattern local quantum Fisher information and $`R_N`$ the worst-pattern, worst-phase expected cost $`4\sin^2((\hat\theta-\theta)/2)`$. The receiver can switch measurements between these objectives. The benchmark permits arbitrary protected memory by the [fixed-count theorem](optimal-probe.md). The construction also works under a hard cap t by discarding extra survivors. Exact local equality at each finite N is a separate demand.

For independent erasures of probability $`1/N`$, the mean is also one. The [weak-erasure theorem](weak-erasure.md) rules out this combination even with protected memory. The count distribution matters because a fixed t constrains only finitely many moments of a continuous charge profile.

## Matching the right moments

Set $`a=\sqrt t/2`$ and let $`\nu`$ have beta density proportional to $`x^{a-1}(1-x)^{a-1}`$. Define

```math
u_k(x)=\sqrt{\binom tk}\,x^{k/2}(1-x)^{(t-k)/2},\qquad 0\le k\le t.
```

We need a nonnegative smooth unit vector f in $`L^2(0,1)`$, supported strictly inside the interval, whose squared density agrees with $`\nu`$ on all products $`u_k u_l`$ and $`x u_k u_l`$. Matching only the diagonal terms would miss the interference between different possible erased charges.

Here is a finite construction. Use these functions as coordinates of a curve c and work in its affine hull. The integral of c against $`\nu`$ is in the relative interior of the convex hull of the closed curve image on $`[0,1]`$. Otherwise a nonconstant affine functional supporting it at this point would attain its maximum almost everywhere and, by continuity and full support, everywhere. In that affine hull take a sufficiently small cross-polytope centered on the integral. Express each vertex as a convex combination of finitely many curve points. Their union surrounds the target with a strictly positive margin in all unit directions. Move endpoints slightly into the interior and merge duplicates. The margin persists under sufficiently small perturbations of this finite set, by the support function characterization of containment.

Around the distinct nodes take disjoint small intervals. Replace each point by the integral of c against the square of a nonnegative smooth bump of unit squared norm on its interval. The target remains in the convex hull. Solve for nonnegative convex weights and sum the bumps multiplied by their square roots. Disjointness makes the square of the resulting f exactly the required density. This is an existence and finite-dimensional selection argument, with constants allowed to depend on t.

## Preparing the sensors

Take Dicke amplitudes $`q_j^{1/2}=f(j/N)/\sqrt{\sum_i f(i/N)^2}`$ at charges $`0\le j\le N`$. The denominator is asymptotic to $`\sqrt N`$. For any erased set of size t, the survivor state at zero phase is $`BB^\dagger`$, where column k gives the unnormalized branch for k erased excitations,

```math
b_k(h)=\sqrt{q_{h+k}}\,
\sqrt{\frac{\binom{h+k}k\binom{N-h-k}{t-k}}{\binom Nt}},
\qquad 0\le h\le N-t.
```

The ratio is the hypergeometric probability of k at total charge $`h+k`$, obtained by expanding each Dicke vector across the cut. The partial trace removes relative phases between erased charges. A surviving charge h acquires phase $`e^{-ih\theta}`$. Permutation symmetry gives the same model for every pattern. No decoder receives k.

On the support, fixed-length falling factorials divided by their powers of N approach the corresponding powers of $`h/N`$ uniformly. Hence $`\sqrt N b_k(h)`$ approaches $`f(h/N)u_k(h/N)`$ uniformly and inner products converge by Riemann sums. With $`Y=\mathrm{diag}(h/N)`$ and $`G=B^\dagger B`$, moment matching gives

```math
G_{kl}\to\int u_k u_l\,d\nu,\qquad
\frac{(B^\dagger YB)_{kl}}{G_{kl}}
\to\frac{a+(k+l)/2}{2a+t}.
```

The ratio follows by integrating the beta density with the two powers inserted. All limiting entries are positive. The Gram limit is invertible because dividing the functions by $`(1-x)^{t/2}`$ leaves distinct powers of $`\sqrt{x/(1-x)}`$ times constants.

## A local measurement without the erased count

In the parameter $`N\theta`$ the refined information, if k were revealed, is the squared Frobenius norm of the matrix V with columns

```math
V_k=-2i(Y-\mu_k)b_k,\qquad
\mu_k=\frac{b_k^\dagger Y b_k}{\|b_k\|^2}.
```

Its limit is four times the mean square error for drawing X with density $`f^2`$, sampling $`K\mid X\sim\mathrm{Bin}(t,X)`$ and using $`(K+a)/(t+2a)`$. Indeed the columns give those branch weights and the diagonal ratios give exactly these limiting means. For each fixed x the conditional error before averaging is

```math
\frac{t x(1-x)+a^2(1-2x)^2}{(t+2a)^2}
=\frac{1}{4(1+\sqrt t)^2}.
```

This equalizer removes any need for an extra second-moment assumption.

The off-diagonal ratios are midpoints of the diagonal ratios. Consequently $`B^\dagger V-V^\dagger B\to0`$. Apply the [overlapping-branch construction](weak-erasure.md) with

```math
V'=V-\tfrac12 BG^{-1}(B^\dagger V-V^\dagger B),\qquad
J=V'G^{-1}B^\dagger,\qquad P=BG^{-1}B^\dagger .
```

Then $`B^\dagger V'`$ is Hermitian and $`\|V'-V\|_F=o(1)`$. The Hermitian observable $`H=J+J^\dagger-PJP`$ satisfies $`HB=V'`$, as follows by multiplying by B and using the Hermitian identity. For $`\rho=BB^\dagger`$ the scaled derivative is $`\dot\rho=(VB^\dagger+BV^\dagger)/2`$. Thus

```math
2\mathrm{Tr}(\dot\rho H)-\mathrm{Tr}(\rho H^2)
=\|V\|_F^2-\|HB-V\|_F^2 .
```

Measuring H achieves at least this much classical Fisher information by completing the square in each outcome score. This reaches the limiting benchmark. Rotation of the measurement handles any nominal phase.

## A global measurement on the same state

Use the covariant phase measurement on the surviving symmetric subspace with seed vector having all entries one in charge order. Rotate the seed by the reported phase and integrate its outer product against normalized circle measure, giving the identity. The risk is independent of the true phase. The first Fourier coefficient of the outcome density gives

```math
R_N=2-2\sum_{h,k}b_k(h)b_k(h+1)
=\sum_{h\in\mathbb Z,k}(b_k(h+1)-b_k(h))^2 ,
```

with zero continuation. The compact support keeps the hypergeometric factors uniformly away from endpoint singularities. On a slightly larger interior interval their square roots are smooth functions of $`h/N`$ with derivatives bounded uniformly in N, by the same fixed-length products. Neighboring amplitudes thus differ by $`O_t(N^{-3/2})`$, including the zero continuation. Summing proves the global claim.

## A profile for one loss

For $`t=1`$, an alternative is $`f(x)\propto x(1-x)|2x-1|^{5/2}`$. Under its squared density the variable $`(2X-1)^2`$ has beta law with parameters 3 and 3, so the variance of X is 1/8. Symmetry and this variance give the diagonal means 1/4 and 3/4. The cross mean is 1/2. These identities and a nonsingular Gram matrix suffice, even without matching the entire list of integrals. For global risk each square-root branch is this profile times either $`\sqrt{(h+1)/N}`$ or $`\sqrt{1-h/N}`$ with the corresponding charge shift. Equivalently the two profiles sampled at j are $`f(j/N)\sqrt{j/N}`$ and $`f(j/N)\sqrt{1-j/N}`$. Both have bounded derivative and vanish at the endpoints.

Run the [NumPy calculation](../verification/check_extension.py) with `python3 verification/check_extension.py`. It diagonalizes the untagged state for one loss. The [related literature](../references/RELATED_WORK.md) includes [Kołodyński and Demkowicz-Dobrzański](https://arxiv.org/abs/1006.0734) on the covariant phase cost and [Hayashi, Liu and Yuan](https://arxiv.org/abs/2110.01844) on global precision under noise. The additional step here is to smooth a finite collection of moments that preserves the local readout on overlapping branches.
