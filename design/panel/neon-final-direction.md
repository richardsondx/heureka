# Discovery Skills Repo — Final Review & Actionable Direction

**Reviewer:** Gemini 4 Neon (Final Reviewer)  
**For:** Richardson  
**Scope:** Audit of Astra’s consolidated Round 2 synthesis against Opus Round 2 and Neon Round 2, followed by the corrected final build specification.

---

# PART 1: REVIEW OF ASTRA’S TACKLING

### Where Astra is right (one line each)
- Retiring the current prose runtime and quarantining the historical archive with zero fallback loading on retrieval miss is the right structural cut.
- Narrowing the target metric to an **independent, previously blocked, budgeted handoff**—and explicitly disclaiming proof certification and long-term mathematical fertility—fixes the core self-grading flaw.
- Killing `PARENT-HUB.md`, `SEQUENCES`, all prose meta-patterns, `INNOVATE.md`/mutation, `SELF-LEARNING.md` Rules 1–5, trap detectors, `Known Failures` write-back, Yang–Mills, `ADDING-A-SCIENCE.md` forced transfer, and heuristic hard-kills disposes of every fatal mechanism cleanly.
- Adopting one runner-owned event schema with UUIDs, intention-to-treat scoring, firewalled dev/eval stores, and separate harness-outage tracking eliminates blame laundering and ID/write races.
- Replacing Opus’s broken task-level sign test with a 5-arm paired pilot (Direct, Loop-only, Static Prose, Mismatched, Frozen Runtime) scored at the family level fixes the major statistical and control errors.
- Adjudicating the Opus-vs-Neon disputes (sign-test math, family clustering, LLM kappa = shared bias, bigram arithmetic, stale-snapshot reconciliation, and cutting both oversized Round 1 control stacks) is accurate.

---

### Gaps, Overclaims, Unbuildable Fixes, Missed Contradictions, and Quiet Revivals

#### 1. Overclaim & Contradiction: "Four versioned programs" vs. shared tools and free abandonment
Astra calls the four cards **"four versioned programs"** with typed bindings and implemented operations, yet also specifies: *"Give every arm access to the same operator implementations as ordinary tools"* and *"The agent remains free to abandon the card."*
- **Why this contradicts itself:** If all five arms already have the exact same executable Python operators as tools, and Arm E is free to ignore or leave the card, then Arm E is **not** running an executable program—it is reading a **structured prompt template with typed slots** that tells the model how to call those shared tools. Calling it an executable program overclaims what Arm E actually is. Conversely, if Arm E is a hard-coded state machine that forces deterministic tool execution between LLM calls, Astra never defines the orchestration engine or how the agent "abandons" it mid-state-machine.

#### 2. Under-specified & Unbuildable: The "bounded artifact language" and "deterministic consumer"
Astra requires a "bounded artifact language" consumed by a "separate, frozen deterministic consumer" across 12 independently designed families whose authors never see the cards.
- **The gap:** Astra never specifies what the artifact language *is*. If you try to invent a custom mathematical IR (e.g., an automaton/recurrence DSL), independent authors who never saw the cards will design families that don’t fit the DSL, and valid alternative representations will be rejected. The only buildable artifact format that accommodates blind-authored families and arbitrary admissible representations is a **sandboxed, pure Python module implementing a task-specified function signature** under hard CPU, memory, and import limits.

#### 3. Sabotaged Control (Arm D): Gluing the selected header onto a wrong body
Astra defines Arm D as *"another same-domain card’s body, substituted by a precommitted derangement **under the selected header**."*
- **Why this breaks the control:** Pairing Header A ("Quotient states by color symmetry") with Body B ("Convert recurrence into a bivariate series equation") creates an internally contradictory, broken prompt. That will confuse the model and artificially depress Arm D, making Arm E look better than it is. A fair mismatched control must serve a **complete, coherent wrong card** (matching header + body of the deranged card).

