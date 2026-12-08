# HumanEval/7 input domain (`filter_by_substring`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(strings, substring)`).

## Legal inputs

`strings`: a list of strings of any length (empty list, empty strings and repeats allowed); `substring`: any string, including the empty string.

Expected result: The elements of `strings` that contain `substring` (Python `in`), in input order, with repeats kept. The empty substring is contained in every string.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-string elements | `[1, "a"]` |
| Non-string pattern | `None`, `1` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty list is legal (official test `[], "john"`).
2. Repeated strings are kept (official test output `["xxx", "xxxAAA", "xxx"]`).
3. Matching is case-sensitive: the text says "contain", not "contain ignoring case", and the canonical solution uses Python's case-sensitive `in`. The official tests contain no mixed-case match (`"xxxAAA"` is kept for `"xxx"` because it contains `"xxx"`).
4. The empty substring is not excluded by the text and has a clear meaning (every string contains it).

## Suggested precondition (for the human contract; D may rewrite)

```
pre: all(isinstance(s, str) for s in strings) and isinstance(substring, str)
```

Use it. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(substring) <= 2
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 4 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
