# Understanding map

The first 12 milestones connect state, channel, measurement and sampling concepts to the fixed-loss sensing model. The remaining 18 connect the local limit and its attaining receiver to the full-circle cost and the transition under independent losses. Section numbers refer to the [Watrous bridge](WATROUS_BRIDGE.md).

## Background and preliminaries

| ID | Central question | Understanding target and connection | Dependencies | Source |
| --- | --- | --- | --- | --- |
| M01 | What physically acquires the unknown phase? | Identify the parallel exposure and explain why a one-qubit computational value sets its phase contribution. | — | [Model](../science/model.md) |
| M02 | How does the same phase accumulate on a multi-qubit string? | Use total excitation number as the generator eigenvalue and connect differences in weights to relative phase. | M01 | [Model](../science/model.md) |
| M03 | Which part of a superposition carries the signal? | Relate coherent amplitudes at different weights to a phase-dependent interference measurement. | M02 | [Example](WORKED_EXAMPLE.md) |
| M04 | How do we split the array into registers? | Form the tensor factors for erased sites, survivors and a possible reference. | M01 | Watrous §2.1.2 |
| M05 | What state is available after a site is erased? | Use partial trace to express the loss channel and interpret each conditional vector in an erased-basis expansion. | M03, M04 | Watrous §§2.1.3, 2.2.1–2.2.2 |
| M06 | How can a pure reference represent mixed input preparations? | Use purification to enlarge the comparison class for an upper bound on attainable information. | M04, M05 | Watrous §2.1.3 |
| M07 | How does a coarse projective measurement act on coherence? | Identify which amplitudes stay coherent under projection onto a sector. Connect this to counting only parity. | M03, M05 | Watrous §§2.3.1–2.3.2 and [Example](WORKED_EXAMPLE.md) |
| M08 | What sensitivity does one local measurement deliver? | Obtain local classical Fisher information from probabilities and their derivatives at the nominal phase. | M01, M07 | [Bridge](WATROUS_BRIDGE.md) and [Example](WORKED_EXAMPLE.md) |
| M09 | Why does a pure phase branch have information four times a variance? | Resolve the tangent into its parallel and perpendicular parts and connect the perpendicular part to a two-direction readout. | M02, M08 | [Optimal probe](../science/optimal-probe.md) |
| M10 | How does permutation symmetry simplify the state? | Group computational amplitudes into normalized Dicke vectors and see why any loss set of a given size gives equivalent output statistics. | M02, M04 | Watrous §7.1.1 and [Example](WORKED_EXAMPLE.md) |
| M11 | What can a random sample of erased sites reveal about weight? | Identify the hypergeometric law of the lost count at a fixed total and relate posterior squared error to conditional variance. | M02, M05 | Watrous §1.2.2 and [Optimal probe](../science/optimal-probe.md) |
| M12 | What is the fixed-budget sensing objective? | Combine a fixed loss count, a known location flag, an unobserved lost input, all allowed readouts and the worst-pattern local objective. | M05, M06, M08, M11 | [Model](../science/model.md) |

## Narrative and innovation

