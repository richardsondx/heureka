"""Independent exact checker for the Yang-Mills adjacent pilot.

Builds the full Hamiltonian of the 2 by 2 periodic Z2 lattice gauge
theory (8 links, 256 basis states) and diagonalizes it exactly with
numpy. This module imports nothing from the strategies or the
generator. It takes couplings, returns ground state energy and gap.
"""

import numpy as np

N_LINKS = 8
DIM = 2 ** N_LINKS


def _plaquettes():
    plats = []
    for x in (0, 1):
        for y in (0, 1):
            bottom = y * 2 + x              # h(x, y)
            right = 4 + y * 2 + ((x + 1) % 2)  # v(x+1, y)
            top = ((y + 1) % 2) * 2 + x     # h(x, y+1)
            left = 4 + y * 2 + x            # v(x, y)
            plats.append((bottom, right, top, left))
    return plats


PLAQUETTES = _plaquettes()


def build_hamiltonian(J, K):
    H = np.zeros((DIM, DIM))
    # Diagonal: -K * sum over plaquettes of (-1)^(bits in plaquette)
    for state in range(DIM):
        diag = 0.0
        for p in PLAQUETTES:
            parity = 0
            for link in p:
                parity ^= (state >> link) & 1
            diag += -K if parity == 0 else K
        H[state, state] = diag
    # Off-diagonal: -J * X_l flips bit l
    for state in range(DIM):
        for link in range(N_LINKS):
            H[state, state ^ (1 << link)] += -J
    return H


def exact_spectrum(J, K):
    H = build_hamiltonian(J, K)
    evals = np.linalg.eigvalsh(H)
    E0 = float(evals[0])
    gap = float(evals[1] - evals[0])
    return E0, gap


def grade(E0_est, gap_est, J, K, e0_tol=0.05, gap_tol=0.15):
    """Return (solved, E0_exact, gap_exact, rel err E0, rel err gap)."""
    E0, gap = exact_spectrum(J, K)
    err_e0 = abs(E0_est - E0) / abs(E0)
    err_gap = abs(gap_est - gap) / gap if gap > 1e-12 else float("inf")
    solved = (err_e0 <= e0_tol) and (err_gap <= gap_tol)
    return solved, E0, gap, err_e0, err_gap
