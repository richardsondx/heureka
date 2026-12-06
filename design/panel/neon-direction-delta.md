# Delta: Neon's completed final direction vs DIRECTION.md

Source: `panel/neon-final-direction-complete.md` (Neon's continuation of `panel/neon-final-direction.md`, written 2026-12-04 after OpenRouter credits were restored). Compared against `DIRECTION.md` as it stands. DIRECTION.md was not edited.

## Verdict in one line

The completed direction confirms DIRECTION.md's core: archive and experiment split, four cards, five arms, one sealed pilot, no claims before evidence. Every difference is at the level of test specification and operational detail. Two differences change the pre-registered pass bar and should get Richardson's explicit sign-off before the pilot is registered. None requires re-deciding the direction itself.

## Differences that should change DIRECTION.md

1. **Breadth gate is loosened and given a loss cap.** DIRECTION.md requires E to beat C in at least 8 of 12 families, with no limit on losses. Neon requires at least 7 of 12 wins against C and at most 2 losses. This fixes the contradiction Neon raised in its Part 1 review (point 5): blind-authored families can fall outside the four cards and tie, which can make 8 wins mathematically unreachable. Adopt Neon's version.

2. **Easy tasks move out of the primary pool.** DIRECTION.md folds tasks where direct work suffices into the same 12 families. Neon puts them in a separate safety panel: 2 families, 4 tasks, 40 runs, outside the primary denominator. Total pilot size becomes 280 runs, not 240.

3. **Two new pass gates.** Neon adds Gate 2, an absolute solve floor: E's family-balanced score must reach at least 0.35, so the runtime cannot pass by beating weak arms on a pool nobody solves. And Gate 4, easy-task non-regression: on the safety panel, E must score no more than 10 points below Arm A. DIRECTION.md has neither gate.

4. **Statistical treatment is now specified.** DIRECTION.md says only "family-level scoring, not a task-level sign test". Neon specifies exact paired permutation p-values over all 4,096 sign flips of the 12 family differences, plus a family-level bootstrap 95 percent interval, plus a written power warning: passing the gates is a material-effect funding decision, not proof at p under 0.05, and must never be cited as such unless the permutation test itself clears it.

5. **The chooser is fully specified.** DIRECTION.md says "a pinned chooser" and mentions a post-hoc diagnostic. Neon pins it: same model as the solver, temperature 0, 256 output tokens, forced choice among the four cards (no no-card exit at selection time), menu order shuffled per task and seed, a separate ChooserEvent record, identical budget deduction from Arms C, D, and E, and a blind post-hoc diagnostic that also reports the fraction of tasks whose true best fit is no card, with scores split by chooser-matched and chooser-mismatched tasks.

6. **Phase 2 stops being a placeholder.** DIRECTION.md says routing may later change on "predeclared machine-observable signals" without naming any. Neon names five concrete deterministic predicates (parameter arity, prefix collision rate, label symmetry, local Markov order, rational generating-function fit), each with a fixed output domain and a 1 second compute cap, plus the learning protocol: 25 percent random exploration on development families only, smoothed per-predicate win rates, fallback to the best fixed card below 5 families of support.

7. **Claims discipline becomes machine-enforced.** DIRECTION.md lists claims we are not making, in prose. Neon requires a claims registry file: every public claim must link to an immutable evidence record naming release, model, domain, families, budget, checker, baseline, and delta, and CI fails any change that adds a claim without that link. Neon also writes the exact claim allowed at each stage, including the "now" claim.

8. **Build order gains two steps and hard exit gates.** DIRECTION.md has three steps. Neon has five: a Step 0 quarantine and claims cleanup with a CI isolation check, and a Step 3 task-commissioning step with hard requirements (reference solution at most 1 CPU-second and 128 MB, naive baseline failing hidden tests by at least 10 times the cap, hidden inputs varying at least two structural dimensions). Neon's Step 2 also turns the ablation check into a protocol: pinned model, 3 seeds, full card vs essential-step-ablated card vs wrong card on a held-out fixture the card author never saw, plus a smoke run that prices the pilot before budgets are locked.

9. **Timeout handling is defined.** Neon adds a uniform rule DIRECTION.md lacks: if an arm's budget expires before submission, the runner auto-submits the most recent artifact that passed the public checker, or records no submission. This removes an asymmetry between Arm A's multi-draft style and the looped arms.

10. **Two new branches in the decision tree.** Neon adds: if E fails but the chooser diagnostic shows under 50 percent accuracy while chooser-matched tasks show a large E advantage, authorize at most one follow-up test fixing only the chooser, on 12 brand-new sealed families. And: if a checker defect or leakage is found, invalidate the pilot, publish the post-mortem, and permanently retire the exposed tasks. DIRECTION.md's outcome list has neither branch.

## Differences that are detail, not direction

- **Per-card abandon triggers with numbers.** Neon gives each card concrete bindings and thresholds (for example, the recurrence card is abandoned after zero exact fit up to order 6 and degree 4). DIRECTION.md names the four cards in prose only. This belongs in the card files, not in DIRECTION.md.
- **Prose parity measured, not asserted.** Neon requires the prose controls to match card token counts within 5 percent on the pinned model's tokenizer, with a blind readability check. DIRECTION.md says "matched in length". Worth adopting in the build spec.
- **Fixed derangement map.** Neon precommits the wrong-card mapping (C1 to C4, C2 to C3, C3 to C1, C4 to C2). DIRECTION.md requires a coherent wrong card but does not fix the map.
- **Science gate is stricter.** Neon's five-point Domain Admission Gate adds native-first authoring (domain cards written without reusing the enumeration cards' names or structures, overlap tested afterwards) on top of DIRECTION.md's requirements. Same direction, tighter gate.
- **Largest-risk framing is broader.** DIRECTION.md names the most likely failure as cards not beating their prose renderings. Neon names base-model ceiling and tool absorption: because fairness forces all arms to share the same tools and checker, a strong model may solve nearly everything in every arm, and the cards add nothing. Neon's framing covers DIRECTION.md's case and one more.

## What does not change

- The archive stays offline and unloaded, with no fallback to history.
- Cards are structured templates, not executable programs. Neon states this as plainly as DIRECTION.md does.
- One sealed pilot, run once, no repairs after outcomes are seen.
- Learning, invention, other sciences, and Yang-Mills all stay behind the pilot result.
- The agent writes nothing and grades nothing.