#### 4. Under-specified Bottleneck: The "frozen chooser" in Arms C, D, and E
Astra says *"a frozen chooser sees only the task and the same short menu"* and admits *"this experiment does not validate the chooser."*
- **The gap:** Astra gives no specification for the chooser (model, temperature, prompt, menu length). Worse, if the untuned chooser misclassifies 40% of tasks, Arm E runs a wrong card 40% of the time—collapsing E toward D and killing the entire runtime due to a weak prompt rather than bad cards. Without a pinned, neutral chooser spec *and* a post-hoc chooser diagnostic, a failed pilot cannot separate "cards don’t help" from "the chooser picked the wrong card."

#### 5. Internal Math Contradiction: "Include tasks where direct work suffices" vs. the 8/12 breadth gate
Astra instructs task authors to *"include tasks where direct work suffices"* AND excludes authors from seeing the four cards, while requiring Arm E to **strictly beat Arm C in at least 8 of 12 families**.
- **Why these collide:** On tasks where direct work suffices, A, C, and E will hit ceiling and tie (1.0 vs. 1.0). Add 2–3 blind-authored families that naturally fall outside the four cards (more ties or losses), and E has fewer than 8 families left where winning is even mathematically possible. Astra also forgot to mandate that every commissioned task ship with a **verified passing compact reference solution**—without which blind authors can accidentally submit #P-hard or incompressible tasks that *no* compact representation can solve within budget.

#### 6. Budget-Matching Loophole: Arm A gets multi-draft search; Arms B–E are left ambiguous
Astra specifies that Arm A *"can spend the saved context and compute on additional independent drafts; chooses its own submission using public checks,"* without stating whether Arms B–E may also iterate/redraft locally inside the same token cap, and without formally mandating a **public toy-scale checker** on every task. If only Arm A can iterate, A is unfairly advantaged; if all arms can iterate using a public small-case checker, state that as one uniform rule.

#### 7. Under-specified Step 2 "Replay" (Quiet revival of vague replay verification)
In Build Step 2, Astra says *"Run development replay, remove the essential operation, and try the close but wrong program. Have a second author supply a held-out fixture."*
- **The gap:** Astra does not state whether replay is run by a deterministic script or by the pinned LLM. Deleting a function from a deterministic script trivially fails (proving nothing about whether an agent can use the card). Running an LLM requires explicit seeds, arms, and pass criteria. Leaving this vague risks reviving Opus’s decorative-replay defect (O1.3).

#### 8. Quiet Revival of Cross-Session Constraints
In Section 1 and O1.1c, Astra writes *"Only an authorized correction supersedes an event; unresolved conflicting corrections disable the constraint."*
- **What was quietly revived:** Both hostile rounds killed cross-session `ruled-out` pruning. Within a single run, the agent only sees its own exact witnessed failures; across runs, nothing prunes another agent’s search. Referencing "disabling the constraint" carries over dead terminology from the killed cross-session `ruled-out` rule.

#### 9. Empty Placeholder for Phase 2 "Machine-Observable States"
Astra kills LLM-classified stuck states (correctly) and promises that a later Phase 2 learner will route on *"predeclared machine-observable states"*—but never names a single concrete predicate. Without specifying real, zero-LLM programmatic predicates computable from public task inputs, the Phase 2 self-learning design is still vapor.

#### 10. Complete Omission: How Sciences Plug In Later
Astra rightly deletes `ADDING-A-SCIENCE.md`, but offers zero replacement gate for how another math subfield or empirical science could ever enter the repo without re-introducing forced transfer.

#### 11. Unaddressed Workflow Gap: What Happens When an Agent Abandons a Card
Astra states *"The agent remains free to abandon the card"* and *"No skill chains in the first test,"* but never specifies the exact operational loop on a stuck problem—how the agent detects a dead end, invokes abandonment, or continues afterward (fallback to Loop-only on remaining budget).

---

# PART 2: IMPROVED FINAL DIRECTION

**Core Thesis to Test:** Retire the current 12-essay runtime. Keep the historical material strictly as an offline archive. Build and run **one decisive, pre-registered experiment** testing whether **four versioned structured Move Cards** improve an agent’s ability to construct a compact, runnable Python representation in finite weighted enumeration—over compute-matched direct solving, a bare loop, faithful static prose, and a coherent mismatched card.

---

## 1. Architecture (Layers, Contents, Runtime vs. Archive)

