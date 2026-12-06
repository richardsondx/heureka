### 1. WHERE IT STILL FOOLS ITSELF

**1. The statistical gate cannot tell signal from coin flips.**
*   **Failure mode:** N=20 Hard tasks is too small to separate a real gain from random choice flips near the grading boundary. Running 9 solo tests multiplies this false-positive risk.
*   **Concrete Z2 scenario:** A candidate tweaks the prompt schema. On 20 Hard tasks sitting near the 5 percent energy cliff or 15 percent gap cliff, 4 baseline misses nudge from 5.3 percent error to 4.8 percent error, and 1 baseline pass nudges the other way. Net gain is +3 with 4 misses flipped. The candidate passes Tests 3 through 10. Yet a two-sided McNemar test on 4 up and 1 down gives p = 0.375 (one-sided p = 0.188). Even 4 up and 0 down gives two-sided p = 0.125. The system promotes noise with full confidence.
*   **Evidence in design:** Section 2 sets N=20 Hard tasks and a Keep bar of `>= +3 net` and `>= 4 misses flipped` across Tests 3 to 10, with no statistical significance check.

**2. The "bare baseline" is already prompted with guidance, and rationales are not causal proof.**
*   **Failure mode:** Forcing the baseline to justify rejecting defaults and predict failure modes injects caution-shift framing on day one. Treating model rationales as ground truth confuses post-hoc storytelling with causal mechanism.
*   **Concrete Z2 scenario:** In Test 1, the 4,220-character limits text dilutes attention and makes the model pick a timid `truncation_k` on a balanced coupling task. Because the schema demands an `expected_failure_mode`, the model writes a fluent physics excuse about truncation error. The analyst logs `caution_shift` when the real cause was attention `dilution`. Meanwhile, the baseline itself is already nudged toward defaults because it must fill in `rejected_default_reason` on every call.
*   **Evidence in design:** Section 1 embeds `rationale` (`chosen_rule`, `rejected_default_reason`, `expected_failure_mode`) into the baseline JSON schema and claims "Logging rationales eliminates Run 4's guesswork between dilution and caution shift."

**3. "Fresh seeds" on a 2x2 lattice hide overfitting to a tiny physics space.**
*   **Failure mode:** Treating new random seeds from the same narrow coupling interval as independent generalization tests.
*   **Concrete Z2 scenario:** A 2x2 Z2 gauge lattice has a very small parameter space, mostly controlled by the magnetic-to-electric coupling ratio. After Day 1 calibration and Days 2 to 4 logs, the engineer knows the exact error curve from exact diagonalization truth. Fresh seeds on Days 5 to 7 just sample neighboring decimals from that same curve. A hand-tuned rule passes every fresh-seed check while memorizing one toy phase diagram.
*   **Evidence in design:** Section 1 relies only on a Seed Registry (`USED` flags) for freshness. There is no locked out-of-distribution coupling regime and no unseen lattice geometry (like 2x3).

**4. Test 1 has a broken gray zone and overgeneralizes one bloated prompt into a global ban.**
*   **Failure mode:** Non-complementary pass/kill math, plus banning an entire delivery pattern based on a single bad 4,220-character artifact.
*   **Concrete Z2 scenario:** First, suppose a prompt in Test 1 changes choices on 2 of 30 Tax tasks and improves error on both. It fails the Keep bar (`choice divergence <= 1`) AND fails the Kill bar (`choice divergence >= 2 tasks with higher error`). Second, when the 4,220-char Run 4 essay loses 1 Tax task, the runner concludes that all `pre_choice_prose` is harmful, even though it never tested a 150-character rule.
*   **Evidence in design:** Section 2 claims "Keep and kill bars are exact complements," then writes mismatched divergence rules in Test 1, and lets Test 1 ban the entire `pre_choice_prose` pattern.

**5. Test 2 ("Two-Size Inspect") leaks full-problem physics as an inspection step.**
*   **Failure mode:** Confusing a trial run on the actual test lattice with a scalable small-system probe.
*   **Concrete Z2 scenario:** On a 2x2 test task, the inspect step evaluates the draft approximation on both a single plaquette and the full 2x2 lattice at the task's visible couplings. The agent literally sees how its draft behaves on the target problem before committing. That verdict will not transfer to a 4x4 lattice where full-size inspection is unavailable.
*   **Evidence in design:** Section 2 Test 2 specifies "deterministic inspect on both a single plaquette and the full 2x2 lattice at visible couplings."

---

### 2. WHAT IT WOULD WRONGLY KILL

