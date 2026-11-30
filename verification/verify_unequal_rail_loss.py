"""Verify the physical outputs and finite precision comparisons for biased loss."""

from fractions import Fraction
from itertools import product
from math import comb, sqrt

import numpy as np


def posterior_qfi(prior, survival):
    n = len(prior) - 1
    s0, s1 = survival
    result = 0.0
    for lost_ones in range(n + 1):
        for lost_zeros in range(n - lost_ones + 1):
            weights = []
            for charge in range(lost_ones, n - lost_zeros + 1):
                weight = (
                    prior[charge]
                    * comb(charge, lost_ones)
                    * comb(n - charge, lost_zeros)
                    * (1 - s1) ** lost_ones
                    * s1 ** (charge - lost_ones)
                    * (1 - s0) ** lost_zeros
                    * s0 ** (n - charge - lost_zeros)
                )
                weights.append(weight)
            probability = sum(weights)
            if probability == 0:
                continue
            charges = np.arange(lost_ones, n - lost_zeros + 1)
            mean = np.dot(weights, charges) / probability
            result += np.dot(weights, (charges - mean) ** 2)
    return 4 * result


def block_qfi(density, derivative):
    values, vectors = np.linalg.eigh(density)
    derivatives = vectors.conj().T @ derivative @ vectors
    denominators = values[:, None] + values[None, :]
    nonzero = denominators > 1e-14 * max(np.trace(density).real, 1e-30)
    return 2 * np.sum(np.abs(derivatives[nonzero]) ** 2 / denominators[nonzero])


def physical_qfi(prior, survival, theta=0.37, tag=True):
    n = len(prior) - 1
    inputs = tuple(product((0, 1), repeat=n))
    amplitudes = {
        bits: sqrt(prior[sum(bits)] / comb(n, sum(bits)))
        * np.exp(-1j * theta * sum(bits))
        for bits in inputs
    }
    total_trace = 0.0
    total_qfi = 0.0
    for lost_mask in product((False, True), repeat=n):
        surviving = [site for site, lost in enumerate(lost_mask) if not lost]
        erased = [site for site, lost in enumerate(lost_mask) if lost]
        vectors = {}
        derivatives = {}
        observed_basis = {}
        for bits in inputs:
            amplitude = amplitudes[bits]
            for site in surviving:
                amplitude *= sqrt(survival[bits[site]])
            for site in erased:
                amplitude *= sqrt(1 - survival[bits[site]])
            if amplitude == 0:
                continue
            survivor_bits = tuple(bits[site] for site in surviving)
            memory = sum(bits) % n if tag else 0
            label = (survivor_bits, memory)
            index = observed_basis.setdefault(label, len(observed_basis))
            environment = tuple(bits[site] for site in erased)
            vectors.setdefault(environment, {})[index] = amplitude
            derivatives.setdefault(environment, {})[index] = -1j * sum(bits) * amplitude

        size = len(observed_basis)
        density = np.zeros((size, size), dtype=complex)
        derivative = np.zeros_like(density)
        for environment, entries in vectors.items():
            state = np.zeros(size, dtype=complex)
            tangent = np.zeros_like(state)
            for index, amplitude in entries.items():
                state[index] = amplitude
                tangent[index] = derivatives[environment][index]
            density += np.outer(state, state.conj())
            derivative += np.outer(tangent, state.conj()) + np.outer(
                state, tangent.conj()
            )
        total_trace += np.trace(density).real
        total_qfi += block_qfi(density, derivative)
    np.testing.assert_allclose(total_trace, 1, rtol=1e-12, atol=1e-12)
    return total_qfi


