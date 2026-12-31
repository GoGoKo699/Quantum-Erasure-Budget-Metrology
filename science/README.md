# Science

The problem is to estimate a common phase in one parallel interrogation after losing an arbitrary set of sensors. The receiver learns the erased locations. The erased excitation count affects the phase coherence of the survivors, so an optimal probe must control both how much charge the erasure reveals and how much coherence the receiver can use.

1. [Model](model.md) defines the flagged partial trace, local QFI, interrogation budget and protected register.
2. [Optimal probe and readout](optimal-probe.md) proves the sharp universal bound and constructs a single probe attaining it for every erasure set.
3. [Loss-count distributions](loss-distributions.md) gives one probe family that is optimal after averaging with a known law of loss counts.
4. [Protected memory](memory.md) proves when a growing protected register is necessary for exact optimality and gives examples where receiver-only readout attains the full information.
5. [Unequal dual-rail loss](unequal-rail-loss.md) gives the exact finite optimum for state-dependent survival and compares raw loss, terminal filtering and coherent return.
6. [Full-circle phase estimation](global-phase.md) gives an exact pair of finite bounds on one preparation. Neighboring charge amplitudes determine the global cost, while conditional charge variance controls local sensitivity.
7. [Weak erasure](weak-erasure.md) shows why every asymptotically QFI-optimal preparation has the same limiting charge law. Its behavior at the edges determines when the two goals can coexist. The proof also constructs a receiver without protected memory.

For a quick contrast between the two objectives, start with [four sensors](global-phase.md#four-sensors-with-one-erasure). For independent losses of probability $`\lambda/N`$, go from [random counts](loss-distributions.md) to [the transition](weak-erasure.md#the-transition).

The [related-work account](../references/RELATED_WORK.md) traces the finite-population statistical ingredient, optical conditional-variance bounds, earlier erasure-tolerant probe families, and the closest exact phase-programming result. The [four-sensor example](../learning/WORKED_EXAMPLE.md) is a short route from loss to readout.

## [Fixed loss counts permit both kinds of precision](extension.md)

Every fixed positive erasure count admits a symmetric probe without protected memory that approaches optimal local QFI and achieves order 1/N² global risk under separate readouts.

## One probe for every loss count

A single symmetric probe with no protected storage and a single phase readout attain the optimal risk order for every announced erasure count, including counts approaching the full array size. [Proof](unknown-count.md) · [Calculation](../verification/check_unknown_count.py)
