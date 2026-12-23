"""All-outcome phase risk, local equalizers and overlapping erasure branches."""
from fractions import Fraction
from math import comb, exp, factorial, log, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.stats import betabinom, binom, hypergeom, poisson


def threshold():
    """Use an exact rational interval for the zero of exp(lambda) D(2,lambda)."""
    for endpoint, direction in [("17.71304372458", 1), ("17.71304372459", -1)]:
        x = Fraction(endpoint)
        partial = sum(x**t * Fraction(16-t, factorial(t)*(4+t)**2) for t in range(101))
        remainder = x**101 / factorial(101) / (1-x/102)
        assert direction * partial > remainder
    # Integrating the generating function gives an independent evaluation.
    for rate in [2, 16, 17, 18, 20]:
        integral, _ = quad(
            lambda x: x**3 * exp(rate*(x-1)) * (-20*log(x)-1),
            0, 1, epsabs=1e-14, epsrel=1e-13,
        )
        t = np.arange(150)
        np.testing.assert_allclose(
            integral, poisson.pmf(t, rate) @ ((16-t)/(4+t)**2), atol=2e-13, rtol=0
        )
    t = np.arange(150)
    a = brentq(lambda b: poisson.pmf(t, 2) @ ((4*b*b-t)/(2*b+t)**2), 0.01, 1)
    np.testing.assert_allclose(a, 0.385332266587, atol=2e-12, rtol=0)
    print("Compatibility root in (17.71304372458, 17.71304372459)")


def four_sensor_check():
    """Compare the charge formula with a physical Fourier measurement after loss."""
    n, t = 4, 1
    amplitudes = np.sqrt(hypergeom.pmf(np.arange(2), n, np.arange(n+1)[:, None], t))
    edges = (amplitudes[1:] * amplitudes[:-1]).sum(axis=1)
    eig, vec = eigh(np.diag(edges, 1) + np.diag(edges, -1))
    expected = 2-eig[-1]
    np.testing.assert_allclose(expected, 0.3825868172342486, atol=1e-13, rtol=0)
    # The finite grid integrates the cosine-weighted Born polynomial exactly.
    angles = np.arange(11) * (2*np.pi/11)
    generator = np.array([j.bit_count() for j in range(8)])
    sizes = np.array([comb(3, j) for j in generator])
    bras = np.exp(1j*np.outer(angles, generator)) / np.sqrt(len(angles)*sizes)
    even = np.sqrt([0.25, 0, 0.5, 0, 0.25])
    for u, target in [(abs(vec[:, -1]), expected), (even, 2)]:
        for theta in [0.0, 0.37, 3.42]:
            state = np.array([
                u[w] * np.exp(-1j*w*theta) / sqrt(comb(n, w))
                for w in (x.bit_count() for x in range(2**n))
            ]).reshape((2,)*n)
            for erased in range(n):
                b = np.moveaxis(state, erased, -1).reshape(8, 2)
                rho = b @ b.conj().T
                probs = (bras @ rho @ bras.conj().T).diagonal().real
                np.testing.assert_allclose(probs.sum(), 1, atol=2e-13, rtol=0)
                observed = probs @ (4*np.sin((angles-theta)/2)**2)
                np.testing.assert_allclose(observed, target, atol=2e-13, rtol=0)
    print(f"Four sensors, one erasure: optimal global risk {expected:.12f}, even probe 2")


def shape(n, rate):
    t = np.arange(1, n+1)
    prob = binom.pmf(np.arange(n+1), n, rate/n)

    def coefficient(b):
        numerator = 4*b*b*(1-t/n)**2-(1+2*b/n)**2*t*(n-t)/(n-1)
        return prob[0] + prob[1:] @ (numerator / (t+2*b)**2)

    if coefficient(0) >= 0:
        return 0.0
    hi = 1
    while coefficient(hi) <= 0:
        hi *= 2
    return brentq(coefficient, 0, hi, xtol=1e-14)


