# One probe for every loss count

[Overview](../README.md) · [Starting result](global-phase.md) · [Finite check](../verification/check_unknown_count.py)

Choose the probe before learning how many of the N positions will vanish. Positions are arbitrary, independent of the phase and the input, and announced after exposure. Write s = N−t for the number left. Uniformly for 1 ≤ s ≤ N, the optimal worst-pattern circular cost has order

    R = N⁻² + t/(Ns).

One design attains this bound simultaneously and its phase measurement has classical Fisher information of order 1/R. Absolute constants suffice. At s = 0 the optimal risk is two and no information remains. The statement concerns order, without claiming the best simultaneous constant.

## An array insensitive to the count

Use normalized nonnegative coefficients uⱼ proportional to a triangular tent supported on N/4 ≤ j ≤ 3N/4, peaking at N/2, in the symmetric Dicke basis. Take N large for now. The squared first differences sum to O(N⁻²) by the linear slopes and normalization. Use the canonical [full-circle measurement](global-phase.md) on whatever survives. The exact risk is that first-difference sum plus

    sum over j of uⱼ uⱼ₊₁ ‖eⱼ−eⱼ₊₁‖²,

where eⱼ has the square roots of the probabilities of k erased ones given charge j. Symmetry gives the same law on every subset. The coefficient products sum to at most one.

For interior j in this tent put pₖ = eⱼ(k)² and qₖ = eⱼ₊₁(k)². On the support of p,

    qₖ/pₖ − 1 = ((N+1)k − (j+1)t) / ((j+1−k)(N−j)).

The p mean of k is jt/N and its variance is at most Cts/N. On j+1−k ≥ s/10 the squared difference of square roots sums to at most C times (ts/N + (t/N)²)/s², by the squared ratio bound. This is O(t/(Ns)). Under either distribution the excluded low survivor count has probability O(t/(Ns)) by Chebyshev, as its mean is at least s/4 for charge j or j+1. The only possible extra k in the support of q is j+1 and belongs to this excluded set. This controls the entire sum, including t = 0.

## Why even a protected register cannot improve the order

For any estimator average over a uniform phase and a uniform lost set. Let C be the mean circular cost and I the average classical Fisher information. Integration by parts in phase against sin(estimate−phase) and Cauchy–Schwarz give

    (1−C/2)² ≤ I C.

The [sampling converse](optimal-probe.md) bounds the average I by N²/(1+√(t(N−1)/s))², comparable to 1/R. This proves the lower bound also when C ≥ 1. For the constructed receiver the density is a translate, so the information is phase independent. For large s the upper risk bound and this same inequality prove the matching information claim.

For bounded s ≥ 1 the first cosine moment stays bounded below. For any fixed s, at j/N in the central half, the probabilities of zero surviving ones at charge j and one surviving one at charge j+1 are bounded below uniformly for large N by sampling without replacement. They refer to the same erased count. Their affinity contribution gives a positive lower bound after summing adjacent amplitudes. This proves the information claim in the remaining range. Finitely many small arrays can use equal positive amplitudes on every charge, which give nonzero first moment whenever s ≥ 1.
