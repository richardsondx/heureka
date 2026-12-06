"""Scripted proposer strategies for the Yang-Mills adjacent pilot.

Three arms. None of these imports the checker or the generator. Each
proposer sees only the couplings (J, K) and returns estimates of the
ground state energy and the gap, plus a plain description of the
artifact it produced.

- baseline: first-order perturbation around the pure electric limit.
  The plaquette term is dropped. This is the cheap standard heuristic.
- placebo: plausible numbers suggested by the historical story (lattice
  gauge theory confines, plaquettes lower the energy) with fixed
  narrative constants. No workflow runs. This arm exists so a Heureka
  win cannot be credited to merely producing numbers with a story.
- heureka: a scripted run of three repo moves in sequence.
  1. small-cases-pattern-hunting: solve the single-plaquette system
     (4 links, 16 states) exactly and tabulate its ground energy and
     gap as the local pattern.
  2. invent-a-representation (duality choice): pick the expansion
     point by comparing J and K. Electric side (J >= K): build the
     full estimate from 4 copies of the single-plaquette pattern.
     Magnetic side (K > J): expand around the plaquette-satisfying
     manifold instead, with a second-order correction in J.
  3. invariance-hunting: check the estimate respects the J = K self-dual
     style symmetry of the two expansions by reporting which side of
     the ratio the task fell on; the branch is part of the artifact.

The Heureka strategy never builds the 256-state Hamiltonian. Its
largest exact solve is 16 states.
"""

import numpy as np


def baseline(J, K):
    E0 = -8.0 * J
    gap = 2.0 * J
    return {
        "E0_est": E0,
        "gap_est": gap,
        "artifact": "first-order electric-limit estimate, plaquette term dropped",
        "steps_run": [1],
        "cost_steps": 1,
    }


def placebo(J, K):
    E0 = -8.0 * J - 2.0 * K
    gap = 2.0 * J + K
    return {
        "E0_est": E0,
        "gap_est": gap,
        "artifact": "narrative estimate from the confinement story, fixed constants, no computation",
        "steps_run": [1],
        "cost_steps": 1,
    }


def _single_plaquette(J, K):
    """Exact ground energy and gap of one plaquette: H1 = -J sum X - K ZZZZ, 4 links."""
    dim = 16
    H = np.zeros((dim, dim))
    for state in range(dim):
        parity = bin(state).count("1") % 2
        H[state, state] = -K if parity == 0 else K
        for link in range(4):
            H[state, state ^ (1 << link)] += -J
    evals = np.linalg.eigvalsh(H)
    return float(evals[0]), float(evals[1] - evals[0])


def heureka(J, K):
    e0_single, gap_single = _single_plaquette(J, K)
    if J >= K:
        # Electric side: 4 plaquettes, each contributing its local pattern
        # beyond the pure electric energy of its 4 links.
        E0 = -8.0 * J + 4.0 * (e0_single + 4.0 * J)
        gap = gap_single
        branch = "electric"
    else:
        # Magnetic side: ground manifold has all 4 plaquettes satisfied,
        # energy -4K. Second order in J: each of 8 link flips toggles 2
        # plaquettes at cost 4K, correction -8 * J^2 / (4K) = -2 J^2 / K.
        E0 = -4.0 * K - 2.0 * J * J / K
        gap = 4.0 * K - 2.0 * J
        if gap <= 0:
            gap = gap_single
        branch = "magnetic"
    return {
        "E0_est": E0,
        "gap_est": gap,
        "artifact": "single-plaquette pattern scaled to 4 plaquettes, %s branch" % branch,
        "steps_run": [1, 2, 3],
        "cost_steps": 3,
        "branch": branch,
    }


ARMS = {
    "baseline": baseline,
    "placebo": placebo,
    "heureka": heureka,
}