| ID | Central question | Understanding target and connection | Dependencies | Source |
| --- | --- | --- | --- | --- |
| M13 | What extra record simplifies the converse? | Reveal the erased basis string in a mathematical refinement and use measurement simulation to compare it with the physical experiment. | M05, M06, M12 | [Optimal probe](../science/optimal-probe.md) |
| M14 | Why is there no information in the branch probabilities? | Use diagonality of phase encoding to identify phase-independent branch probabilities and additive information across branches. | M02, M09, M13 | [Optimal probe](../science/optimal-probe.md) |
| M15 | How does a worst pattern yield a sampling problem? | Average over uniformly chosen size-$`t`$ sets for an upper bound and express each refined contribution as a conditional variance of total weight. | M11–M14 | [Optimal probe](../science/optimal-probe.md) |
| M16 | What does an affine estimator trade against sampling noise? | Shrink the expanded sample count towards half the array and compare its squared bias with its sampling variance. | M11, M15 | [Optimal probe](../science/optimal-probe.md) |
| M17 | How does the estimator give an all-probe upper bound? | Balance the two errors to make squared risk constant across input weights and use the optimality of the posterior mean. | M15, M16 | [Optimal probe](../science/optimal-probe.md) |
| M18 | Which weight law has the needed posterior mean? | Form the symmetric beta-binomial input weight law and reason from its updated parameters to the posterior mean. | M11, M16 | [Optimal probe](../science/optimal-probe.md) |
| M19 | Why is a matching weight law alone insufficient? | Use the Dicke decomposition to see that different loss counts can share survivor basis states. Connect that overlap to the inaccessible record in M13. | M10, M13, M18 | [Optimal probe](../science/optimal-probe.md) |
| M20 | What should a protected quantum register remember? | Design a coherent residue of the total weight whose dimension depends on the loss count bound. Relate its readout to interference within a branch. | M07, M18, M19 | [Optimal probe](../science/optimal-probe.md) |
| M21 | How can the receiver read the lost count? | Compute the difference of the register label and surviving count modulo the register dimension, and explain why each possible loss count has a unique syndrome. | M07, M20 | [Optimal probe](../science/optimal-probe.md) |
| M22 | Which second measurement extracts the phase? | Apply the pure-state tangent readout after the syndrome, including zero-variance sectors and the weight of each outcome. | M09, M14, M21 | [Optimal probe](../science/optimal-probe.md) |
| M23 | What makes the finite guarantee sharp on each pattern? | Match posterior means and the constant-risk bound, and use symmetry for attainment independent of locations. | M10, M17, M18, M22 | [Optimal probe](../science/optimal-probe.md) |
| M24 | Why can spacing replace a protected register at a fixed loss count? | Use disjoint survivor supports to identify branches, then explain why matching moments through order $`t+1`$ preserves the local bound. | M15, M18–M23 | [Example](WORKED_EXAMPLE.md) and [Moment matching](../science/optimal-probe.md#removing-the-protected-register-at-fixed-loss-count) |
| M25 | Why can random erasures require a register? | Combine count-specific regression bounds for one common variance. Explain the three-sensor obstruction to using a single symmetric logarithmic derivative on overlapping branches. | M16–M24 | [Count laws](../science/loss-distributions.md) and [Memory](../science/memory.md) |
| M26 | How does the receiver handle unequal rail survival? | Replace hypergeometric sampling by two binomial counts, then distinguish the best sensing pulse from the best survival pulse. | M12, M21, M25 | [Unequal rail loss](../science/unequal-rail-loss.md) |
| M27 | Can the parity probe tell opposite phases apart? | Compare local information with the worst-phase cost of a uniform guess. Connect the first angular harmonic to coherence between adjacent charges. | M02, M08, M24 | [Four sensors](WORKED_EXAMPLE.md#what-if-the-phase-is-completely-unknown) and [Global converse](../science/global-phase.md#converse-for-arbitrary-probes) |
| M28 | Why does one global measurement work for all loss branches? | Derive the neighboring-amplitude bound and see why a common covariant measurement attains it without learning the erased charge. | M10, M19–M21, M27 | [Global measurement](../science/global-phase.md#a-receiver-for-both-tasks) |
| M29 | What does approaching the local optimum force on the preparation? | At fixed expected loss, take the Poisson count limit and recover every moment of the charge fraction from posterior means. Distinguish this argument from finite exact equality. | M17, M18, M25 | [Limiting distribution](../science/weak-erasure.md#which-distribution-does-local-optimality-force) and [Exact equality](../science/weak-erasure.md#what-exact-local-equality-costs) |
| M30 | When can one probe perform both tasks? | Test the square-root density at both edges, explain failure at the threshold and use the overlap midpoint identity to remove protected storage at leading order. Distinguish the global rate from its best constant. | M25, M27–M29 | [Edge obstruction](../science/weak-erasure.md#the-obstruction-at-the-edges) and [Untagged receiver](../science/weak-erasure.md#removing-protected-memory) |

## Apply the final milestone

Normalize the squared profile proportional to x²(1−x)² times the fifth power of the absolute value of 2x−1. Find the law of (2x−1)² and the three branch means after one erasure. Explain which of these means would be missed by measuring the lost charge.

[Compare with the derivation](../science/extension.md) · [Reproduce a finite case](../verification/check_extension.py)

## One probe for every loss count

Erase all but one qubit of a symmetric tent-shaped probe. Which two neighboring charges can still have the same lost charge? Explain why their coherence matters for global loss.

[Starting result](../science/global-phase.md) · [Solution](../science/unknown-count.md) · [Finite example](../verification/check_unknown_count.py)