**1. New physics moves that need usage instructions (the Action + Policy Catch-22).**
*   **Mechanism:** Strict one-at-a-time solo testing (Section 3) combined with the verb-mapping intake gate (Section 1, item 6).
*   **How it dies:** Test 9 adds a new solver move (like a coupling-limit or flow estimator) to the JSON menu with zero prose. The bare model does not know when this new verb beats `single_plaquette`. It either ignores the move (`NO_EFFECT`) or misuses it on Tax tasks (`POSITIVE_TAX`). You cannot add the usage rule first because intake rejects verbs not yet in the menu. Any real (new move + usage rule) bundle is permanently locked out.

**2. High-precision specialist components tested on the mixed Hard Set.**
*   **Mechanism:** Hard Set dilution paired with a fixed `>= 4 baseline misses flipped` bar on N=20 tasks.
*   **How it dies:** The Hard Set mixes mirage, representation-tradeoff, and magnetic-gap tasks where baseline passes 30 to 70 percent. In a 20-task mixed draw, mirage tasks might be 7 tasks, with only 3 baseline misses. A component that fixes 100 percent of mirage errors can flip at most 3 tasks and fails the 4-flip bar. Meanwhile, Tests 5 and 8 quietly get dedicated 20-task slices, creating an arbitrary double standard.

**3. Real gains killed by one Tax-cliff nudge or one JSON glitch.**
*   **Mechanism:** Zero-tolerance Tax loss (0/20 or 0/30), zero-retry JSON grading (0/40), and temperature-0 API jitter.
*   **How it dies:** Tax tasks only require a `>= 95 percent` baseline pass rate, so passing baseline tasks can sit at 4.9 percent error right next to the 5 percent cliff. A component that wins +7 Hard tasks dies if one Tax task moves from 4.9 to 5.1 percent error. Likewise, even 99 percent JSON reliability gives a 33 percent chance of at least one formatting glitch across 40 calls, killing a valid mechanism with zero retries.

**4. Short, clean pre-choice rules.**
*   **Mechanism:** Coarse `delivery_pattern` blocking in the Negative Catalogue triggered by Test 1.
*   **How it dies:** Test 1 kills the 4,220-character essay and bans `pre_choice_prose` at intake. A tight 150-character pre-choice rule with zero dilution tax is blocked before it ever runs.

**5. Sound control rules whose first threshold guess is slightly off.**
*   **Mechanism:** Rigid overturn rules, stricter 0/30 Tax bars on retest, and `PERMANENTLY_KILLED` after a second miss (Section 4).
*   **How it dies:** A real coupling trigger (Test 5) or witness alarm (Test 3) fails its first test because the engineer picked threshold 1.5 instead of 2.0. The overturn rules forbid simple tuning or punish the retest with a 0/30 Tax bar and tighter +0.003 drift cap, making good rules easy to kill permanently.

**6. Useful specialist components during Canary Ablations.**
*   **Mechanism:** Section 5 demotes any active component if removing it costs `<= 1` Hard task on a 20-task mixed draw.
*   **How it dies:** A specialist worth +2.5 Hard tasks on average will frequently show a drop of 1 task on a random draw of 20 mixed tasks. It gets demoted and logged as obsolete by sampling noise.

---

### 3. WHAT IT WOULD WRONGLY KEEP

**1. Hard-coded 2x2 solver heuristics disguised as agent guidance.**
*   **How it passes:** Tests 4, 5, and 8 wire coupling thresholds and menu locks directly into the runner. An engineer who knows the 2x2 exact diagonalization map can hard-code "if magnetic/electric > X, force `magnetic_z`". It easily scores +6 Hard tasks and 0 Tax loss. The agent learned nothing. The system just accepted a hard-coded 2x2 lookup rule.

**2. Blind rejection sampling disguised as a smart witness check (Test 3).**
*   **How it passes:** On a small legal menu with only a few viable approximations, any witness alarm that fires mostly on Hard tasks and forces a second call will push the agent onto its second-choice option. That blind switch alone can flip 4 misses without the witness explanation adding any real guidance.

**3. Lucky noise winners from running 9 tests at N=20.**
*   **How it passes:** Because 4 flips up and 1 down passes the bar at p = 0.375, testing 9 candidates that perturb borderline choices gives a high chance that at least one useless component clears +3 by luck and enters runtime.

**4. Tail-degrading components hiding under median Tax drift.**
*   **How it passes:** The Tax bar checks binary passes and *median* error drift (`<= +0.005` energy, `<= +0.015` gap). A component can push 40 percent of Tax tasks from 1.0 percent error up to 4.6 percent error. Every task still passes under 5 percent and the median barely moves, yet the runtime is now fragile right below the cliff.

**5. Target-size peekers (Test 2).**
*   **How it passes:** Inspecting the full 2x2 lattice lets the agent preview its approximation on the exact test system, clearing the +4 Hard bar without proving a method that scales past 2x2.

---

### 4. SMALLEST FIXES

