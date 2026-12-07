# HumanEval/16 input domain (`count_distinct_characters`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(string)`).

## Legal inputs

`string`: any ASCII string, including the empty string, spaces, digits and punctuation.

Expected result: The number of distinct characters after mapping upper-case letters to lower case.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-ASCII characters | `"ß"`, `"İ"` |
| Non-string input | `None` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty string is legal (official test `"" -> 0`).
2. Every character counts, including spaces: the official test `"Jerry jERRY JeRRRY" -> 5` counts the space.
3. ASCII only: "regardless of case" is not defined by the task for characters whose case mapping changes length or is language-dependent (e.g. `"ß"`, `"İ"`); the canonical solution's `lower()` behaviour there is incidental. All official inputs are ASCII.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: _spec_ascii(string)
```

Use it with `_spec_ascii` copied from `input_domain.py`. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(string) <= 4
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 5 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
