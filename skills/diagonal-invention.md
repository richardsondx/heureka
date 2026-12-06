# Diagonal Invention

- id: diagonal-invention
- name: Diagonal Invention
- power: Unlocks escapes. When a system claims to cover everything, this move builds the one object the system cannot cover, by making the object disagree with the nth entry of the system at the nth place.

## Source breakthroughs
- Cantor, 1891: given any proposed list of real numbers, build a real that differs from the nth listed real in its nth digit. The list is never complete. Infinity has sizes.
- Godel, 1931: built a statement in arithmetic that says, in effect, "this statement is not provable in this system." A formal system strong enough to contain it cannot settle it, and cannot be both complete and consistent.
- Turing, 1936: assumed a machine that decides whether any program halts, then built a program that halts exactly when the decider says it does not. No such decider exists.

## Stuck-state it resolves
- A claim says a list, system, method, or machine handles all cases.
- A field believes its framework is closed and complete, and the belief itself is the obstacle.
- You need not just a counterexample but a machine for producing counterexamples against any proposed complete system.

## Trigger signs
- The words "all," "every," "complete," or "decide" applied to an infinite collection.
- The system can describe its own entries: statements about statements, programs as data, lists of lists.
- Entries can be numbered, and each entry has parts that can be addressed by position.

## Generative moves
1. Accept the completeness claim fully, on purpose. Write the proposed list or system as entry 1, entry 2, entry 3, and so on.
2. Arrange the entries in a grid so entry n and position n line up.
3. Define the new object position by position: at position n, do something different from what entry n does at position n. State the difference rule once, for all n.
4. Check the new object lives in the collection the system claimed to cover. If it falls outside, the construction failed, and the fix is a better difference rule, not a louder claim.
5. Follow the collision: the object must be some entry, say entry k, and by construction it differs from entry k at position k. Sit with that collision and state exactly what it kills: this list, every list, this decider, every decider.
6. Look for the second use: the same construction often limits every system of a kind, not just the one on the table. State the general form.

## Questions the agent must ask itself
- What would an object that escapes this system have to do, entry by entry?
- Can the system talk about its own entries? If yes, self-reference is available and powerful.
- Is my difference rule guaranteed to produce a genuinely different object, or only a different description of the same object?
- What is the strongest completeness claim my construction actually defeats?

## Invention step
Create the escaping object itself, defined by an explicit rule that runs against the whole list at once. The object did not exist before the move. It is not found in the system. It is manufactured from the system's own entries, turned against it.

## Worked discovery story
Cantor wanted to compare the size of the natural numbers with the size of the real numbers between 0 and 1. Suppose, he said, the reals could be listed completely, r1, r2, r3, each written as a decimal. Build a new decimal whose nth digit is chosen different from the nth digit of rn: say 5 unless that digit is already 5, in which case 6. The new number is a real between 0 and 1. It cannot be r1, because it differs in digit 1. It cannot be r2, digit 2. For every n it escapes rn. So the assumed complete list is incomplete, and since the list was arbitrary, no list works. The reals are strictly more numerous than the naturals. One invented number redrew the map of infinity, and the same invention, reworked, later limited logic itself through Godel and computation through Turing.

## Output type
A new object that escapes a claimed-complete system, and with it a limit result: what no such system can do. Output type: new object.

## Next skills
- vary-a-sacred-assumption: completeness beliefs are sacred assumptions, and this move is how some of them fall.
- invent-a-new-object: the escaping object often deserves a definition and a life of its own.
- contradiction-as-exploration: the outer shape of this move is a contradiction, explored from inside in that skill.

## Historical instances

Every discovery in `DISCOVERIES.md` where this skill appears, primary or supporting. 5 instances. The full entry for each, with its whole sequence, is in `DISCOVERIES.md`.

- **Diagonal argument, reals uncountable** (Cantor, 1891), primary: built a real whose digits differ from every listed real in turn.
- **Russell's paradox breaks naive set theory** (Russell, 1901), primary: built the set of all sets not containing themselves, the object the system cannot classify.
- **Incompleteness theorems** (Godel, 1931), primary: built a statement that says of itself that it is unprovable.
- **Godel numbering, programs as numbers** (Godel, 1931), supporting: the encoding lets a statement refer to itself, the diagonal step.
- **Computability and the halting problem** (Turing and Church, 1936), primary: built the machine that defeats any decider for halting.

## Pattern across instances
Every instance accepts a completeness claim at face value, lines the claimed-complete system up in a grid, and manufactures one object that disagrees with entry n at position n for every n. The invariant core: the escaping object is built from the system's own entries, so the system supplies the materials of its own limit. Surface form changes by domain: digits for Cantor, provability for Godel, halting behavior for Turing. The strength grows with self-reference: the more the system can say about itself, the more powerful the escaping object becomes.

## Common ways the move goes flat
- Producing an object that differs in description but equals a listed entry in fact, the decimal expansion trap: 0.4999 repeating equals 0.5000.
- Diagonalizing against a finite sample and claiming the infinite system is defeated.
- Using the word "diagonal" for any list argument without the nth entry, nth position construction.
