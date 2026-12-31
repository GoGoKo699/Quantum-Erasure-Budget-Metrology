# Reading an unknown phase on the full circle

An equal superposition of charges $`0`$ and $`N`$ responds strongly to a small phase change. Yet shifting the phase by $`2\pi/N`$ leaves the entire state unchanged. To locate a phase anywhere on the circle, we need to know how much coherence survives **between neighboring charges**.

Use the [parallel exposure and location flags](model.md). A preparation can include any protected reference. For this preparation let $`F`$ denote its local quantum Fisher information (QFI), and let

```math
R=\inf_{\text{readouts}}\ \sup_{\theta\in[0,2\pi)}
\mathbb E_\theta\left[4\sin^2\frac{\hat\theta-\theta}{2}\right]
```

be the smallest worst-phase risk. The expectation includes every erasure and every outcome. The global readout has no nominal phase. The local and global tests are alternatives on the same preparation, with one readout per trial.

Take a known count law, with uniformly random positions conditional on the count. For a fixed count, the same optima apply to worst-case positions, since one can average in the converse and attain the bounds on every subset. The erasure mechanism is independent of the probe and phase.

## The finite tradeoff

Let $`q_j`$ be the initial probability of total charge $`W=j`$, and $`u_j=\sqrt{q_j}`$. Given $`W=j`$, denote by $`B_j(k,l)`$ the probability of erasing $`k`$ ones and $`l`$ zeros in the computational basis. For count probabilities $`p_t`$ this is

```math
B_j(k,l)=p_{k+l}\frac{\binom jk\binom{N-j}l}{\binom N{k+l}},
\qquad 0\le k+l\le N .
```

For independent erasures with probability $`p`$, this is the product of the two binomial laws with trial counts $`j,N-j`$ and rate $`p`$. Write $`K,L`$ for these erased counts, $`e_j`$ for the unit vector with components $`\sqrt{B_j(k,l)}`$, and $`z_j=u_j e_j`$. Extend $`z`$ and $`u`$ by zero outside the charge range.

**For every preparation with law $`q`$**, the following bounds hold. One preparation attains both with alternative readouts.

```math
\begin{aligned}
F &\le 4\,\mathbb E_q[\mathrm{Var}(W\mid K,L)],\\
R &\ge C_N(q)=\sum_{j=-1}^{N}\|z_{j+1}-z_j\|^2\\
&=\sum_{j=-1}^{N}(u_{j+1}-u_j)^2
 +\sum_{j=0}^{N-1}u_j u_{j+1}\|e_{j+1}-e_j\|^2 .
\end{aligned}
```

