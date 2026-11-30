# Phase sensing before unequal dual-rail loss

## Model and result

Prepare $`N`$ distinguishable logical qubits and a protected, signal-free register. Each qubit acquires a phase once from the generator $`|1\rangle\langle1|`$. A known, parameter-independent basis change then aligns $`|0\rangle,|1\rangle`$ with the right singular vectors of the calibrated rail propagator $`A`$. Equivalently, the sensing basis may already be aligned at preparation. Each encoded qubit undergoes the same independent loss channel. A known survivor basis change gives the surviving operator $`D=\operatorname{diag}(\sqrt{s_0},\sqrt{s_1})`$, where $`s_x`$ are the eigenvalues of $`A^\dagger A`$. The receiver obtains the vacuum flags and retained systems. Baths are inaccessible and every shot counts. The sensing step is complete before this loss pulse. An implementation with an unaligned sensing basis, a drive applied while the unknown phase accumulates, correlated baths, or different survival probabilities across sites requires separate treatment. Basis changes, flag readout and protected storage are additional resources outside the bounded pulse interval.

Let $`W`$ count logical ones in the initial state and let $`K,L`$ be the erased counts of logical ones and zeros in a mathematical refinement. For law $`q`$ on $`\{0,\ldots,N\}`$, their likelihood is

```math
B_{k,l}(w)=\Pr(K=k,L=l\mid W=w)
 = \binom wk\binom{N-w}{l}
 (1-s_1)^k s_1^{w-k}(1-s_0)^l s_0^{N-w-l}.
```

Terms outside the support are zero, and $`0^0=1`$ on the support. The maximum local quantum Fisher information (QFI) over probes with arbitrary protected memory is

```math
F^*_{\mathrm{raw}}(N;s_0,s_1)=4\max_{q\in\Delta_N}\mathbb E_q[\operatorname{Var}(W\mid K,L)].
```

An $`N`$-level protected register always suffices. This is a finite concave maximization. For each observed pair, the objective uses $`\sum_w q_wB_{k,l}(w)w^2-(\sum_w q_wB_{k,l}(w)w)^2/\sum_w q_wB_{k,l}(w)`$, with the fraction zero at zero probability. A maximum exists by continuity on the simplex.

## Converse and receiver

Take a pure input, with a purifying reference added to the protected receiver for an upper bound if necessary. Give the receiver the logical basis string $`X_E`$ of the raw-erased set $`E`$. This is a refinement of the channel obtained by separating the vacuum block into erased-bit Kraus operators $`\sqrt{1-s_x}|e\rangle\langle x|`$. Each refined branch is pure, its probability is phase independent, and its phase generator is the surviving charge $`W-|X_E|`$. Its charge variance is the classical charge variance for computational-basis probabilities of the input conditioned on $`Y=(E,X_E)`$. The refined QFI is $`4\mathbb E\operatorname{Var}(W\mid Y)`$, upper bounding the QFI with only location flags.

This expected variance is the minimum mean squared error over estimators of $`W`$ from $`Y`$. Each fixed estimator's risk is linear in the input bit-string law. The infimum is concave and permutation invariant when all sensors use the same channel. Averaging a law over permutations therefore preserves or raises the bound. For a symmetric law, the likelihood of any fixed $`(E,X_E)`$ with counts $`(k,l)`$ is $`B_{k,l}(w)/[\binom{N}{k+l}\binom{k+l}{k}]`$. The counts are sufficient for the posterior, which proves the claimed bound.

For attainability prepare $`\sum_w\sqrt{q_w}\,|D^N_w\rangle|w\bmod N\rangle_C`$, where $`|D_w^N\rangle`$ is the normalized Dicke state. For a fixed set $`E`$ of $`t`$ erasures and a fixed erased string of weight $`k`$, write $`u`$ for the surviving charge. In the survivor basis the unnormalized branch is

```math
\sum_{u=0}^{N-t} \sqrt{\frac{q_{u+k}\binom{N-t}{u}}{\binom{N}{u+k}}}
 (1-s_1)^{k/2}(1-s_0)^{(t-k)/2}
 s_1^{u/2}s_0^{(N-t-u)/2}e^{-i\theta(u+k)}
 |D^{N-t}_u\rangle |(u+k)\bmod N\rangle_C.
```

