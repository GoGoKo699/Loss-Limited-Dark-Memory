"""Check dark amplitude-damping formulas and small overlapping profiles.

Dependencies: NumPy and SciPy. Run with Python 3.10 or newer.
"""

from math import comb

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize_scalar
from scipy.special import xlogy


def graded_basis(emitters):
    sectors = [[] for _ in range(emitters + 1)]
    for mask in range(1 << emitters):
        sectors[mask.bit_count()].append(mask)
    return sectors


def lowering_matrix(profiles, source, destination):
    coordinates = {mask: row for row, mask in enumerate(destination)}
    row_block = len(destination)
    matrix = np.zeros((len(profiles) * row_block, len(source)), dtype=np.int64)
    for profile, coefficients in enumerate(profiles):
        for col, mask in enumerate(source):
            for emitter, coefficient in enumerate(coefficients):
                site = 1 << emitter
                if coefficient and mask & site:
                    row = profile * row_block + coordinates[mask ^ site]
                    matrix[row, col] = coefficient
    return matrix


def rank_mod_prime(matrix, prime=65521):
    """Return a modular rank certificate, hence a lower bound on real rank."""
    rows, cols = matrix.shape
    reduced = matrix % prime
    rank = 0
    for col in range(cols):
        possible = np.flatnonzero(reduced[rank:, col])
        if not possible.size:
            continue
        pivot = rank + int(possible[0])
        reduced[[rank, pivot]] = reduced[[pivot, rank]]
        inverse = pow(int(reduced[rank, col]), -1, prime)
        pivot_row = (reduced[rank, col:] * inverse) % prime
        remaining = reduced[rank + 1 :, col:]
        remaining[:] = (remaining - remaining[:, :1] * pivot_row) % prime
        rank += 1
        if rank == rows:
            break
    return rank


def sector_nullity_bounds(profiles):
    basis = graded_basis(len(profiles[0]))
    return [1] + [
        len(source) - rank_mod_prime(lowering_matrix(profiles, source, destination))
        for source, destination in zip(basis[1:], basis)
    ]


def sector_states(profiles):
    emitters = len(profiles[0])
    basis = graded_basis(emitters)
    ground = np.zeros((1 << emitters, 1 << emitters))
    ground[0, 0] = 1
    states = [ground]
    for source, destination in zip(basis[1:], basis):
        kernel = null_space(lowering_matrix(profiles, source, destination))
        dimension = kernel.shape[1]
        if not dimension:
            break
        state = np.zeros_like(ground)
        state[np.ix_(source, source)] = kernel @ kernel.T / dimension
        states.append(state)
    return np.array(states)


def damp_density(density, survival, emitters):
    """Apply both local Kraus operators, directly on a dense physical matrix."""
    indices = np.arange(len(density))
    for emitter in range(emitters):
        site = 1 << emitter
        occupied = (indices & site) != 0
        upper = indices[occupied]
        lower = upper ^ site
        scale = np.where(occupied, np.sqrt(survival), 1)
        result = density * scale[:, None] * scale[None, :]
        result[np.ix_(lower, lower)] += (1 - survival) * density[np.ix_(upper, upper)]
        density = result
    return density


def thin(populations, survival):
    return np.array([
        sum(
            populations[k] * comb(k, j) * survival**j * (1 - survival)**(k - j)
            for k in range(j, len(populations))
        )
        for j in range(len(populations))
    ])


def entropy(probabilities):
    probabilities = np.clip(probabilities, 0, 1)
    return -np.sum(xlogy(probabilities, probabilities)) / np.log(2)


def binary_entropy(population):
    return entropy([population, 1 - population])


def max_over_population(function):
    optimum = minimize_scalar(lambda p: -function(p), bounds=(0, 1), method="bounded",
                              options={"xatol": 1e-13})
    assert optimum.success
    return max(function(0), function(1), -optimum.fun)


