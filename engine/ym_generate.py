"""Task generator for the Yang-Mills adjacent pilot.

Generates seeded tasks for a finite Z2 lattice gauge theory: a 2 by 2
periodic lattice, 8 links, couplings (J, K). The generator picks the
couplings only. It builds no Hamiltonian and computes no spectrum, so
it shares no code path with the checker.

Model (built by the checker, stated here for the record):
  H = -J * sum over links of X_l  -  K * sum over plaquettes of ZZZZ_p
Links: h(x, y) index y*2 + x, v(x, y) index 4 + y*2 + x, x and y in {0, 1}.
Plaquette (x, y): h(x, y), v(x+1, y), h(x, y+1), v(x, y), indices mod 2.
"""

import math
import random

GENERATOR_NAME = "ym-z2-2x2"
GENERATOR_VERSION = "1.0"


def make_task(seed):
    rng = random.Random(seed)
    J = round(rng.uniform(0.6, 1.4), 4)
    ratio = math.exp(rng.uniform(math.log(0.3), math.log(3.0)))
    K = round(J * ratio, 4)
    return {
        "seed": seed,
        "J": J,
        "K": K,
        "generator": GENERATOR_NAME,
        "generator_version": GENERATOR_VERSION,
    }


def make_tasks(seeds):
    return [make_task(s) for s in seeds]