The vector depends on the erased string only through $`k`$. Consequently the sector mixture associated with each $`(E,k)`$ is rank one whenever populated. For $`t\lt N`$, measure the register value minus the surviving charge modulo $`N`$ as a joint projective measurement. The measurement gives $`k\bmod N=k`$ and preserves coherences between different $`u`$ in the same sector. One implementation subtracts the charge coherently into the protected register and then measures the register. A local phase-sensitive measurement at the nominal phase in each pure branch attains its QFI. If $`t=N`$ the protected marginal is phase independent, so this branch requires no syndrome and contributes zero. This establishes equality while the physical receiver has no erased-string or bath access.

## The precision cost of equalizing loss

For $`s_0=s_1=p`$, the counts specialize to a binomial loss count followed by hypergeometric sampling of $`W`$. The optimum is the existing independent-erasure result. For $`0\lt s_0\lt s_1\le1`$, the maximal-survival exact-erasure filter preserves the mode with raw survival $`s_0`$ and attenuates the other mode to survival $`s_0`$. It strictly reduces the optimum local QFI at every finite $`N\ge1`$.

To see this, choose a symmetric charge prior maximizing the filtered objective. Its support contains at least two charges because a GHZ probe retains positive QFI in the all-survivor branch for $`s_0\gt 0`$. Let $`Y`$ be the refined raw record as above and $`J`$ the set of additional filter rejections. The filter rejects a surviving one with probability $`c=1-s_0/s_1\gt 0`$ and never rejects a surviving zero. A refined filtered receiver holding $`(Y,J)`$ has expected QFI $`4\mathbb E\operatorname{Var}(W\mid Y,J)`$ by the pure-branch calculation. Forgetting the refinements yields the physical filtered receiver, so this quantity upper bounds its QFI. On $`Y=\emptyset`$, an event of positive probability, each charge in the filtered-optimal prior still has positive conditional probability. Thus $`\operatorname{Var}(W\mid Y=\emptyset)\gt 0`$. Since $`\mathbb E[|J|\mid W,Y=\emptyset]=cW`$, the covariance of $`W`$ and $`|J|`$ on this branch is $`c\operatorname{Var}(W\mid Y=\emptyset)\gt 0`$. Hence the posterior mean depends on $`J`$ and total variance makes $`\mathbb E\operatorname{Var}(W\mid Y,J)\lt \mathbb E\operatorname{Var}(W\mid Y)`$. The modular readout attains the latter raw risk with this very prior. Interchanging the bit labels covers $`s_1\lt s_0`$. The strict claim is restricted to unequal positive survivals. Equal survivals need no attenuation.

## Single-sensor deadline and example

For $`N=1`$, only the surviving branch contributes. If at least one survival probability is positive, an optimal population of $`|1\rangle`$ is $`q_1=\sqrt{s_0}/(\sqrt{s_0}+\sqrt{s_1})`$ and

```math
F^*_{\mathrm{raw}}(1;s_0,s_1)=\frac{4s_0s_1}{(\sqrt{s_0}+\sqrt{s_1})^2}.
```

If both modes have zero survival, the QFI is zero for every probe.

At a fixed pulse duration, let $`s_0=b(T)e^{-r}`$ and $`s_1=b(T)e^r`$ as in the rail control theorem. Then $`F^*_{\mathrm{raw}}(1)=b(T)\,\operatorname{sech}^2(r/2)`$. The current least-survival-optimal waveform minimizes $`r`$ and therefore also optimizes this single-sensor sensing task when the calibrated alignment and survivor basis changes are available. The best filtered channel over those same waveforms has survival $`p_*(T)=b(T)e^{-r_*}`$, where $`r_*`$ is the minimum contrast parameter at that deadline. Its $`N`$-sensor optimum is the state-independent benchmark evaluated at that survival. For $`r_*\gt 0`$, the unfiltered version of that one pulse already exceeds the best filtered QFI for every finite $`N`$. Optimal raw waveform selection for $`N\gt 1`$ remains outside this result. For one sensor with $`s_0=1/4`$, $`s_1=3/4`$, the raw QFI is $`3/[2(2+\sqrt 3)]\simeq0.402`$ and the best equalizing filter yields $`0.250`$. This survival pair occurs without drive at a fixed positive duration and suitable unequal rates. The register dimension is one in this case.