def check_uniform_groups():
    rng = np.random.default_rng(4488)
    largest_matrix_error = 0.0
    largest_information_error = 0.0
    count = 0
    for emitters in range(2, 7):
        states = sector_states([[1] * emitters])
        dims = [comb(emitters, k) - (comb(emitters, k - 1) if k else 0)
                for k in range(emitters // 2 + 1)]
        assert sector_nullity_bounds([[1] * emitters]) == (
            dims + [0] * (emitters + 1 - len(dims))
        )
        for _ in range(3):
            populations = rng.dirichlet(np.ones(len(dims)))
            state = populations @ states.reshape(len(dims), -1)
            state = state.reshape(states[0].shape)
            for survival in (0.52, 0.72, 0.89, 0.97, 0.999):
                dense_entropy = []
                sector_entropy = []
                for t in (survival, 1 - survival):
                    dense = damp_density(state, t, emitters)
                    weights = thin(populations, t)
                    predicted = weights @ states.reshape(len(dims), -1)
                    error = np.max(np.abs(dense - predicted.reshape(dense.shape)))
                    largest_matrix_error = max(largest_matrix_error, error)
                    dense_entropy.append(entropy(np.linalg.eigvalsh(dense)))
                    sector_entropy.append(entropy(weights) + weights @ np.log2(dims))
                error = abs((dense_entropy[0] - dense_entropy[1])
                            - (sector_entropy[0] - sector_entropy[1]))
                largest_information_error = max(largest_information_error, error)
                count += 1
    assert largest_matrix_error < 1e-12
    assert largest_information_error < 1e-12
    print(f"Uniform B=2..6: {count} cases, max matrix error={largest_matrix_error:.3g}, "
          f"max coherent-information error={largest_information_error:.3g} bits")


def check_four_emitter_overlap():
    overlapping = [[1, 1, 1, 0], [0, 1, 1, 1]]
    separate = [[1, 1, 0, 0], [0, 0, 1, 1]]
    assert sector_nullity_bounds(overlapping) == [1, 2, 0, 0, 0]
    assert sector_nullity_bounds(separate) == [1, 2, 1, 0, 0]
    states = sector_states(overlapping)
    print("B=4 r=2: survival, overlapping capacity, disjoint capacity, excess penalty")
    for survival in (0.51, 0.65, 0.8, 0.9, 0.99, 1.0):
        loss = 1 - survival

        def baseline(population):
            return binary_entropy(survival * population) - binary_entropy(loss * population)

        def dense_information(population):
            state = (1 - population) * states[0] + population * states[1]
            receiver = damp_density(state, survival, 4)
            environment = damp_density(state, loss, 4)
            return entropy(np.linalg.eigvalsh(receiver)) - entropy(np.linalg.eigvalsh(environment))

        overlapping_capacity = max_over_population(
            lambda p: baseline(p) + (2 * survival - 1) * p
        )
        assert abs(max_over_population(dense_information) - overlapping_capacity) < 1e-11
        separate_capacity = 2 * max_over_population(baseline)
        excess = separate_capacity - overlapping_capacity
        assert excess > 0
        print(f"  {survival:.2f}, {overlapping_capacity:.9f}, {separate_capacity:.9f}, {excess:.9f}")


def check_franel_counts():
    print("Three-class overlap: emitters, graded nullities, total, Franel count")
    for size in range(1, 4):
        profiles = [[1] * size + [0] * size + [1] * size,
                    [0] * size + [1] * size + [1] * size]
        upper_bounds = sector_nullity_bounds(profiles)
        count = sum(upper_bounds)
        franel = sum(comb(size, k)**3 for k in range(size + 1))
        assert count == franel  # The Jordan-chain count gives the exact total.
        print(f"  {3 * size}, {upper_bounds}, {count}, {franel}")


def check_nine_emitter_separation():
    emitters = 9
    overlap_dimension = sum(comb(3, k)**3 for k in range(4))
    disjoint_dimension = min(
        comb(a, a // 2) * comb(b, b // 2) * 2**(emitters - a - b)
        for a in range(1, emitters)
        for b in range(1, emitters + 1 - a)
    )
    assert (overlap_dimension, disjoint_dimension) == (56, 60)
    loss = 1e-4
    capacity_gap_bound = (
        np.log2(disjoint_dimension / overlap_dimension)
        - 2 * emitters * binary_entropy(loss)
    )
    assert capacity_gap_bound > 0.072
    print(f"B=9 r=2: overlap exceeds every disjoint split by at least "
          f"{capacity_gap_bound:.6f} qubits at loss {loss:g}")


if __name__ == "__main__":
    check_uniform_groups()
    check_four_emitter_overlap()
    check_franel_counts()
    check_nine_emitter_separation()
