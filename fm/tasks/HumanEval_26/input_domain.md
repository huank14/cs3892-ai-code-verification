# HumanEval/26 input domain (`remove_duplicates`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(numbers)`).

## Legal inputs

`numbers`: a list of integers of any length, including the empty list.

Expected result: The elements that occur exactly once in `numbers`, in input order; every copy of a repeated value is removed.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-integer or mixed-type elements | `[1.5, 2]`, `["a"]` |
| Booleans (not integers for this task) | `[True, 1]` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty list is legal (official test `[] -> []`).
2. "Remove all elements that occur more than once" removes every copy, not just the extra ones (`[1, 2, 3, 2, 4] -> [1, 3, 4]`).
3. Order is kept ("Keep order of elements left the same as in the input").
4. Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: all(_spec_int(x) for x in numbers)
```

Use it with `_spec_int` copied from `input_domain.py`. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(numbers) <= 4
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 3 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