The two terms in the risk bound measure variations in the charge amplitudes and information that escaped to the loss environment. Thus one can minimize risk subject to a lower bound on local Fisher information, or maximize local Fisher information subject to an upper bound on risk, by varying just $`q`$. The isolated global optimum needs **no protected register**. It is $`2-\lambda_{\max}(A)`$, with $`A`$ real symmetric tridiagonal, zero diagonal and $`A_{j,j+1}=\langle e_j,e_{j+1}\rangle`$. Indeed $`C_N(q)=2-u^\mathsf{T}Au`$, and taking absolute values can only increase the Rayleigh quotient. For independent loss this matrix is the [two-mode optical matrix](../references/RELATED_WORK.md#global-phase-estimation) of Kołodyński and Demkowicz-Dobrzański.

## Converse for arbitrary probes

Purify the input and give the receiver the purification and a classical record $`y`$ of the erased sites and their entire computational string. Discarding this extra information reproduces the original experiment. Each subnormalized branch is pure, with phase-independent probability. For QFI its weighted contribution is four times the branch probability times the conditional variance of $`W`$. Forgetting the refinement down to $`(K,L)`$ can only increase the expected conditional variance. This is the [local sampling argument](optimal-probe.md#converse).

For global risk, the uniform phase average bounds the worst case from below. In branch $`y`$ expand the vector as $`\sum_j e^{-ij\theta} v_{y,j}`$. The squared norm of $`v_{y,j}`$ is the joint probability of $`y`$ and $`W=j`$. For a phase estimate from a POVM $`M_y`$, the first moment $`\int e^{i\hat\theta}M_y(d\hat\theta)`$ is a contraction. Indeed the absolute value of any matrix element is at most the product of the vector norms by Cauchy–Schwarz for the positive effects and normalization.

Averaging $`\cos(\hat\theta-\theta)`$ over the phase selects only adjacent $`j`$ in the Born probabilities. Its total expectation is at most

```math
\sum_{j=0}^{N-1}\sum_y\|v_{y,j}\|\|v_{y,j+1}\|
\ \le\ \sum_{j=0}^{N-1}u_j u_{j+1}\langle e_j,e_{j+1}\rangle .
```

The last inequality applies Cauchy–Schwarz separately within each $`(k,l)`$ class of records. The sums of squared norms in a class are $`q_j B_j(k,l)`$, even for a nonsymmetric input, because the erased subset is uniform. The cost is twice one minus the cosine score. Expanding the squared differences gives the claimed risk bound.

## A receiver for both tasks

Use amplitudes $`u_j`$ on the symmetric Dicke vectors $`|D_j^N\rangle`$. To attain both bounds at finite $`N`$, coherently attach a register storing $`j\bmod N`$. When $`t\lt N`$ sites are lost, subtract the survivor charge from the register modulo $`N`$. The resulting label is $`k`$, the lost charge, and the operation preserves all coherence within that sector. Given $`t`$ and $`k`$ the possible survivor charges are $`h=j-k`$. Their amplitudes, up to a common factor and phase, are

```math
u_j \sqrt{B_j(k,t-k)}\,e^{-ih\theta}.
```

This follows from the [Dicke decomposition](optimal-probe.md#probe-and-receiver). Conditional on a fixed set of $`t`$ erasures one divides by $`\sqrt{p_t}`$ before normalizing the $`k`$ branches. The local tangent measurement attains the variance bound.

For the global measurement with $`m=N-t`$ survivors, use the POVM on their symmetric subspace

```math
\frac{d\phi}{2\pi}|c_\phi\rangle\langle c_\phi|,
\qquad
|c_\phi\rangle=\sum_{h=0}^{m} e^{-ih\phi}|D_h^m\rangle,
\qquad \hat\theta=\phi .
```

Integrating gives the identity there. The error distribution depends only on $`\phi-\theta`$. Its first cosine moment is exactly the sum of adjacent amplitude products in each normalized branch, since the amplitudes at zero phase are nonnegative. The same measurement works for every $`k`$, so omitting the register altogether still attains the global bound on the resulting mixture. At $`t=N`$ the receiver gives a uniform random answer, with risk two and zero QFI.

## Four sensors with one erasure

For $`N=4,t=1`$, the off-diagonal weights are

```math
(A_{0,1},A_{1,2},A_{2,3},A_{3,4})
=\left(\frac{\sqrt 3}{2},\frac{\sqrt 6+\sqrt 2}{4},
\frac{\sqrt 6+\sqrt 2}{4},\frac{\sqrt 3}{2}\right).
```

The optimum is $`0.3825868172\ldots`$, slightly above the lossless three-sensor risk $`2-2\cos(\pi/5)=0.3819660113\ldots`$. By contrast, the even-charge probe in the [local example](../learning/WORKED_EXAMPLE.md) attains local QFI four but has global risk two. It cannot distinguish phases separated by $`\pi`$.

The [weak-erasure theorem](weak-erasure.md) asks when this conflict persists even if the preparation is free to approach the local optimum gradually.

## One probe for every loss count

A single symmetric probe with no protected storage and a single phase readout attain the optimal risk order for every announced erasure count, including counts approaching the full array size. See the [derivation and assumptions](unknown-count.md).
