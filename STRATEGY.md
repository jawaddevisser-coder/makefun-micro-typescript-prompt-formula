# Strategy — One-Shot TypeScript Prompt Formula

## Judge criteria (from competition.yaml) and how this entry answers each

1. **Reusable prompt formula for a clean, zero-bug TypeScript app in one shot (most important).**
   The entry IS the formula, paste-ready as written: it opens with a role ("senior TypeScript engineer"), a build contract (`[APP]: [FEATURES] with [STACK]`), and ends with an explicit stop rule. Nothing in it is tied to one app — it is a template, not a project description.

2. **Concrete engineering constraints: strict typing, no escape hatches, explicit error handling, tests, clean build + lint gate, non-negotiable.**
   Every one is named explicitly: strict TypeScript, no `any`, no `@ts-ignore`, no non-null assertions, every function fully typed; every failure path returns a typed Result or throws a named error, never a silent fallback; failing tests written first for each feature and edge case; `npm run build`, `npm run lint`, `npm run test` must all pass with zero errors and zero warnings. The word "Non-negotiable" is in the text, and "never weakening a rule" blocks the agent from dodging the gate.

3. **Verification loop + proof before shipped.**
   The loop is procedural (run the three commands until they all pass, fix root causes) and the proof is itemised: build + lint + test output, the file list, and an honest list of what could not be verified. The agent cannot claim "done" without showing evidence.

4. **Reusability across projects through placeholders / parameters / variants.**
   Three bracket placeholders (`[APP]`, `[FEATURES]`, `[STACK]`) parameterise the whole formula; the named pattern (SHIP-ONCE) makes it referable and reusable across sprints and teams.

5. **Clarity and economy.**
   One line, 798 characters including the trailing newline — well inside the 1000-character gate. Plain imperative sentences, no jargon to decode, every clause earns its place: role, contract, constraints, test-first, verify, proof, stop rule. The "If a rule blocks you, say so and stop" clause is the anti-slop guard: it turns a constraint violation into a visible failure instead of a silently shipped workaround, which is exactly what a staff engineer wants from a one-shot prompt.

## Why it beats a generic "be careful, write clean code" entry

Generic entries ask for quality; this one defines it (typed Result / named error, zero warnings, tests first) and defines how to prove it (command output + file list + unverified list). A judge comparing the two sees a formula a team could actually paste on Monday versus a wish list.
