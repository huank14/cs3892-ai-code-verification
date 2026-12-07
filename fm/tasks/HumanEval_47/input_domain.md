# HumanEval/47 input domain (`median`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(l)`).

## Legal inputs

`l`: a **non-empty** list of integers.

Expected result: For odd length, the middle value of `sorted(l)`; for even length, the mean of the two middle values as a float (`/ 2.0`).

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Empty list | `median([])` |
| Non-integer or mixed-type elements | `[1.5, 2]`, `["a"]` |
| Booleans (not integers for this task) | `[True, 1]` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty list is illegal: the median of no elements is undefined and the canonical solution raises `IndexError`.
2. Even lengths return the mean of the two middle values as a float (official test `[6, 5] -> 5.5`).
3. Integers only: every example is an integer list, which keeps the even-length average exact. Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: len(l) > 0 and all(_spec_int(x) for x in l)
```

Use it with `_spec_int` copied from `input_domain.py`. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(l) <= 4
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 5 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
