# HumanEval/51 input domain (`remove_vowels`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(text)`).

## Legal inputs

`text`: any ASCII string, including the empty string, newlines and other whitespace.

Expected result: `text` with every `a, e, i, o, u` and `A, E, I, O, U` removed; all other characters (including `y`) kept in order.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-ASCII characters | `"à"`, `"é"` |
| Non-string input | `None` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty string is legal (official test `"" -> ""`).
2. Vowels are the five letters a, e, i, o, u in either case (`"aaBAA" -> "B"`); `y` is not a vowel (`"ybcd" -> "ybcd"`).
3. Whitespace and newlines are kept (`"abcdef\nghijklm" -> "bcdf\nghjklm"`).
4. ASCII only: whether accented letters such as `"à"` are vowels is not specified by the task. All official inputs are ASCII.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: _spec_ascii(text)
```

Use it with `_spec_ascii` copied from `input_domain.py`. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(text) <= 4
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 7 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
