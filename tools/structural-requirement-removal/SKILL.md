---
name: structural-requirement-removal
description: Work backward from a proof target and replace one named requirement with a strictly weaker sufficient condition using exact structure. Keep the requirement when the proposed implication fails.
---

# Structural Requirement Removal

1. State the target, fixed quantifiers and current proof route. Name one costly requirement the route uses, and distinguish what the target itself requires from what this route requires.
2. Work backward from the exact use of that requirement. Ask what the final inference reads from it: a sign, rate, norm, support, invariant, density or identity. Suggest the weakest usable substitute the given structure supports.
3. Show two implications: the old requirement gives the new one under the documented assumptions, and the new one still gives the needed consequence. Show how the new condition weakens the requirement (or reduces the work); if it only renames an equivalent target, say so. Preserve limit order, quantifiers and law.
4. Try to break the replacement by dropping the structure that makes it work. Keep a refusal example where removing a similar-looking requirement is invalid. Do not accept a simpler condition whose hidden premise is the original problem.
5. Record the replacement, the proved implication, the remaining unproved inputs and the next action. If no sound weakening is found, report **not removed**.

This is an opt-in proof move, not a guarantee that every proof route has removable assumptions.
