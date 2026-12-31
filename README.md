# Quantum Erasure Budget Metrology

**How much phase information survives the loss of any $`t`$ out of $`N`$ sensors?** A probe that superposes symmetric states of different excitation numbers reaches the exact local precision limit. A protected register stores only the excitation number modulo $`t+1`$. The receiver uses it to infer the erased excitation count without measuring the survivor count itself, then measures the surviving phase coherence.

For one parallel exposure to a common unknown phase, with erased positions announced, the optimal worst-pattern quantum Fisher information is

```math
F^*(N,t)=\frac{N^2}{\bigl(1+\sqrt{t(N-1)/(N-t)}\bigr)^2},
\qquad 1\le t\lt N.
```

For **30 sensors and three erasures**, the protocol with a four-level protected register achieves **115.20**. Independent Ramsey probes with 27 survivors achieve **27** under the same phase convention.

| Setting | Result |
| --- | --- |
| A fixed number of losses | One explicit preparation and readout attain the formula for every set of erased sites. |
| A known distribution of loss counts | One beta-binomial probe family is optimal. The best input is found by maximizing a concave function of the input charge variance. |
| No protected memory | A single erasure allows exact attainment for every array size. For any fixed loss count, separated excitation numbers attain the optimum at sufficiently large array size. |
| A fixed number of survivors | If at least two sensors survive, exact attainment requires a protected register whose dimension grows linearly with the initial sensor count. |
| Three sensors with independent erasures | At loss probability one half, one protected qubit is necessary and sufficient to attain the optimal QFI, approximately 1.77492. |

## A fixed loss count changes the global answer

For every fixed positive number of announced erasures, one symmetric probe without protected storage approaches the best local Fisher information and achieves order 1/N² full-circle risk with a different readout. Already at one loss this differs from independent erasure of mean one. The [finite-moment construction](science/extension.md) explains why and gives an explicit one-loss profile. See the [mixed-state check](verification/check_extension.py).

## Can the same probe locate a completely unknown phase?

A probe can respond sharply to small phase changes yet give exactly the same output at opposite points on the circle. With four sensors and one erasure, the [parity example](learning/WORKED_EXAMPLE.md) reaches the best local sensitivity but has full-circle risk two, the same as a uniform guess. A different probe achieves risk $`0.3825868172\ldots`$.

Erase each sensor independently with probability $`\lambda/N`$, keeping the expected number of losses $`\lambda`$ fixed as the array grows. Can a single probe achieve global risk of order $`N^{-2}`$ while the ratio of its local QFI to the optimum tends to one? **Yes, exactly when $`\lambda\gt17.71304372458\ldots`$.** The two tasks use different final measurements. Above this threshold the preparation needs no protected memory. At or below it, even unlimited protected storage cannot meet both goals.

As the expected loss rises, the locally optimal distribution shifts weight away from the extreme excitation numbers. Above the threshold its amplitudes vary smoothly enough near the edges for precise global estimation. Global risk alone has order $`N^{-2}`$ at every fixed $`\lambda`$. [Full-circle measurement](science/global-phase.md) · [Threshold and exact local equality](science/weak-erasure.md)

## Unequal dual-rail loss

When the phase is acquired before a calibrated loss pulse, an aligned dual-rail array can have different survival probabilities in its two logical modes. A protected charge register gives the exact finite sensing optimum for this channel. Equalizing the modes by attenuation has a strict precision cost, and a ten-sensor example shows that the pulse that maximizes worst-case qubit survival can give lower sensing precision than leaving the drive off. [Unequal-loss proof](science/unequal-rail-loss.md) · [Quantum-Dual-Rail-Erasure-Control](https://github.com/GoGoKo699/Quantum-Dual-Rail-Erasure-Control)

## Read the science

- [Model](science/model.md) defines the parallel phase exposure, location flag and two estimation criteria.
- [Optimal probe and readout](science/optimal-probe.md) connects a classical minimax sampling bound to a coherent receiver that attains it.
- [Random loss counts](science/loss-distributions.md) treats a known count distribution, including equal-rate independent erasures.
- [Protected memory](science/memory.md) gives a finite dimension bound and shows how an optimal measurement can work even when erasure sectors overlap.
- [Full-circle risk](science/global-phase.md) gives the finite tradeoff for one preparation and two possible measurements.
- [Weak erasure](science/weak-erasure.md) derives the compatibility threshold, the cost of exact local optimality and a construction without protected memory.
- [Related work](references/RELATED_WORK.md) identifies the inherited statistical rule, the earlier optical bound and erasure-tolerant probe constructions.

## Learn the project

The learning route uses **John Watrous, *The Theory of Quantum Information* (2018)**. The [bridge](learning/WATROUS_BRIDGE.md) connects its treatment of states, measurements and channels to the sensing model. The [30 milestones](learning/MILESTONES.md) follow the argument from partial trace to the finite loss law and the global phase criterion. The [four-sensor example](learning/WORKED_EXAMPLE.md) works through preparation, erasure and a receiver with no protected register. The [reading guide](llms.txt) maps individual questions to proof locations.

## Reproduce the finite checks

From the repository root, run

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The [verification guide](verification/README.md) records the test ranges, outputs and limits.

## Scope

Local QFI measures sensitivity around a chosen nominal phase. Global risk is the worst-phase expected cost $`4\sin^2((\hat\theta-\theta)/2)`$ over the circle. Both use one exposure per sensor and ideal joint preparation and readout. For losses at arbitrary known positions, neither the content of the erased qubits nor a measurement of their environment is available.

## One probe for every loss count

A single symmetric probe with no protected storage and a single phase readout attain the optimal risk order for every announced erasure count, including counts approaching the full array size.

[Proof and scope](science/unknown-count.md) · [Reproduce the calculation](verification/README.md#unknown-count)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
