# Foundation-Gap Records

The store defined in `FOUNDATION-CHECK.md`. One record per gap. A record closes only when the foundation resolves full under the foundation check and the closing line cites the file that now carries it.

Record format:

- **id**: `gap-` plus a short slug.
- **where it surfaced**: the attempt id, audit, hunt task, or map passage that exposed the gap.
- **prerequisite or obstruction**: the coverage id if one exists, or the obstruction signature if the gap came from the unknown-foundation path in FOUNDATION-CHECK.md.
- **state**: full, mapped, queued, missing, or suspected, as defined in FOUNDATION-CHECK.md.
- **what was done**: the foundation task created, the hunt outcome, the entry written, or "still open" with the reason.

The records below were seeded by the Yang-Mills readiness audit in `YANG-MILLS-READINESS.md` on 2026-12-04. They cover the Yang-Mills prerequisite chain only. Gaps outside that chain are filed here as they surface.

---

### gap-fiber-bundles

- **where it surfaced**: named as a gap in COVERAGE-PHYSICS.md, in the gap list under "What Yang-Mills needs" and again in the count block. Confirmed by the readiness audit, YANG-MILLS-READINESS.md row 10.
- **prerequisite or obstruction**: connections on principal bundles and characteristic classes. No coverage id exists.
- **state**: queued.
- **what was done**: still open. Foundation task 1 in YANG-MILLS-READINESS.md: write the mathematics entry. No entry written yet.

### gap-gauge-pde

- **where it surfaced**: the readiness audit, YANG-MILLS-READINESS.md row 9. Search evidence: "Uhlenbeck" appears in neither coverage map, and no PDE entry exists in either map.
- **prerequisite or obstruction**: nonlinear PDE for gauge fields: elliptic regularity, Coulomb gauge, Uhlenbeck compactness and removable singularity theorems. No coverage id exists.
- **state**: missing.
- **what was done**: still open. Foundation task 2 in YANG-MILLS-READINESS.md: add the mathematics entries. Nothing written yet. This gap was invisible to the repo before the audit: no flag had ever raised it.

### gap-euclidean-measures

- **where it surfaced**: the readiness audit, YANG-MILLS-READINESS.md row 23. Search evidence: "Gaussian measure", "Minlos", and "stochastic" appear in neither coverage map.
- **prerequisite or obstruction**: Euclidean fields as probability measures: Gaussian measures on distribution spaces, the Minlos theorem, stochastic quantization. No coverage id exists.
- **state**: missing.
- **what was done**: still open. Foundation task 3 in YANG-MILLS-READINESS.md: add the entries to the mathematics probability section. Nothing written yet. Like gap-gauge-pde, this gap was invisible before the audit.

### gap-sobolev-math-entry

- **where it surfaced**: named in COVERAGE-PHYSICS.md, which records that COVERAGE-MATH.md has no Sobolev entry. Confirmed by the readiness audit, YANG-MILLS-READINESS.md row 8.
- **prerequisite or obstruction**: Sobolev spaces and weak solutions. Physics coverage id: cov-sobolev-spaces-weak-solutions-become-first-class-objects, status full in the physics map.
- **state**: mapped.
- **what was done**: still open. Foundation task 4 in YANG-MILLS-READINESS.md: write the mathematics entry with its working theorems, embeddings and Rellich compactness.

### gap-index-theorem-math-entry

- **where it surfaced**: named in COVERAGE-PHYSICS.md, which records that COVERAGE-MATH.md has no entry for the index theorem. Confirmed by the readiness audit, YANG-MILLS-READINESS.md row 12.
- **prerequisite or obstruction**: the Atiyah-Singer index theorem as a working theorem. Physics coverage id: cov-atiyah-singer-index-theorem-at-work-in-gauge-theory, status full in the physics map.
- **state**: mapped.
- **what was done**: still open. Recorded here so the gap is not silent. It sits below the top 5 foundation tasks in YANG-MILLS-READINESS.md because Yang-Mills attempts cite the theorem more often than they apply it.

### gap-rg-flow-skill

- **where it surfaced**: COVERAGE-PHYSICS.md section 3, the Wilson 1971 renormalization group row, status queued. Confirmed by the readiness audit, YANG-MILLS-READINESS.md row 14.
- **prerequisite or obstruction**: renormalization group flow. Coverage id: cov-renormalization-group-explains-universality, status queued.
- **state**: queued.
- **what was done**: still open. Foundation task 5 in YANG-MILLS-READINESS.md: write the skill file, first of the two limit skills in that task.

### gap-constructive-limit-skill

- **where it surfaced**: COVERAGE-PHYSICS.md section 8, the Glimm and Jaffe constructive field theory row, status queued. Confirmed by the readiness audit, YANG-MILLS-READINESS.md row 21.
- **prerequisite or obstruction**: the constructive limit move: cutoffs in, uniform estimates, cutoffs out. Coverage id: cov-constructive-field-theory-interacting-theories-built-rigorously-in-two (truncated id as stored in index.json).
- **state**: queued.
- **what was done**: still open. Foundation task 5 in YANG-MILLS-READINESS.md: write the skill file, second of the two limit skills, after gap-rg-flow-skill.

### gap-constructive-limit-4d

- **where it surfaced**: COVERAGE-PHYSICS.md section 8, the 2026 four-dimensional scaling limit entry, status queued. Confirmed by the readiness audit, YANG-MILLS-READINESS.md row 22.
- **prerequisite or obstruction**: constructive limit existence in four dimensions. Coverage id: cov-existence-of-a-four-dimensional-yang-mills-theory-as-a-scaling-limit, status queued.
- **state**: queued.
- **what was done**: still open. Recorded so the frontier entry has a gap record. No foundation task is scheduled yet: the probing skill depends on gap-constructive-limit-skill closing first.

### gap-systematic-renormalization-skill

- **where it surfaced**: COVERAGE-PHYSICS.md section 6, the renormalization row, status queued. Confirmed by the readiness audit, YANG-MILLS-READINESS.md row 16.
- **prerequisite or obstruction**: systematic renormalization. Coverage id: cov-renormalization-makes-qed-predictions-finite-and-accurate, status queued.
- **state**: queued.
- **what was done**: still open. Recorded for completeness. It sits below the top 5 foundation tasks because the full dimensional regularization entry beside it carries part of the load today.
