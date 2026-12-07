# HumanEval/87 input domain (`get_row`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(lst, x)`).

## Legal inputs

`lst`: a list of rows, each a list of integers; rows may have different lengths, including empty rows, and `lst` may be empty. `x`: any integer.

Expected result: The coordinates `(row, column)` of every occurrence of `x`, as tuples, sorted by row ascending and, within a row, by column descending.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Rows that are not lists | `[1, 2]`, `["ab"]` |
| Non-integer values or target | `[[1.0]]`, `x = "1"` |
| Booleans | `[[True]]`, `x = True` |

## Rationale (from the task text, the canonical solution and the official tests)

1. Ragged rows, empty rows and an empty `lst` are legal (`get_row([[], [1], [1, 2, 3]], 3)`, `get_row([], 1)`).
2. Within a row, columns are sorted in descending order ("sort coordinates of the row by columns in descending order").
3. Integers only: the text says "find integers x". Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: all(all(_spec_int(v) for v in r) for r in lst) and _spec_int(x)
```

Use it with `_spec_int` copied from `input_domain.py`. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(lst) <= 2 and all(len(r) <= 3 for r in lst)
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 6 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
