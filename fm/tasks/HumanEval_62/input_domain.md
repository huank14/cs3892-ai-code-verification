# HumanEval/62 input domain (`derivative`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(xs)`).

## Legal inputs

`xs`: a list of integer coefficients of any length, including the empty list (the zero polynomial) and zero coefficients.

Expected result: `[1*xs[1], 2*xs[2], ..., (n-1)*xs[n-1]]`; `[]` for lists of length 0 or 1.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-integer or mixed-type elements | `[1.5, 2]`, `["a"]` |
| Booleans (not integers for this task) | `[True, 1]` |

## Rationale (from the task text, the canonical solution and the official tests)

1. A constant polynomial has derivative `[]` (official test `[1] -> []`); the empty list is not excluded and gives `[]` as well.
2. Trailing zero coefficients are kept in the output (official test `[3, 2, 1, 0, 4] -> [2, 2, 0, 16]`).
3. Integer coefficients only: every example uses integers, which keeps the result exact. Booleans are excluded, as for HumanEval/8 and /40.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: all(_spec_int(x) for x in xs)
```

Use it with `_spec_int` copied from `input_domain.py`. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(xs) <= 4
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 5 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
