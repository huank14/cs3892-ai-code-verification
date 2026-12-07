# HumanEval/120 input domain (`maximum`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(arr, k)`).

## Legal inputs

`arr`: a list of 1 to 1000 integers, each in `[-1000, 1000]`, repeats allowed; `k`: an integer with `0 <= k <= len(arr)`.

Expected result: The `k` largest values of `arr` (with multiplicity) in ascending order; `[]` for `k == 0`.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Empty array | `maximum([], 0)` |
| Values outside [-1000, 1000] | `[1001]` |
| k outside 0..len(arr) | `k = -1`, `k = len(arr) + 1` |
| Non-integers or booleans | `[1.5]`, `k = True` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The Note gives the legal ranges: length 1 to 1000, values in [-1000, 1000], `0 <= k <= len(arr)`.
2. `k = 0` is legal and gives `[]` (official test with `k = 0`); the text's "positive integer k" is overridden by the Note and the test.
3. Repeated values count separately (`[4, -4, 4], 2 -> [4, 4]`).
4. Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: 1 <= len(arr) <= 1000 and all(_spec_int(x) and -1000 <= x <= 1000 for x in arr) and _spec_int(k) and 0 <= k <= len(arr)
```

Use it with `_spec_int` copied from `input_domain.py`. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(arr) <= 4
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 11 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
