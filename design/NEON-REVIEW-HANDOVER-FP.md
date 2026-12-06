### A. Is the claimed cause in point 2 proven, plausible, or unsupported?
**Plausible, and completely unsupported.** You saw an absence of Handover buzzwords in the rationales and invented a neat story about the agent's internal psychology ("it noticed it lacked files, tools, and a second agent, so it silently aborted the whole procedure"). That is post-hoc storytelling, not causal evidence.

Several simpler explanations fit the exact same data:
* **Prompt length and dilution:** Handover is 3,538 characters versus Ladder's 2,660. Burying the ladder inside ~900 extra characters of competing rules can drown it out even if every single rule were runnable.
* **Ordering and salience:** Where the ladder sits inside Handover versus Ladder changes primacy/recency attention. You never controlled for position.
* **One batch per arm ($N=1$) and sampling/proposer variation:** You only rolled the dice once per arm on the estimation family. Handover and Baseline could easily have both drawn the dominant default trajectory by plain sampling luck.
* **Persona/framing interference:** "Handover" frames the job as compliance/review rather than active problem-solving. It may suppress exploration even with tools present.
* **No ablation:** You never removed the "unrunnable" parts one by one or tested a length-matched control. Until you do, point 2 is a guess.

---

### B. Is the ladder win in point 3 real evidence or one lucky batch? What number settles it?
**Right now it is indistinguishable from one lucky batch.** Calling this "18/18 vs 13/18" or "5 wins" inflates the sample size through two mistakes:
1. **Padded denominator:** The 10 spectral tasks hit a 10/10 ceiling in every arm. They add zero signal.
2. **Pseudo-replication by batching:** All 8 estimation tasks were run in **one subagent batch per arm**. All 5 divergences were the exact same edge case (near-balanced $J \approx K$ within 7%) with the exact same winning choice (`single_plaquette electric`). Inside one context window, tasks are not independent—once the agent breaks away from the dominant-coupling heuristic on one near-balanced task, in-context consistency carries it across the other four. Your true sample size for the divergence is **$N = 1$ batch**, not 5 independent wins.

The rationale forensics don't rescue you. LLMs routinely echo prompt terms ("load-bearing", "counter-case") to justify choices after the fact—and one of the 5 wins had no ladder language at all, which you conveniently dismissed as "speculative."

**What settles it:**
* **Best design (unbatched):** Run **1 task per independent subagent call** on at least **20 fresh near-balanced/hard estimation tasks per arm** (paired across arms). Using a paired test (McNemar), you want at least **8 discordant wins for Ladder with $\le 1$ loss** (8–0 is $p = 0.008$; 8–1 is $p = 0.039$).
* **If you insist on batching:** The *batch* is the unit of analysis, not the task. You need at least **8 independent batches per arm** (fresh seeds, randomized task order), with Ladder beating Baseline/Handover on at least **7 of 8 batches**.

---

### C. Is the proposed path in point 4 the right next test, and what is the single most important change?
**No.** Point 4 scrambles premature deployment, test-set cheating, and broken statistics into one messy plan:
* **"Use ladder alone for method choices"** acts on an unreplicated $N=1$ batch result.
* **"Force one counter-case line against the regime-default choice"** is blatant overfitting—you are smuggling the exact failure mode of these 5 tasks into a supposedly general prompt.
* **"Same plus-3 bar" across "several batches" on "estimation-heavy seeds"** makes no statistical sense. "+3" was an arbitrary threshold tied to 18 tasks, not a scaled test across multiple batches.
* **Testing a new "Handover light-check" arm while mutating Ladder** mixes replication with redesign.

**The single most important change:** **Eliminate multi-task batching—run one task per independent subagent call—and replicate the unmodified arms on fresh estimation tasks with a real paired statistical bar before changing any prompts.**

---

### D. Fixing the Handover skill based only on this evidence
* **Smallest change to make:** Add a **1–2 line applicability gate** at the top of Handover: when operating in a one-shot, no-tool, single-agent decision, explicitly skip the artifact/multi-agent steps and run only the core claim/counter-case check. It is low-regret, leaves multi-round workflows intact, and gives you a clean thing to test.
* **Change to refuse to make yet:** Do **not** strip Bottleneck-first, Claim Testing, or Separation of Powers out of Handover, do **not** split off a separate "ladder-only" skill, and do **not** bake a "counter-case against the regime-default choice" patch into the skill. You tested a multi-round, tool-using skill inside a no-tool, single-round box and haven't even replicated the Ladder win—gutting the skill on this evidence would be reckless.

---

### E. Verdict
**No**—with one correlated batch per arm and an unreplicated Ladder win, you have at most an unverified warning sign that Handover goes inert in out-of-distribution one-shot tasks, not a proven performance gap.
