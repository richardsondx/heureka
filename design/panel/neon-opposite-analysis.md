### 1. WHY IT MADE THINGS WORSE OR CHANGED NOTHING

Across four runs, Heureka material never solved a single task that the baseline failed. In most tests it changed nothing. In the one clean solo test (Run 4), it cost 3 tasks. Below is the causal story, separating what the evidence proves from what it only suggests.

**Ceiling tasks and broken rules left no room to win.**
*Status: PROVES.*
In Run 1 Family 1, the exact answer sat right on the task menu. All 24 runs across all arms picked it and scored 0.000 error. In Run 3, every proposer broke the no-tools rule and ran exact diagonalization on its own, giving an 18 of 18 tie. In Run 4, the baseline already scored 18 of 18. A system cannot beat a 100 percent baseline.

**The task format blocked the skills' actual methods.**
*Status: PROVES that the format excluded the moves. SUGGESTS that this caused the ties.*
Limit 4 shows a direct mismatch. The physics skills teach flows, uniform estimates, and limits. The runner only accepted a basis, a truncation integer, a local method, and fitting forms. The log proves the agent could not output the moves the skills taught. It only suggests that this caused the flat scores, because the skills were never tested in a richer format.

**Naming a method in prose did not make the agent use it.**
*Status: PROVES.*
In Run 4, LIMIT 2 explicitly told the agent to use `magnetic_z` at keep 0 or 1 on magnetic tasks. The limits arm picked `magnetic_z` 0 times in 8 estimation tasks. Prose naming failed completely.

**The added material broke a working default.**
*Status: PROVES the pattern of harm in Run 4. SUGGESTS the underlying mental cause.*
In Run 4, the two arms made identical choices on 14 of 18 tasks. On the other 4 tasks, the baseline won by using the cheapest local method (`single_plaquette electric`). The limits arm abandoned that choice on all 4 tasks and did worse on all 4. It missed 3 tasks and raised ground-energy error from 0.0030 to 0.0444 on the fourth. That count is proved.

Why the agent left the default is only *suggested*. Two explanations fit the exact same 4 tasks:
1. *Prompt dilution:* Adding 4,220 characters of text disrupted a simple winning default. This is also suggested by Run 1 Family 2, where both Heureka prose and placebo prose shifted the agent away from `keep 8` to `keep 7`, slightly raising errors on 3 tasks.
2. *Caution shift:* Warnings against local methods and small-case mirages scared the agent into heavier global truncations (`electric_x keep 3`, picked 7 of 8 times by the limits arm vs 4 of 8 by baseline) or a magnetic-labeled local method (`sp_branch magnetic` on seed 12003).

The logs do not record the agent's reasoning. On seed 12029, the agent left the local method even though the task was electric and LIMIT 2 scoped its warning to magnetic tasks. Because the logs lack rationales and Run 4 had no placebo arm, we cannot prove whether dilution or caution caused the shift.

**The agent lacked room to inspect and self-correct.**
*Status: PROVES the structural limits. SUGGESTS that fixing them would help.*
Run 1 allowed only one call per task, leaving almost no room for multi-step guidance. Run 2 allowed two calls, but the inspection step only showed a single plaquette. All 4 card failures were small-case mirages that a single plaquette could not expose. Those limits are proved facts. Whether larger probes or more calls would make Heureka beat the baseline is only suggested, because that setup was never run.

**Procedure overload did NOT cause the losses.**
*Status: PROVES.*
The material did not confuse the agent's formatting. Material arms produced 0 invalid proposals across every run (0 of 18 in limits, 0 of 18 in gap, 0 of 12 in card, 0 of 35 in the full run). Only unstructured placebo prose in Run 2 caused invalid outputs (6 of 12). The failures were bad method choices, not broken formats.

---

### 2. WHAT THE EVIDENCE CANNOT TELL US

**Whether Heureka helps when the baseline actually fails.**
The baseline solved 100 percent of completed tasks in Run 1, Run 3, and Run 4. The only discriminating family in Run 1 (Family 3) lost 17 of 18 runs to a credit cap. Run 2 had 4 baseline misses, but it tested only one compressed 6-field card, not the full library.

**Whether Heureka works in an action space that supports its methods.**
Every run forced the agent through a narrow four-part menu. We do not know how the skills perform when flows, uniform estimates, and limits are legal moves.

