# Final presentation · Jiahao's opening and AI section

Group E presents Tuesday, December 8, 2026. The team has 12 minutes including the demo, followed by 4 minutes for questions and 1 minute for transition. Budget about 1:50–2:00 for Jiahao. Bring a short video of the same verifier example as a backup.

## Slide 1 · Verifying AI-Generated Code (0:20)

**On slide:** Verifying AI-Generated Code · Group E · Topic 7 · Dec 8, 2026. Jiahao Zhang · Bingsong Liu · Zoey Tang · Keyu Huang. `github.com/huank14/cs3892-ai-code-verification` · Commit to grade: `ADD INTEGRATED FINAL SHA`. Suggested subtitle: *Can a model write a contract that catches incorrect Python code?*

**Notes:** “Hi everyone, we're Group E. A model can write Python that passes its tests. We asked whether the same model can also write a rule that catches incorrect implementations. We compare those rules with human-reviewed contracts, then use CrossHair to look for counterexamples.”

## Slide 2 · Same V2 prompt, two model configurations (0:40)

**On slide:** Task statement → V2 prompt → Python function + `pre:` / `post:`. `30 tasks × 2 configurations × 3 attempts = 180 outputs`. Qwen3.8-27B-FP8, thinking off. DeepSeek-V4.1-Flash, low reasoning. V2 requires each complete condition on its own line. Show two rows with Qwen / DeepSeek columns. **Official tests passed** 89/90 · 90/90. **Contract parseable** 67/90 · 90/90. Footnote: counts are out of all attempts. One Qwen output defined the target twice and could not enter the test harness.

**Definitions on slide:** For contract `c = (P, Q)`, `P(x)` selects inputs, and `Q(x, r)` specifies the allowed return `r`. Test pass means `∀x ∈ S, the official checks on f(x) pass`, where `S` is the finite official test set. Parseable means CrossHair's PEP 316 parser can compile the conditions and there is at least one explicit postcondition.

**Notes:** “Each model received only the task statement and the same V2 formatting instructions. We requested three independent responses per task and kept the failures. Each response gives us a function and a contract: the precondition says when the contract applies, and the postcondition says what the result must satisfy. Almost every attempt passed the official code tests. The gap was larger for contracts. We could parse sixty-seven from Qwen and all ninety from DeepSeek. Here’s what one of the readable contracts missed.”

## Slide 3 · One group, one depth that the contract misses (0:50)

**On slide:** HumanEval/6. Input `s = "()"` → correct result `[1]`; the mutant returns `[0]`. Generated V2 checks `r` is a list of nonnegative integers and one entry per group for this input. It accepts both outputs. Human reference checks `r = [depth(g) for each group g]`, where `depth(g) = maxₖ (# '(' in g[:k] − # ')' in g[:k])`, `0 ≤ k ≤ len(g)`. Label the output comparison as a concrete check on one input. Source: final Qwen V2 sample 2 on the retained development task HumanEval/6. Its implementation passed the official tests and returned `[1]` on `"()"`. The finite probe recorded that its contract also accepts `[0]`.

**Notes:** “Take the shortest balanced group, an opening and a closing parenthesis. At its deepest point, one parenthesis is open, so the correct result is a list containing one. This mutant looks at the depth after both characters have been read, so it returns a list containing zero. The Qwen contract allows both: each result has one nonnegative integer. The human contract checks the maximum depth along the way, so it rejects zero. Bingsong, can you show how the verifier finds that same kind of input?”

**Demo handoff for Bingsong:** Run from `fm/` using `python -m pipeline.demo --task HumanEval/6 --contract human --impl mutant_m1 --bounded`. The stored pilot matrix found `s='()'`, mutant `[0]`, reference `[1]`, with a replayed in-domain `REJECTED` verdict. The live solver may find another legal counterexample to the same mutant. The demo command and fallback recording need a rehearsal on the presentation machine. Zoey follows the demo with aggregate results. Use the final matrix for all reported mutation and determinacy statistics.