def check_unequal_control_example():
    n = 10
    survival = Fraction(49, 64)

    def count_probability(charge, count):
        return comb(charge, count) * (1 - survival) ** count * survival ** (charge - count)

    raw = Fraction(0)
    for count in range(3):
        low = count_probability(2, count)
        high = count_probability(10, count)
        raw += 128 * low * high / (low + high)

    balanced_survival = Fraction(7, 8)
    v = Fraction(18, 25)
    value = balanced_survival**n * v
    slope = balanced_survival**n
    for losses in range(1, n):
        probability = (
            comb(n, losses)
            * (1 - balanced_survival) ** losses
            * balanced_survival ** (n - losses)
        )
        r = Fraction(losses * (n - 1), n - losses)
        denominator = 1 + (r - 1) * v
        value += probability * v * (1 - v) / denominator
        slope += probability * (1 - 2 * v - (r - 1) * v**2) / denominator**2
    assert slope > 0
    balanced_upper = n**2 * (value + slope * (1 - v))
    assert raw > Fraction(3089, 100)
    assert balanced_upper < Fraction(29866, 1000)

    prior = np.zeros(n + 1)
    prior[[2, 10]] = 0.5
    np.testing.assert_allclose(physical_qfi(prior, (1, float(survival)), tag=False), float(raw))
    print(f"Ten-sensor no-drive QFI without a tag: {float(raw):.8f}.")
    print(f"Ten-sensor equalized QFI certified upper bound: {float(balanced_upper):.8f}.")


def check():
    rng = np.random.default_rng(1806923)
    max_difference = 0.0
    minimum_strict_gap = np.inf
    cases = 0
    for n in range(1, 6):
        dense_prior = rng.dirichlet(np.ones(n + 1))
        sparse_prior = np.zeros(n + 1)
        sparse_prior[[0, n]] = [0.41, 0.59]
        priors = (dense_prior, sparse_prior)
        survivals = [
            tuple(rng.uniform(0.14, 0.88, size=2)),
            (0.17, 0.77),
            (0.61, 0.61),
            (0.33, 1.0),
            (0.0, 0.70),
            (0.0, 1.0),
            (1.0, 1.0),
            (0.0, 0.0),
        ]
        for prior in priors:
            for survival in survivals:
                predicted = posterior_qfi(prior, survival)
                physical = physical_qfi(prior, survival)
                np.testing.assert_allclose(physical, predicted, rtol=1e-10, atol=1e-11)
                max_difference = max(max_difference, abs(physical - predicted))
                if 0 < min(survival) < max(survival):
                    symmetric = (min(survival),) * 2
                    filtered = physical_qfi(prior, symmetric)
                    np.testing.assert_allclose(
                        filtered, posterior_qfi(prior, symmetric), rtol=1e-10, atol=1e-11
                    )
                    gap = physical - filtered
                    assert gap > 0, (n, prior, survival, gap)
                    minimum_strict_gap = min(minimum_strict_gap, gap)
                cases += 1

    s0, s1 = 0.25, 0.75
    weight1 = sqrt(s0) / (sqrt(s0) + sqrt(s1))
    single = physical_qfi(np.array([1 - weight1, weight1]), (s0, s1))
    formula = 4 * s0 * s1 / (sqrt(s0) + sqrt(s1)) ** 2
    b = sqrt(s0 * s1)
    r = np.log(max(s0, s1) / b)
    np.testing.assert_allclose(single, [formula, b / np.cosh(r / 2) ** 2])
    filtered_prior = np.array([7 / 24, 5 / 12, 7 / 24])
    filtered = physical_qfi(filtered_prior, (s0, s0))
    np.testing.assert_allclose(filtered, 49 / 96)
    np.testing.assert_allclose(2 * single, 3 / (2 + sqrt(3)))
    print(f"{cases} physical/analytic checks passed for N = 1,...,5.")
    print(f"Maximum absolute QFI discrepancy: {max_difference:.3g}")
    print(f"Smallest strict raw-versus-filtered gap: {minimum_strict_gap:.6g}")
    print(f"Two-sensor raw product QFI: {2 * single:.8f}.")
    print(f"Two-sensor filtered optimum QFI: {filtered:.8f}.")
    check_unequal_control_example()


if __name__ == "__main__":
    check()
