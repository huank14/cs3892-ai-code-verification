# HumanEval/68 input domain (`pluck`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(arr)`).

## Legal inputs

`arr`: a list of **non-negative** integers with at most 10000 elements, including the empty list.

Expected result: `[]` if `arr` has no even value; otherwise `[v, i]` where `v` is the smallest even value and `i` the smallest index with `arr[i] == v`.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Negative values | `[-2, 1]` |
| More than 10000 elements |  |
| Non-integer elements or booleans | `[1.0]`, `[True]` |

## Rationale (from the task text, the canonical solution and the official tests)

1. Values are non-negative ("non-negative integer nodes"; constraint `0 <= node.value`).
2. The empty list is legal although the constraints say `1 <= nodes.length`: Example 3 and the official tests use `[] -> []`, and the text says "If ... the given array is empty, return []".
3. Ties go to the smallest index (`[5, 0, 3, 0, 4, 2] -> [0, 1]`); 0 is even.
4. Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: all(_spec_int(x) and x >= 0 for x in arr)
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

- All 8 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
