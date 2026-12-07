# HumanEval/3 input domain (`below_zero`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(operations)`).

## Legal inputs

`operations`: a list of integers of any length, including the empty list. Positive values are deposits, negative values withdrawals, zero is allowed.

Expected result: `True` if and only if some prefix sum `operations[0] + ... + operations[i]` is negative; otherwise `False` (including for the empty list).

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-integer or mixed-type elements | `[1.5, 2]`, `["a"]` |
| Booleans (not integers for this task) | `[True, 1]` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty list is legal: the official test `[] -> False` uses it.
2. The balance starts at zero and only a balance strictly below zero counts ("falls below zero"); a balance of exactly zero is not below zero.
3. Zero operations are legal; the text puts no sign restriction on operations.
4. Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: all(_spec_int(x) for x in operations)
```

Use it with `_spec_int` copied from `input_domain.py`. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(operations) <= 4
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 6 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
