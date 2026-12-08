#!/usr/bin/env python3
"""Check the compact Weyl jump for one Wick-quartic oscillator.

Run with NumPy and SciPy installed:
    OPENBLAS_NUM_THREADS=1 python3 part_ii/local_quartic_jump_check.py

The direct calculation uses an oscillator-basis diagonalization and a
shifted wavefunction overlap. The jump calculation instead integrates two
imaginary-time evolutions with shifted potentials and a linear source.
This check concerns the identity at finite slab length in one spatial mode.
"""

from typing import NamedTuple

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh
from scipy.special import roots_hermite


OMEGA = 1.3
COUPLING = 0.37
POSITION_SMEAR = 0.70
MOMENTUM_SHIFT = 0.85
SLAB_HALF_TIME = 1.15
FLAT_CUTOFF_RADIUS = 0.19
CUTOFF_RADIUS = 0.71
OSCILLATOR_DIMENSIONS = (10, 16, 24, 36, 52)
ODE_TOLERANCE = 2e-12
HERMITE_NODES, HERMITE_WEIGHTS = roots_hermite(144)


class WeylValues(NamedTuple):
    direct: complex
    jump: complex
    without_action_factor: complex


def time_cutoff(s):
    """Return the cutoff and its first two derivatives on the positive half."""
    if s <= FLAT_CUTOFF_RADIUS:
        return 1.0, 0.0, 0.0
    if s >= CUTOFF_RADIUS:
        return 0.0, 0.0, 0.0
    width = CUTOFF_RADIUS - FLAT_CUTOFF_RADIUS
    u = (s - FLAT_CUTOFF_RADIUS) / width
    value = (1 - u)**4 * (1 + 4*u + 10*u*u + 20*u**3)
    first = -140*u**3 * (1 - u)**3 / width
    second = -420*u*u * (1 - u)**2 * (1 - 2*u) / width**2
    return value, first, second


def profile(s):
    """Return F(s), F'(s), and J(s) = (-d²/ds² + omega²) F(s).

    Outward time is s >= 0. The positive half uses
    F(s) = (p/2) zeta(s) exp(-omega*s), and the negative half uses -F(s).
    """
    zeta, first, second = time_cutoff(s)
    amplitude = (MOMENTUM_SHIFT / 2) * np.exp(-OMEGA*s)
    return (
        amplitude * zeta,
        amplitude * (first - OMEGA*zeta),
        amplitude * (2*OMEGA*first - second),
    )


def action_factor_exponent():
    """E(H)/2 for the two odd halves, both of equal energy."""
    def integrand(s):
        value, derivative, _ = profile(s)
        return derivative**2 + (OMEGA*value)**2

    exponent, _ = quad(integrand, 0, CUTOFF_RADIUS, points=[FLAT_CUTOFF_RADIUS],
                       epsabs=1e-13, epsrel=1e-13)
    return exponent


def oscillator_polynomials(dimension, y):
    """Normalized Hermite polynomials at y = sqrt(omega) x."""
    values = np.empty((dimension, y.size))
    values[0] = 1.0
    values[1] = np.sqrt(2.0) * y
    for n in range(1, dimension - 1):
        values[n + 1] = (np.sqrt(2.0 / (n + 1)) * y * values[n]
                         - np.sqrt(n / (n + 1)) * values[n - 1])
    return values


