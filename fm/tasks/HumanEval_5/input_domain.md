# HumanEval/5 input domain (`intersperse`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(numbers, delimeter)`).

## Legal inputs

`numbers`: a list of integers of any length, including the empty list; `delimeter`: any integer, which may also occur in `numbers`.

Expected result: `[]` for the empty list; otherwise `numbers` with `delimeter` inserted between every two consecutive elements (length `2*len(numbers) - 1`).

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-integer or mixed-type elements | `[1.5, 2]`, `["a"]` |
| Booleans (not integers for this task) | `[True, 1]` |
| Non-integer delimiter | `intersperse([1, 2], "x")` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty list is legal (official test `[], 7`).
2. The delimiter may equal list elements (official test `[2, 2, 2], 2`).
3. Integers only: the signature is `List[int]` and `int`. Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: all(_spec_int(x) for x in numbers) and _spec_int(delimeter)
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