*   **N=20 underpowering and weak flip bar:** **No small fix exists.** You cannot shrink statistical noise with clever harness code. To get a real one-sided p < 0.05 on paired binary outcomes and survive multiple testing across ~9 candidates, switch to a two-stage gate: keep the 20-task run as a cheap kill screen, then require any screen winner to pass a fresh 40-task confirmation test (requiring a one-sided McNemar p < 0.05, such as 7 up / 1 down) before promotion. Real cost: 80 to 160 extra calls per candidate that clears the first screen, or cutting Week 1 from 7 candidates down to 4.
*   **Baseline `rationale` contamination and confabulation:** Delete the `rationale` object from the baseline schema so the baseline outputs pure executable JSON. In Test 1, separate dilution from caution shift by comparing the direction of choice shifts against the length-matched placebo (and choice logprobs if available), not self-reported prose. Cost: 0 calls, less prose.
*   **2x2 coupling-space overfitting:** Lock a small **Held-Out Generalization Set** on Day 1 (an unseen anisotropic coupling slice or a 2x3 lattice where exact diagonalization is still cheap). Never inspect its logs during Week 1. Run it once as a final gate before permanent promotion. Cost: 40 calls per winner only.
*   **Test 1 gray zone and overbroad `pre_choice_prose` ban:** Make the Test 1 divergence Kill bar strictly `choice divergence >= 2` (or drop divergence and grade only passes and error). Scope the banned pattern key to length bands (for example, `pre_choice_prose_over_1000_chars`) so short rules under 300 chars remain testable. Cost: 2 lines of code, 0 calls.
*   **Test 2 full-2x2 inspect leak:** Restrict the inspect step to subsystems strictly smaller than the test lattice (single plaquette and 1x2 strip, never the full 2x2 target). Cost: small runner change, 0 calls.
*   **Action + Policy Catch-22 (Test 9):** Add an **Atomic Bundle** intake rule. A new executable menu move may be tested paired with a short, capped schema description (under 150 chars) of its target regime. If the bundle passes, ablate the description later. Cost: 1 intake rule, 0 calls.
*   **Mixed Hard Set dilution vs. specialist slices:** Require every Component Manifest to declare its target Hard slice up front. Test all components on 20 tasks from their declared slice, and move the non-target Hard slices into the Tax/Spillover set. Cost: 0 extra calls.
*   **Zero-tolerance Tax cliff and JSON glitches:** Turn on API-level constrained JSON decoding so syntax glitches drop to zero without changing the prompt. For Tax tasks, require Day-1 calibration to pick Tax tasks with safety margin (baseline error <= 3 percent energy, <= 10 percent gap), and replace hard-kill on 1 Tax loss with a 20-task Tax tiebreaker whenever Hard gain is >= +5. Cost: 1 API parameter plus rare 20-call tiebreakers.
*   **Threshold tuning trap and noisy Canary Ablations:** Allow one pre-registered threshold pick on a small 15-task dev split before locking a rule for its fresh-seed test (no penalty against permanent kill). Run Canary Ablations only on each component's declared target slice with N >= 30. Cost: ~15 to 30 dev calls for parameterized rules; slightly larger rare audits.
*   **Hard-coded 2x2 heuristics (Tests 4, 5, 8):** Add a **Zero-LLM Deterministic Baseline** to any test that wires coupling thresholds or menu locks into code. If the wired rule alone matches the LLM+rule score, log it as a solver upgrade, not an agent guidance win. Cost: 0 LLM calls (local CPU only).
*   **Blind rejection sampling in Test 3:** If Test 3 passes, run a quick control on the triggered tasks only, replacing the named witness text with a generic "first choice failed check; pick another legal option" prompt. Keep the witness text only if it beats the generic switch. Cost: ~10 to 15 calls, only if Test 3 passes.
*   **Tail error hiding under median drift:** Add a 90th-percentile error drift cap on the Tax Set (for example, p90 energy drift <= +0.015, p90 gap drift <= +0.04) alongside the median cap. Cost: 1 line of scoring code, 0 calls.

---

### 5. THE ONE HOLE YOU WOULD FIX FIRST

**Fix the N=20 Hard Set statistical gate (paired with slice-targeted testing and a 40-task confirmation stage) first.**

Every single promise of this redesign rests on trustworthy keep-or-kill verdicts. Right now, the measuring stick itself is broken in both directions at once. On 20 mixed Hard tasks, a noise result of 4 flips up and 1 down clears the Keep bar at p = 0.375, while a genuinely perfect specialist on a 7-task sub-family cannot even reach the 4-flip floor. You can fix the rationale schema, the Test 1 math, and the intake rules, and Week 1 will still promote coin flips and kill real components. Because fixing statistical power changes how you spend the 1,000-call Week-1 budget (running fewer candidates through a real screen-plus-confirm pipeline instead of 9 underpowered trials), it must be fixed before Day 1 starts.
