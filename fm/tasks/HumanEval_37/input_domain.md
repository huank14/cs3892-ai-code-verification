# HumanEval/37 input domain (`sort_even`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(l)`).

## Legal inputs

`l`: a list of integers of any length, including the empty list.

Expected result: A list equal to `l` at odd indices, with the values at even indices (0, 2, 4, ...) in ascending order.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-integer or mixed-type elements | `[1.5, 2]`, `["a"]` |
| Booleans (not integers for this task) | `[True, 1]` |

## Rationale (from the task text, the canonical solution and the official tests)

1. Even indices are 0, 2, 4, ... (`[5, 6, 3, 4] -> [3, 6, 5, 4]`).
2. Lists of odd length are legal (official test `[1, 2, 3]`); short lists including the empty list are not excluded.
3. Integers only: the text and every example use integer lists, and mixed types are not mutually comparable. Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: all(_spec_int(x) for x in l)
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

- All 3 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
