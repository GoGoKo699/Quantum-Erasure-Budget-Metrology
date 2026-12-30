# Finite verification

Run the checks from the repository root with Python 3.11 or newer.

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The verifier constructs the probe in the computational basis, traces out the indicated sensors and evaluates mixed-state QFI from the eigensystem of the actual output density matrix. A separate Dicke-basis calculation checks the random-count mixture and the untagged quadrature construction at larger sizes.

| Check | Range and expected result |
| --- | --- |
| Tagged probes | 62 physical partial traces for sensor counts 2 through 7, covering each nontrivial loss count and representative positions. The spectral QFI agrees with the fixed-count formula. |
| Independent loss | 27 combinations of array size and erasure rate. Optimizing the common variance and taking the weighted spectral QFI agrees with the random-count formula. |
| Constant-risk estimator | 29,326 population total, sample size and array size combinations. The risk is constant over all possible total charges at each size and count. |
| Untagged moment-matched probes | 180 sensors and loss counts 1 through 5. The rounded quadrature nodes remain separated, the fitted weights are positive, and the QFI matches the exact optimum. |
| Three-sensor memory examples | The dense untagged state gives QFI 2.25 for each single erasure. A probe with one protected qubit gives 1.774923787870 after averaging independent erasures of probability one half. |
| Unequal dual-rail loss | 80 tagged physical-channel checks for one to five sensors, including endpoint and unequal survivals. The verifier also uses exact rational arithmetic for the ten-sensor comparison and checks the no-drive probe on the physical channel. |
| Global phase readout | With four sensors, one erasure, all positions and three phases, a Fourier measurement of the physical reduced state yields risk $`0.382586817234\ldots`$ for the optimal global probe and two for the locally optimal even probe. |
| Local charge law | At 3 through 11 sensors, three loss probabilities each, enumerate every bit string and mask. Check the estimator's posterior equations, minimax risk and the rank of the one-survivor constraints at positive shape. |
| Compatibility threshold | Rational summation with a rigorous tail bound brackets the root between $`17.71304372458`$ and $`17.71304372459`$. Independent quadrature of the generating-function integral checks the Poisson expression at five rates. |
| Untagged receiver | At 32, 64 and 128 sensors, expected loss two or twenty, condition on three erasures. Compare the constructed observable with spectral QFI and the refined score. The scaled gaps shrink over these sizes. |

The [global verifier](verify_global.py) runs separately with `python verification/verify_global.py`. Its eleven-angle quadrature integrates the four-sensor cosine score exactly up to floating-point arithmetic because all nonconstant frequencies have magnitude at most four. The general convergence and endpoint statements follow from the [weak-erasure proof](../science/weak-erasure.md).

Run the [unequal-loss verifier](verify_unequal_rail_loss.py) separately with `python verification/verify_unequal_rail_loss.py`.

The finite checks test the prepared states and formulas. General optimality follows from the [fixed-count proof](../science/optimal-probe.md), [random-count proof](../science/loss-distributions.md), the [memory converse](../science/memory.md), and the [unequal-rail proof](../science/unequal-rail-loss.md).

## [Fixed loss counts permit both kinds of precision](../science/extension.md)

Run `python3 verification/check_extension.py` from the repository root with Python 3.11 and numpy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.