## Ten sensors can favor leaving the coupling off

Fix $`T\gt 0`$ and let the rail counted by the phase generator have rate $`-2\log(7/8)/T`$ while the other rail is stable. Then $`b(T)=7/8`$ and $`a=-\log(7/8)/(2T)`$. Set the coupling cap to $`\sqrt{a^2+\pi^2/T^2}`$. An exact coherent return is attainable at this deadline, and all optimizers of the least survival produce the same balanced survival $`7/8`$. In that case the existing random-count metrology theorem gives the optimal QFI, with unrestricted protected storage. Write its objective as

```math
H(v)=100\sum_{t=0}^{10}\binom{10}{t}(1/8)^t(7/8)^{10-t} f_t(v),
```

where $`f_0(v)=v`$, $`f_{10}(v)=0`$, and $`f_t(v)=v(1-v)/[1+(9t/(10-t)-1)v]`$ otherwise. This is concave on $`[1/10,1]`$. At $`v_0=18/25`$ its derivative is positive. Hence the tangent line gives $`\max H\le H(v_0)+(1-v_0)H'(v_0)\lt 29.866`$, by direct evaluation with rational arithmetic.

At the same deadline and cap, turn the drive off. The stable rail survives with probability one and the sensing rail with probability $`49/64`$. Prepare the equal coherent superposition of Dicke charges 2 and 10, with charge counted on the lossy rail. The flagged loss count is already the erased charge, so the receiver needs no protected tag. For $`P_w(j)=\binom{w}{j}(15/64)^j(49/64)^{w-j}`$, the QFI of that probe is

```math
128\sum_{j=0}^{2}\frac{P_2(j)P_{10}(j)}{P_2(j)+P_{10}(j)}\gt 30.89.
```

Counts above two leave only one possible input charge and contribute zero. Thus optimizing the worst-case survival of a logical qubit can give a strictly worse sensing protocol at the same deadline. If the stable rail acquires a sufficiently small positive decay rate while the mean decay is held fixed, the same no-drive charge law with the protected register still beats the balanced optimum. The raw posterior risk is continuous in the two rail survivals. This comparison leaves the general optimum over raw multi-sensor waveforms open.

## Related results

Demkowicz-Dobrzański et al. derive the same two-binomial likelihood, the refined variance upper bound, its concavity and the symmetrization argument in Sec. IV B, Eqs. (32)–(34), and Sec. VII B. In their two-arm model, sectors with the same total loss can overlap. The protected residue here resolves those sectors with the available receiver outputs. [Phys. Rev. A **80**, 013825 (2009)](https://doi.org/10.1103/PhysRevA.80.013825)

Arieli, Retzker and Gefen treat the same aligned unequal-decay channel for an undriven longitudinal signal. The phase and diagonal loss commute in that case. Their supplement maps the channel to a lossy two-mode interferometer, gives asymptotically optimal squeezed probes and computes finite passive precision numerically. The result here gives an exact finite optimum with protected storage and compares that optimum under attenuation and under bounded control at a fixed deadline. [arXiv:2603.11807, Supplement II, Eqs. (S15)–(S19) and Fig. S3](https://arxiv.org/pdf/2603.11807)

The state-independent benchmark and modular readout come from the [random-count result](loss-distributions.md). The one-qubit channel, determinant identity, pulse frontier and terminal filter come from [Quantum-Dual-Rail-Erasure-Control](https://github.com/GoGoKo699/Quantum-Dual-Rail-Erasure-Control/blob/4d75e6bdf2b8a51f3bb6e2f13275216f64286d23/science/frontier.md). The [finite verifier](../verification/README.md) checks the receiver against the physical output and certifies the ten-sensor comparison with rational arithmetic.
