# When a locally optimal probe can also locate a phase

Suppose each of $`N`$ sensors is independently erased with probability $`\lambda/N`$ after one parallel phase exposure. Keep the expected number of erasures $`\lambda\ge 0`$ fixed as $`N`$ grows. The receiver sees all erased locations. The preparation may use protected memory of any dimension.

Let $`F_N^*`$ be the [optimal local QFI](loss-distributions.md) under this loss law. For a given preparation let $`F_N`$ be its local QFI and $`R_N`$ its [full-circle risk](global-phase.md), with cost $`4\sin^2((\hat\theta-\theta)/2)`$. We can choose either readout after preparing the probe. We ask how accurately it can locate a completely unknown phase if it is already as sensitive as possible around a calibrated phase.

## The transition

A single sequence of preparations achieves both goals
```math
F_N/F_N^*\longrightarrow 1,\qquad R_N=O(N^{-2})
```
**if and only if** $`\lambda\gt\lambda_c`$, where $`\lambda_c=17.71304372458\ldots`$ solves
```math
\mathbb E_{T\sim\mathrm{Pois}(\lambda_c)}
     \frac{16-T}{(4+T)^2}=0 .
```

Above the threshold even a probe **without protected memory** suffices. At or below it, every sequence with $`F_N/F_N^*\to 1`$ has $`N^2 R_N\to\infty`$. If the local objective is dropped, the best global risk has order $`N^{-2}`$ at every fixed $`\lambda`$.

The distinction comes from the shape of the excitation distribution. A locally optimal probe must retain uncertainty about the total charge after sampling the erased bits. With few losses, this rewards large amplitudes near the two ends of the charge range. Locating an unknown phase also requires small changes between neighboring amplitudes, including the jumps to zero outside that range. More erasures lower the local benchmark and eventually suppress the edge amplitudes enough to meet both demands.

## Which distribution does local optimality force?

For $`T\sim\mathrm{Pois}(\lambda)`$ define
```math
D(a,\lambda)=\mathbb E\frac{4a^2-T}{(2a+T)^2},
\qquad a\ge 0 ,
```
using the value one at $`T=0`$. Set $`a=0`$ if $`D(0,\lambda)\ge 0`$. Otherwise let $`a`$ be its unique positive zero as a function of the first argument. Indeed for $`t\gt0`$ each summand has derivative $`4t(2a+1)/(2a+t)^3\gt0`$, and the limit of $`D`$ at infinity is one.

**Every** sequence with $`F_N/F_N^*\to1`$ has a common limit for the distribution of $`X=W/N`$, the initial charge fraction. For $`a\gt0`$ it is $`\mathrm{Beta}(a,a)`$, with density $`x^{a-1}(1-x)^{a-1}/\mathrm B(a,a)`$. At $`a=0`$ it has equal masses at zero and one.

