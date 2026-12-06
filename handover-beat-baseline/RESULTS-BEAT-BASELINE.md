# Target not met: dead end, the run was blocked by infrastructure before any scored call

## Result

- Ruling: dead end. The predicate was never tested.
- The bar stands unchanged: Heureka solves at least 3 more tasks than baseline out of 18 fresh tasks.
- No scored set ran. No pass is claimed. No fail on the bar is claimed.
- Cause: the OpenRouter key has insufficient credits. Every probe returned HTTP 402.

## Evidence

- The beat-placebo run finished partial in this session's wait window.
- Its result entered evidence.md, which completes Unit 0.
- Placebo result, from RESULTS-PLACEBO.md: 14 of 54 runs recorded, all spectral, then credits ran out.
- Placebo completed-run counts: baseline 5 of 5, placebo 3 of 4, Heureka 3 of 4.
- Every solved run in that run chose the identical form pair in every arm.
- The token probe faced the known risk before any scored spend.
- Probe prompt: one real set A task prompt, baseline spectral draft, seeds 7000 to 7004.
- Probe at max-tokens 24000: HTTP 402, insufficient credits.
- One re-ask at max-tokens 32000, counted: HTTP 402, insufficient credits.
- A spaced credit check at 18:10 UTC returned the same 402.
- A final probe attempt at 18:23 UTC returned the same 402 at both token settings.
- Max-tokens 24000 is an operational setting, not part of the predicate.
- The setting comes from the placebo run's finding: Neon returns empty content at 4000, 8000, and 12000 on these prompts, and content at 24000.
- The 200-call cap from Stage 2 was never near binding.

## Units

- Unit 0, evidence intake: done. The placebo result sits in evidence.md.
- Unit 1, inspect repair: done in the first session. Runner v2 tests two sizes.
- Unit 2, magnetic guidance repair: done in the first session. Material v2 names all 10 pilot obstruction task ids.
- Unit 3, first scored run: not run. Credits blocked every probe.
- Unit 4, fix attempts: not entered. Fix attempts follow a scored fail, and no scored fail exists.
- Unit 5, final ruling: this file. The ruling is a dead end, not a verdict on the bar.

## Kit

- Heureka experiment harness, draft, ~/workspace/heureka/engine/
- This run was its proof run. The proof did not complete, so the harness stays draft.

## Gaps

- Gap 1: OpenRouter credits are exhausted on the shared key. Owner: Richardson, top up the key. Next step: resume with the commands in run-summary.txt.
- Gap 2: set A has never been scored. It stays fresh and usable, because no proposer ever saw it in a scored call. The probe prompt carried only the draft call for 5 spectral tasks, and it never received a reply.
- Gap 3: the predicate still has no scored evidence under the two-size inspect repair. The one-card tie remains the latest scored word on the bar.

## Verified artifacts

- evidence.md: complete, with the placebo result appended.
- heureka-material-v2.md: the Heureka arm material, unchanged in this session.
- runner_v2.py: two-size inspect runner, max-tokens now 24000, bad-case gate passed in the first session.
- recount.py: the independent recount script, ready, never run on a scored log because no scored log exists.
- fix_scans.txt: fresh sets B to F, scanned and unused.
- probe_setA.py: the probe script that produced the 402 record.

## Cost and envelope

- Calls spent: 6 of 200.
- Every spent call was an infrastructure probe. Zero scored calls. Zero proposer results.
- Money: no figure is stated, because the helper reports no per-call price. The binding fact is the 402 itself.
- No file outside this folder was written in this session, except the evidence.md and run-summary.txt updates inside it.
- No push, no send, no deploy happened.

## Next step

- Top up the OpenRouter key, then resume in a new session with the commands recorded in run-summary.txt: probe first, then Unit 3 set A, then recount.py, then Unit 4 only on a scored fail.
- Set A seeds stay as designed: spectral 7000 to 7009, estimation 8003, 8014, 8028, 8038, 8000, 8002, 8030, 8043.
- The bar does not move on resume. A resumed run re-tests the same predicate.