The repo is split into five physically separated layers. **The solving agent never touches the Archive or the Evaluation store.**

| Layer | Location | What It Holds | What the Agent Loads at Runtime |
|---|---|---|---|
| **1. Archive (Offline Only)** | `archive/` | The 12 historical prose essays, the 87-row ledger (pending contribution deduplication and source-locator audit), disputed `possible_instance` entries, retired `PARENT-HUB.md` / `INNOVATE.md` / `ADDING-A-SCIENCE.md` / `sciences/` drafts. | **Nothing.** Physically unmounted from the runner container. No fallback to history on retrieval miss. |
| **2. Frozen Move Library** | `cards/` | **4 versioned Move Cards** (`boundary_retention@v1`, `symmetry_quotient@v1`, `local_event_mark@v1`, `recurrence_to_series@v1`) + `menu.txt` (neutral 4-line functional index) + `prose/` (length-matched static prose renderings) + `tools/` (4 shared Python helper utilities). Each card is a schema-validated YAML/JSON spec containing: typed input slots, ordered procedure steps, stop/abandon conditions, limits, 1 worked dev example, and 1 near-miss contrast. | **In Arm E:** `menu.txt` (chooser only), then **one** selected card body. **In Arm C:** one prose rendering. **In Arm D:** one coherent deranged card. **In ALL arms (A–E):** the 4 shared Python helper utilities in `tools/`. |
| **3. Execution Runner** | `runner/` | Single CLI/API entry point; containerized Python 3.12 sandbox (no network, allowlisted stdlib + exact-arithmetic `fractions`/`sympy`); hard CPU, memory, wall-time, and token-budget ledger; deterministic artifact validator; pinned manifest (`model`, `release_hash`, `card_hashes`, `chooser_hash`, `checker_hash`, `split`). | Task specification, slow baseline enumerator, public small-case checker, artifact interface contract, shared `tools/`, remaining budget, and the assigned arm’s prompt packet. |
| **4. Evidence Store** | `evidence/` | Two physically separate append-only SQLite databases with disjoint OS/service credentials: `dev_store.db` and `eval_store.db`. Single runner process writes machine-populated `Assignment`, `Attempt`, `Consumer`, and `Correction` records. **Zero agent write permissions.** | **Nothing from the store.** Within a single run only, the runner returns exact stdout/stderr and witnessed mismatches from the agent’s own calls to the public small-case checker. |
| **5. Independent Evaluation** | `eval/` | Private sealed task families, hidden large-scale test cases, verified passing reference solutions, and the frozen deterministic **Consumer** that executes the submitted Python artifact under strict CPU/RAM caps and grades exact outputs (0 or 1). | **Nothing beyond the public interface.** Consumer receives only `(artifact.py, hidden_inputs)`—never the transcript, arm, or explanation. |

### The Concrete Artifact Contract (Fixing Astra’s IR Gap)
Every task defines a single pure Python interface, e.g.:
```python
def compute_distribution(params: dict) -> dict[tuple, int]:
    """Return exact integer weights/counts for the target parameter set."""
```
- An agent submits **one file** (`artifact.py`) using only allowlisted pure-Python/exact libraries (no hard-coded lookup tables for hidden inputs, no subprocess/network/filesystem reads).
- The frozen Consumer imports `artifact.py` in a fresh container with hard caps (e.g., **5.0 CPU-seconds, 512 MB RAM** per hidden test case) and checks exact equality against the hidden reference outputs across new lengths/parameters where the task’s supplied naive enumerator times out or blows memory.
- **Why this works:** Any valid compact representation (weighted automaton, transfer matrix, quotient DP, bivariate generating function, closed form) compiles naturally to pure Python without forcing blind-authored tasks into a fragile custom DSL.

### The 4 Move Cards & Shared Helper Tools
To prevent Arm E from secretly winning via better code libraries, **all 5 arms** receive the exact same 4 helper functions inside `tools/`:
1. `find_extension_collisions(enum_fn, small_n)` — searches for pairs of prefixes with equal naive summaries that diverge under legal extensions.
2. `check_relabeling_invariance(enum_fn, small_n,
