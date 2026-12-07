# HumanEval/54 input domain (`same_chars`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(s0, s1)`).

## Legal inputs

`s0`, `s1`: any strings, including empty strings.

Expected result: `True` if and only if `s0` and `s1` contain exactly the same set of characters (multiplicity ignored, case-sensitive).

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-string arguments | `None`, `["a"]` |

## Rationale (from the task text, the canonical solution and the official tests)

1. Multiplicity is ignored (`"abcd", "dddddddabc" -> True`).
2. The relation is symmetric: an extra character on either side gives `False` (official tests in both directions).
3. Comparison is case-sensitive: the text says "the same characters" and the canonical solution compares characters exactly.
4. Empty strings are not excluded; two empty strings have the same (empty) set of characters.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: isinstance(s0, str) and isinstance(s1, str)
```

Use it. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(s0) <= 3 and len(s1) <= 3
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 7 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
