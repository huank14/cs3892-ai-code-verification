# HumanEval/27 input domain (`flip_case`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(string)`).

## Legal inputs

`string`: any ASCII string, including the empty string, digits, spaces and punctuation.

Expected result: `string` with every ASCII lower-case letter made upper-case and every upper-case letter made lower-case; other characters unchanged.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Non-ASCII characters | `"ß"`, `"ǅ"` |
| Non-string input | `None` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty string is legal (official test `"" -> ""`).
2. Non-letters are unchanged (official test `"Hello!" -> "hELLO!"`).
3. ASCII only: flipping case is not defined by the task for characters whose case mapping changes length or has no inverse (e.g. `"ß"`, title-case `"ǅ"`). All official inputs are ASCII.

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

- All 3 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