**Why the limits arm shifted its choices in Run 4.**
The runner logged choices, not rationales. Run 4 also had no placebo control. We cannot separate general prose noise (dilution) from specific fear of local methods (caution shift).

**Whether any major piece of the Heureka architecture has value.**
Seven of the nine core assumptions remain completely untested: discovery history (A1), cross-domain transfer (A3), the failure library (A4), sequence tables (A5), hub routing (A6), broader coverage (A7), and the foundation check (A9). None of them had a clean, isolated, scored test.

**Whether a real multi-step check loop would save the system.**
No clean run combined Heureka guidance with an intermediate check large enough to catch a bad draft. We do not know if presenting limits as post-choice checks would turn losses into wins.

**Whether these results hold outside one tiny problem.**
Every test used Z2 gauge theory on a 2x2 lattice. The main clean failure finding rests on just 4 divergent tasks in one run with Muse subagents.

---

### 3. DESIGN ERRORS IN THE ORIGINAL SYSTEM

**Writing high-level prose for a low-level menu.**
The builders wrote guidance about abstract physics moves without checking whether the runner could execute them.
*Exposed by:* Run 1 Limit 4 (the format could not express flows, uniform estimates, or limits) and the three-way ceiling tie in Run 1 Family 1.

**Delivering warnings as pre-choice reading instead of post-choice gates.**
The system dumped 4,220 characters of limits and warnings into the prompt before the agent chose a method. It relied on prose to make the agent both avoid traps and pick a named remedy.
*Exposed by:* Run 4. The agent ignored the named remedy (`magnetic_z`, 0 of 8 picks) but still got spooked off a working default on 4 of 4 tasks, losing 3.

**Running benchmarks without checking baseline difficulty or menu leaks.**
The test suite included the exact solution on the menu and used tasks where a generic prompt already scored 100 percent.
*Exposed by:* Run 1 Family 1 (all 24 runs picked exact diagonalization for 0.000 error), Run 1 Family 2 (100 percent solved), and Run 4 (baseline 18 of 18, making gains impossible).

**Weak experimental controls and missing observability.**
The system relied on an honor-system no-tools rule, skipped rationale logging, allowed blank prerequisite fields, and ran its hardest family last without protecting the budget.
*Exposed by:* Run 3 (all proposers broke the no-tools rule and solved tasks directly), the Run 4 error analysis (steering had to be guessed as indirect or speculative with no rationales logged), Run 1 Limit 5 (3 of 5 skill files listed no prerequisites, making the foundation check empty), and Run 1 Family 3 (cut off by a credit cap).

**Using a toy inspection probe that could not catch the main bug.**
Run 2 gave the agent a single-plaquette check to catch errors before committing. That probe was too small to reveal finite-size mirages.
*Exposed by:* Run 2, where all 4 card failures were small-case mirages that passed the single-plaquette check undetected.

**Building a giant library before validating a single skill.**
The team built an 87-discovery ledger, skill files, sequence tables, a hub, a failure library, a gap ledger, and a limits ledger before proving that one skill beats a generic prompt.
*Exposed by:* The Assumptions Register (7 of 9 assumptions untested, 2 unsupported, 24 of 87 discoveries fitting multiple groups) and the total score of 0 wins across four runs.

---

### 4. THE DEEPEST CAUSE

**The root design error:** Treating agent guidance as a **prose reading problem** instead of an **action and control problem**.

Every other error flows from this one belief. The builders assumed that if you explain historical discoveries and limits clearly in text before an agent acts, the agent will translate that text into better decisions. Because of that belief, they built a massive text library instead of wiring new moves into the runner's action menu. They named remedies in paragraphs instead of binding them to executable triggers. They handed out warnings before the agent committed instead of locking switches behind real falsification checks. When guidance is only pre-choice text inside a fixed menu, domain wisdom acts like extra noise. It is easy for extra text to knock an agent off a simple working default, and hard for it to steer the agent to a specific better method.

**What observation would have revealed this earliest:**
Comparing the verbs in the skill files against the fields in the runner's proposal schema before making a single model call.

If you put the skills' moves (flows, uniform estimates, limits) next to the runner's legal inputs (basis, truncation integer, local method, fitting forms), the break is visible on paper at zero cost. The guidance could not map onto the controls. Once runs began, the earliest live proof was Run 1 Family 2, where Heureka prose and placebo prose produced the exact same choice (`keep 7`) and the exact same errors. That single match showed the agent was reacting to extra text, not executing physics guidance.