def compute_weyl_values(dimension, coupling, action_exponent, source_sign=1):
    # The unshifted Hamiltonian is omega*N + coupling*:X^4:_c. The native
    # Wick constant is the free oscillator variance c = 1/(2*omega).
    wick_variance = 1 / (2*OMEGA)
    identity = np.eye(dimension)
    # Form powers before projection to keep paths through discarded basis states.
    padded_position = np.diag(np.sqrt(np.arange(1, dimension + 4) / (2*OMEGA)), 1)
    padded_position += padded_position.T
    retained = np.s_[:dimension, :dimension]
    position, position_sq, position_cube, position_fourth = (
        np.linalg.matrix_power(padded_position, degree)[retained]
        for degree in (1, 2, 3, 4)
    )
    hamiltonian = (
        np.diag(OMEGA*np.arange(dimension))
        + coupling * (position_fourth - 6*wick_variance*position_sq
                      + 3*wick_variance**2*identity)
    )
    energies, eigenvectors = eigh(hamiltonian)

    def evolve_from_free_vacuum(time):
        return eigenvectors @ (np.exp(-time*energies) * eigenvectors[0, :])

    # W(q,p) acts as exp(i*q*(x+p/2)) f(x+p). In the centered variable x,
    # the endpoints are x-p/2 and x+p/2, and the phase is exp(i*q*x).
    slab = evolve_from_free_vacuum(SLAB_HALF_TIME)
    phase = np.exp(1j*POSITION_SMEAR*HERMITE_NODES / np.sqrt(OMEGA))
    weighted_phase = HERMITE_WEIGHTS * phase / (np.sqrt(np.pi) * (slab @ slab))
    offset = np.sqrt(OMEGA) * MOMENTUM_SHIFT / 2
    left_shifted = slab @ oscillator_polynomials(dimension, HERMITE_NODES - offset)
    right_shifted = slab @ oscillator_polynomials(dimension, HERMITE_NODES + offset)
    direct = np.exp(-offset**2) * np.dot(weighted_phase, left_shifted * right_shifted)

    def propagate_half(branch_sign):
        def derivative(u, state):
            # Propagate from the outer edge toward the midpoint, so s decreases.
            shift, _, source = profile(CUTOFF_RADIUS - u)
            shift *= branch_sign
            source *= branch_sign * source_sign
            # The shifted interaction is :(X+shift)^4:_c with the same c.
            wick_difference = (
                4*shift*position_cube + 6*shift**2*position_sq
                + (4*shift**3 - 12*wick_variance*shift)*position
                + (shift**4 - 6*wick_variance*shift**2)*identity
            )
            shifted = hamiltonian + coupling*wick_difference + source*position
            return -shifted @ state

        outer_state = evolve_from_free_vacuum(SLAB_HALF_TIME - CUTOFF_RADIUS)
        solution = solve_ivp(derivative, (0, CUTOFF_RADIUS), outer_state,
                             rtol=ODE_TOLERANCE, atol=ODE_TOLERANCE/25, method="DOP853")
        if not solution.success:
            raise RuntimeError(solution.message)
        return solution.y[:, -1]

    basis = oscillator_polynomials(dimension, HERMITE_NODES)
    left_centered = propagate_half(-1) @ basis
    right_centered = propagate_half(1) @ basis
    without_action = np.dot(weighted_phase, left_centered * right_centered)
    jump = np.exp(-action_exponent) * without_action
    return WeylValues(direct, jump, without_action)


def main():
    action_exponent = action_factor_exponent()
    print(f"omega={OMEGA}, lambda={COUPLING}, q={POSITION_SMEAR}, p={MOMENTUM_SHIFT}, "
          f"T={SLAB_HALF_TIME}, H radius={CUTOFF_RADIUS}")
    print("dim      direct Weyl          compact jump          absolute discrepancy")
    for dimension in OSCILLATOR_DIMENSIONS:
        result = compute_weyl_values(dimension, COUPLING, action_exponent)
        print(f"{dimension:3d}      {result.direct.real:.14f}      "
              f"{result.jump.real:.14f}      {abs(result.direct-result.jump):.3e}")

    dimension = OSCILLATOR_DIMENSIONS[-1]
    assert abs(result.direct - result.jump) < 2e-8, "Compact jump disagrees with direct overlap"
    print(f"E(H)/2 = {action_exponent:.12f}")
    reversed_source = compute_weyl_values(dimension, COUPLING, action_exponent, source_sign=-1)
    omitted_source = compute_weyl_values(dimension, COUPLING, action_exponent, source_sign=0)
    phase = np.exp(0.5j*POSITION_SMEAR*MOMENTUM_SHIFT)
    controls = {
        "reversed J sign": reversed_source.jump,
        "omitted J": omitted_source.jump,
        "omitted e^(-E/2)": result.without_action_factor,
        "uncanceled CCR phase": phase * result.jump,
    }
    for name, value in controls.items():
        error = abs(result.direct - value)
        print(f"{name:20s} error: {error:.3e}")
        assert error > 1e-4, f"The check did not distinguish {name}"

    free = compute_weyl_values(dimension, 0.0, action_exponent)
    analytic = np.exp(-0.25 * (POSITION_SMEAR**2/OMEGA + OMEGA*MOMENTUM_SHIFT**2))
    free_error = max(abs(free.direct - analytic), abs(free.jump - analytic))
    print(f"free analytic value: {analytic:.14f}, maximum error: {free_error:.3e}")
    assert free_error < 2e-9, "Free Weyl value disagrees with the Gaussian formula"


if __name__ == "__main__":
    main()