def finite_equalizers():
    cases = 0
    for n in range(3, 12):
        for rate in (0.5, 1.3, 0.8*n):
            b = shape(n, rate)
            p = rate/n
            q = betabinom.pmf(np.arange(n+1), n, b, b) if b else np.zeros(n+1)
            if not b:
                q[[0, n]] = 0.5
            # Generate the raw computational-string probabilities and all masks.
            words = np.arange(1 << n)
            charges = np.array([j.bit_count() for j in range(1 << n)])
            mult = np.bincount(charges)
            record = np.zeros((n+1, n+1, n+1))
            for mask in words:
                t = charges[mask]
                k = charges[words & mask]
                np.add.at(record[t], (k, charges), p**t*(1-p)**(n-t)/mult[charges])
            np.testing.assert_allclose(record.sum(axis=(0, 1)), 1, atol=1e-12, rtol=0)
            x = np.arange(n+1)/n
            t, k = np.indices((n+1, n+1))
            d = np.divide((1+2*b/n)*k + (1-t/n)*b, t+2*b,
                          out=np.full(t.shape, 0.5), where=t+2*b > 0)
            np.testing.assert_allclose(record @ (q*x), d * (record @ q),
                                       atol=3e-13, rtol=0)
            risk = (record*(d[:, :, None]-x)**2).sum(axis=(0, 1))
            np.testing.assert_allclose(q @ risk, max(risk), atol=2e-13, rtol=0)
            if b:
                np.testing.assert_allclose(risk, risk[0], atol=2e-13, rtol=0)
                # Every likelihood of one remaining sensor gives a linear constraint.
                constraints = record[n-1, :n, :] * (x-d[n-1, :n, None])
                assert np.linalg.matrix_rank(constraints) == n
            cases += 1
    print(f"Exhaustive finite charge and mask checks: {cases}")


def untagged_check():
    """Compare a Hermitian readout with spectral QFI from the mixed survivor state."""
    for rate in (2, 20):
        gaps = []
        for n in (32, 64, 128):
            t = 3
            b = shape(n, rate)
            k = np.arange(t+1)
            h = np.arange(n-t+1)[:, None]
            w = h+k
            columns = np.sqrt(betabinom.pmf(w, n, b, b)*hypergeom.pmf(k, n, w, t))
            y = h/n
            means = (y*columns**2).sum(axis=0)/(columns**2).sum(axis=0)
            v = -2j*(y-means)*columns
            gram = columns.T @ columns
            vp = v - 0.5*columns @ np.linalg.solve(gram, columns.T @ v-v.conj().T @ columns)
            left = np.linalg.solve(gram, columns.T)
            proj = columns @ left
            j = vp @ left
            obs = j + j.conj().T - proj @ j @ proj
            np.testing.assert_allclose(obs, obs.conj().T, atol=2e-10, rtol=0)
            np.testing.assert_allclose(obs @ columns, vp, atol=2e-10, rtol=0)
            rho = columns @ columns.T
            drho = -1j*(y-y.T)*rho
            score = 2*np.trace(drho @ obs).real - np.trace(rho @ obs @ obs).real
            refined = np.linalg.norm(v)**2
            np.testing.assert_allclose(refined-score, np.linalg.norm(vp-v)**2,
                                       atol=2e-10, rtol=0)
            vals, vecs = eigh(rho)
            total = vals[:, None]+vals[None, :]
            derivative = vecs.T @ drho @ vecs
            info = np.sum(np.divide(2*abs(derivative)**2, total,
                                    out=np.zeros_like(total), where=total > 1e-12))
            assert score-2e-10 <= info <= refined+2e-10
            gaps.append(refined-score)
        assert 0 <= gaps[-1] < gaps[0]
        print(f"Untagged, lambda={rate}, t=3: scaled readout gaps {gaps[0]:.5g} to {gaps[-1]:.5g}")


def check():
    threshold()
    four_sensor_check()
    finite_equalizers()
    untagged_check()


if __name__ == "__main__":
    check()