To prove this, take any weakly convergent subsequence of the charge laws on $`[0,1]`$, with limiting measure $`\mu`$. At each finite size the [best possible](global-phase.md#the-finite-tradeoff) $`F_N/(4N^2)`$ for the given charge law equals the expected conditional variance of $`X`$ given the erased counts. In the limit this becomes
```math
\mathcal V(\mu)=\mathbb E_\mu[\mathrm{Var}(X\mid T,K)],
\qquad T\sim\mathrm{Pois}(\lambda),\quad
K\mid X,T=t\sim\mathrm{Bin}(t,X),
```
where $`T`$ is independent of $`X`$. Indeed for each fixed $`t`$ the hypergeometric likelihood converges uniformly to the binomial likelihood. Sampling with replacement differs from sampling without replacement by at most the collision probability $`t(t-1)/(2N)`$. In each posterior term, a squared unnormalized first moment divided by the event probability is at most that probability and extends continuously to zero. The tails in $`t`$ are uniformly negligible since the count has mean $`\lambda`$ and $`X`$ is bounded. Conversely, discretizing any $`\mu`$ on the charge mesh attains its limiting value with tagged Dicke probes. Compactness now gives
```math
\lim_{N\to\infty} F_N^*/(4N^2)=\max_\mu\mathcal V(\mu).
```
The limit is positive even from the no-loss term for an endpoint superposition. Every subsequential law of a locally asymptotically optimal probe must therefore be a maximizer.

Consider the estimator $`d=(K+a)/(T+2a)`$ of $`X`$, taking $`d=1/2`$ when $`T=a=0`$. Conditional on $`X=x,T=t`$ its squared-error risk is
```math
\frac{t x(1-x)+a^2(1-2x)^2}{(t+2a)^2}
```
with the corresponding direct value $`(x-1/2)^2`$ at the exceptional point. Averaging gives a constant plus $`D(a,\lambda)(x-1/2)^2`$. For positive $`a`$ this risk is constant and the beta law gives posterior mean $`d`$. At $`a=0`$ risk is maximal at the endpoints and their equal mixture has posterior mean $`d`$ on its support. In either case the indicated prior reaches the upper bound given by the estimator's maximum risk.

Every maximizing prior must hence have posterior mean $`d`$. If $`\lambda\gt0`$ every fixed count occurs with positive probability. Using $`K=T=t`$ gives the moment equations
```math
\mathbb E X=\tfrac12,\qquad
\mathbb E X^{t+1}=\frac{t+a}{t+2a}\mathbb E X^t
\quad(t\ge1).
```
They also hold for events of zero probability by multiplying through by the probability. These moments determine the law since polynomials are dense in the continuous functions on $`[0,1]`$. For $`\lambda=0`$, maximizing variance alone forces the equal endpoint mixture. This proves the claimed uniqueness without assuming that the probe is symmetric.

## The obstruction at the edges

Write $`u_j=\sqrt{\Pr(W=j)}`$ and pad the endpoints by zeros at $`j=-1,N+1`$. Suppose $`N^2R_N`$ is bounded along a subsequence. Interpolate $`\sqrt N u_j`$ linearly at nodes $`j/N`$ and extend by zero. For this function $`f_N`$, direct integration gives
```math
\int |f_N'|^2=N^2\sum_j (u_{j+1}-u_j)^2\le N^2R_N,
\qquad
\int f_N^2=1-\tfrac16\sum_j (u_{j+1}-u_j)^2 .
```
The derivative bound gives uniform equicontinuity by Cauchy–Schwarz. On a fixed interval containing the supports, a further subsequence converges uniformly and its derivatives converge weakly in $`L^2`$. The limit $`f`$ is nonnegative, vanishes at both ends of $`[0,1]`$, and has square-integrable weak derivative. In other words $`f\in H_0^1(0,1)`$. Riemann sums identify $`\mu(dx)=f(x)^2 dx`$.

The endpoint prior is impossible. For $`0\lt a\le1`$ the beta square root fails the zero boundary condition. For $`a\gt1`$ its squared derivative near zero is asymptotic to a positive constant times $`x^{a-3}`$, integrable exactly for $`a\gt2`$. This proves the necessity, including logarithmic divergence of the derivative integral at equality.

Now $`a\gt2`$ precisely when $`D(2,\lambda)\lt0`$. For positive $`\lambda`$, divide $`e^\lambda D(2,\lambda)`$ by $`\lambda^{16}`$. Terms with $`t\lt16`$ are positive and strictly decreasing and terms with $`t\gt16`$ are negative and strictly decreasing. The sum decreases from positive infinity to negative infinity. This proves uniqueness of the transition. Truncation at $`t=100`$ in the unscaled exponential series bounds the remaining absolute tail by $`\lambda^{101}/[101!(1-\lambda/102)]`$ for $`\lambda\lt102`$. The [rational checks](../verification/verify_global.py) bracket the root between $`17.71304372458`$ and $`17.71304372459`$.

## What exact local equality costs

Let $`R_N^{\mathrm{eq}}`$ be the smallest global risk over preparations with **exactly** $`F_N=F_N^*`$. Then
```math
R_N^{\mathrm{eq}}=
\begin{cases}
\Theta(1) & a=0,\\
\Theta(N^{-a}) & 0\lt a\lt 2,\\
\Theta(N^{-2}\log N) & a=2,\\
\Theta(N^{-2}) & a\gt2.
\end{cases}
```
For example, at $`\lambda=2`$ the exponent is $`a=0.385332\ldots`$. These rates concern exact equality. For an unspecified rate of approach to the local optimum, the preceding obstruction alone does not impose the same powers of $`N`$.

### The unique finite charge law

For $`N\ge2`$ and $`N\gt\lambda`$, take $`T\sim\mathrm{Bin}(N,\lambda/N)`$. For a shape parameter $`b\ge0`$, the finite sampling estimator is
```math
d_N=\frac{(1+2b/N)K+(1-T/N)b}{T+2b}.
```
Again take $`1/2`$ if $`T=b=0`$. Conditional on $`X=x,T=t`$, its bias is $`(1-t/N)b(1-2x)/(t+2b)`$ and its variance follows from hypergeometric sampling. Consequently the coefficient of $`(x-1/2)^2`$ in its count-averaged risk is
```math
D_N(b)=\mathbb E\left[
\frac{4b^2(1-T/N)^2-(1+2b/N)^2T(N-T)/(N-1)}
     {(T+2b)^2}\right],
```
with the same value one at $`T=0`$. Choose $`a_N=0`$ if $`D_N(0)\ge0`$, otherwise choose the positive root. For $`0\lt t\lt N`$ the first term increases and the magnitude of the subtracted term decreases with $`b`$. The limit as $`b\to\infty`$ of the integrand is $`(N-t)(N-1-t)/(N(N-1))`$, nonnegative and positive for $`t=0`$. This proves existence and uniqueness when a positive root is needed.

For $`b=a_N\gt0`$, the beta-binomial prior
```math
q_j=\binom Nj\frac{\mathrm B(j+b,N-j+b)}{\mathrm B(b,b)}
```
has posterior mean $`d_N`$ for $`X`$, by [beta conditioning](loss-distributions.md#one-preparation-attains-all-the-conditional-bounds). The equalizer argument above proves optimality. At $`b=0`$ use equal endpoint masses. Every exact local optimizer must give the same posterior mean. For positive $`b`$, take $`T=N-1`$ and $`K=j`$. Only $`W=j,j+1`$ are possible. The posterior probability of $`W=j+1`$ must be $`(b+j)/(2b+N-1)`$, giving
```math
(j+1)(b+N-j-1)q_{j+1}=(N-j)(b+j)q_j .
```
This holds even for null events and determines every probability by normalization. For $`b=0`$ and positive loss, $`\mathbb E[X\mid K,T=1]=K`$ forces support at the endpoints, with equal weights by $`T=0`$. At zero loss the variance argument suffices. Thus $`R_N^{\mathrm{eq}}=C_N(q)`$ for this unique law, using the tagged preparation. The rare count $`N-1`$ was used only for exact equality.

On bounded $`b`$ intervals $`D_N(b)=D(b,\lambda)+O_\lambda(1/N)`$ uniformly. For $`t\ge1`$ the coefficient error in the fraction is $`O(1/N)`$ after division by $`(t+2b)^2`$, since $`1-(1-t/N)^2\le2t/N`$. Replacing the count law costs $`O_\lambda(1/N)`$ by coupling each Bernoulli trial with a Poisson variable of the same mean at discrepancy $`O_\lambda(N^{-2})`$. Strict positivity of the limiting derivative near a root then gives $`a_N=a+O_\lambda(1/N)`$, including a root at zero. For a strictly positive value at zero the endpoint choice eventually persists.

### The two contributions to risk

For fixed $`a\gt0`$, gamma function ratios in the beta-binomial law give, uniformly for $`0\le j\le N/2`$,
```math
q_j\asymp N^{-a}(j+1)^{a-1},
\qquad
\frac{q_{j+1}}{q_j}-1
=\frac{(a_N-1)(N-2j-1)}{(j+1)(N-j-1+a_N)} .
```
Indeed $`\Gamma(m+b)/\Gamma(m+1)\asymp(m+1)^{b-1}`$ by Stirling's formula uniformly for $`b`$ in a compact positive interval, and $`(a_N-a)\log N=o(1)`$. The right half follows by symmetry. Using $`(\sqrt r-1)^2=(r-1)^2/(\sqrt r+1)^2`$, the squared differences of $`u_j`$ sum to at most a constant times
```math
N^{-a}\left(1+\sum_{j=1}^{\lfloor N/2\rfloor}j^{a-3}\right).
```
The boundary term $`q_0`$ matches this order below $`a=2`$. At and above two, the same sum up to $`N/4`$ gives a lower bound up to constants by the displayed ratio. When $`a=0`$, either the law is an endpoint mixture or $`a_N=O(1/N)`$ and
$`q_0=\frac12\prod_{h=1}^{N-1}(h+a_N)/(h+2a_N)\to1/2`$.
The risk then has constant order.

For the second contribution, adjacent binomial laws obey
```math
\|e_{j+1}-e_j\|^2\le
\frac{p}{1-p}\left(\frac1{j+1}+\frac1{N-j}\right),
\qquad p=\lambda/N .
```
Indeed under $`Z\sim\mathrm{Bin}(m,p)`$ the likelihood ratio of $`m-1`$ trials to $`m`$ trials is $`r=(m-Z)/(m(1-p))`$. Then $`\mathbb E(1-\sqrt r)^2\le\mathbb E(1-r)^2=p/[m(1-p)]`$. The two affinities multiply for independent loss counts, so the squared distances add as an upper bound. Summing with weights $`u_j u_{j+1}`$ gives $`O(N^{-1-a})`$ for $`0\lt a\lt1`$, $`O(N^{-2}\log N)`$ at one and $`O(N^{-2})`$ above one. This proves all four rates and establishes sufficiency with a protected tag.

For the global task alone, sampling any smooth unit profile supported strictly inside $`(0,1)`$ and normalizing its charge amplitudes makes both sums $`O(N^{-2})`$. The first sum is always at least $`2-2\cos(\pi/(N+2))`$, the smallest eigenvalue of the tridiagonal matrix with diagonal two and adjacent entries minus one, as seen on the discrete sine basis.

## Removing protected memory

For $`a\gt0`$ take the same Dicke amplitudes $`\sqrt{q_j}`$ **without a tag**. The [global measurement](global-phase.md#a-receiver-for-both-tasks) still attains $`C_N(q)`$. We show that the local QFI divided by $`F_N^*`$ tends to one. At $`a=0`$ an untagged superposition of the two endpoints already attains the limiting local optimum by the equalizer proof.

Fix $`t`$ erased positions. In the untagged survivor state, let $`B`$ have columns $`b_k`$ for the pure branches of erased charge $`k=0,\ldots,t`$, taken at nominal phase zero and including their probability amplitudes. By beta conditioning the entries at surviving charge $`h`$ are nonnegative and satisfy
```math
b_k(h)^2=\Pr(K=k\mid T=t)\,
\mathrm{BB}(N-t,a_N+k,a_N+t-k)(h),
```
where $`\mathrm{BB}(m,r,s)`$ is the law of the success count in $`m`$ Bernoulli trials with random success parameter distributed as $`\mathrm{Beta}(r,s)`$.

As step functions with value $`\sqrt N b_k(h)`$ on $`[h/N,(h+1)/N)`$ and zero elsewhere, the columns converge in $`L^2`$ to
```math
g_k(x)=c_k x^{(a+k-1)/2}(1-x)^{(a+t-k-1)/2}
\quad (0\lt x\lt1),
```
with positive constants $`c_k`$ and zero outside. Gamma ratios give pointwise convergence of the squared functions away from the endpoints. Their integrals converge to the corresponding beta-binomial branch masses at shape $`a`$. Integrating the minimum with the limiting density therefore gives convergence in $`L^1`$ of the squares, which implies the stated $`L^2`$ convergence.

After division by a common factor the limiting functions are multiples of successive powers of $`\sqrt{x/(1-x)}`$. They are linearly independent, so the inverse of $`G=B^\dagger B`$ stays bounded at fixed $`t`$ for large $`N`$. The crucial identity is
```math
\frac{\int x g_k(x)g_l(x)\,dx}{\int g_k(x)g_l(x)\,dx}
=\frac{a+(k+l)/2}{2a+t}.
```
This mean is exactly halfway between the two individual means. Thus even overlapping branches asymptotically agree on the local readout.

To make this precise, differentiate in the scaled phase $`N\theta`$ and write $`Y`$ for the diagonal matrix of $`h/N`$. Define $`\mu_k=b_k^\dagger Y b_k/\|b_k\|^2`$ and the columns $`V_k=-2i(Y-\mu_k)b_k`$. By the midpoint identity, $`B^\dagger V-V^\dagger B\to0`$. Set
```math
V'=V-\tfrac12 BG^{-1}(B^\dagger V-V^\dagger B).
```
Then $`B^\dagger V'`$ is Hermitian and $`\|V'-V\|_F\to0`$ in Frobenius norm. A Hermitian observable $`H`$ satisfying $`HB=V'`$ is obtained by taking
```math
J=V'G^{-1}B^\dagger,\qquad P=BG^{-1}B^\dagger,
\qquad H=J+J^\dagger-PJP .
```
Here $`PJP`$ is Hermitian and $`J^\dagger B=PJPB`$. By the [variational formula](memory.md#equality-conditions-for-the-erasure-refinement), the score of $`H`$ misses the refined QFI in the scaled parameter by precisely $`\|V'-V\|_F^2`$. Measuring its eigenbasis achieves at least this variational score, by optimizing the classical score on those outcomes. Equivalently the receiver may use the exact symmetric logarithmic derivative of the untagged output. Neither choice needs access to $`k`$.

The scaled QFI is bounded by one. First sum over any fixed finite range of $`t`$, then bound the remaining count probability by the mean divided by the cutoff. The unconditional gap in $`F_N/N^2`$ vanishes. This is a leading-order result. It allows the [strict advantage of a protected qubit](memory.md#a-finite-gap-for-independent-erasures) at finite $`N`$.

## Does one probe attain both best constants?

Even above the transition, the full-circle risk carries a cost for insisting on the best local sensitivity. For $`a\gt2`$, **every** sequence with $`F_N/F_N^*\to1`$ satisfies
```math
\liminf_{N\to\infty}N^2R_N\ \ge\
\frac{(a-1)(2a-1)}{a-2}+\frac{\lambda(2a-1)}{2(a-1)} .
```
The untagged probes just constructed attain this limit. A preparation optimized for the global task alone achieves a strictly smaller constant.

To see this, return to the two sums in $`C_N`$. For $`x=j/N`$ in a compact subinterval of $`(0,1)`$,
```math
N^2\|e_{j+1}-e_j\|^2
=\frac{\lambda}{4x(1-x)}+o(1)
```
uniformly. In the preceding binomial likelihood-ratio argument, $`\mathbb E(1-r)^4=O(N^{-4})`$ since the binomial fourth central moment is bounded for bounded mean and $`m`$ is of order $`N`$. Replacing $`1/(1+\sqrt r)^2`$ by $`1/4`$ in $`\mathbb E[(1-r)^2/(1+\sqrt r)^2]`$ costs $`O(\mathbb E|1-r|^3)=O(N^{-3})`$, using $`0\le r\le 1/(1-p)`$. Multiplying affinities adds just a product correction of order $`N^{-4}`$.

On any bounded subsequence of scaled risks the limiting amplitude $`f`$ is forced to equal the beta square root. Weak lower semicontinuity of derivative energy and the interior limit above, followed by exhaustion of $`(0,1)`$, give the lower bound
```math
\mathcal E(f)=\int_0^1
\left(|f'|^2+\frac{\lambda f^2}{4x(1-x)}\right)dx .
```
For the beta-binomial amplitudes the bound is attained. On any compact interior interval the gamma ratios yield $`\sqrt N u_j\to f(x)`$ uniformly, and the consecutive probability ratio above gives $`N^{3/2}(u_{j+1}-u_j)\to f'(x)`$ uniformly. In the strips of width $`\delta`$ at the two ends the scaled derivative sum is $`O((\delta+1/N)^{a-2})`$ by the power bounds already proved. The scaled loss term is $`O((\delta+1/N)^{a-1})`$ there by the binomial distance bound. Both vanish as the strips shrink after taking the limit. Substitution of $`f(x)=[x(1-x)]^{(a-1)/2}/\sqrt{\mathrm B(a,a)}`$ and the beta integral give the displayed constant.

Finally, a normalized variation of $`f`$ by a smooth function supported in the interior can lower $`\mathcal E`$ unless $`-f''/f+\lambda/[4x(1-x)]`$ is constant there. For $`b=(a-1)/2`$ the term $`-f''/f`$ has an uncancelled inverse-square singularity unless $`b=1`$. At $`b=1`$ the sum is $`(2+\lambda/4)/[x(1-x)]`$, also nonconstant. Choose a small variation of the decreasing sign, preserving positivity. Sampling this profile instead of the beta amplitudes gives the smaller constant by the same interior argument and unchanged edge powers. Thus the compatibility threshold concerns the global **rate**, even when the local **constant** is optimal. The [related-work account](../references/RELATED_WORK.md#global-phase-estimation) traces the inverse-distance potential to earlier phase-estimation and reference problems.
