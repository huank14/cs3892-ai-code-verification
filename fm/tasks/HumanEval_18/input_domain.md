# HumanEval/18 input domain (`how_many_times`)

Owner: Zoey (C). Decided 6 December 2026. Applies to the human reference contract,
mutant witnesses, and the interpretation of every contract verdict on this task.
Executable form: `input_domain.py` (`in_domain(string, substring)`).

## Legal inputs

`string`: any string, including the empty string; `substring`: any **non-empty** string, possibly longer than `string`.

Expected result: The number of positions `i` with `string[i:i+len(substring)] == substring`, overlapping occurrences included.

## Illegal inputs (outside the precondition; no behaviour required)

| Input kind | Example |
|---|---|
| Empty substring | `how_many_times("abc", "")` |
| Non-string arguments | `None`, `1` |

## Rationale (from the task text, the canonical solution and the official tests)

1. The empty `string` is legal (official test `"", "x" -> 0`).
2. Overlapping occurrences count ("Count overlaping cases"; `"aaaa", "aa" -> 3`).
3. The empty substring is illegal: "how many times a given substring can be found" has no meaning for the empty string, and the canonical answer `len(string) + 1` is an artefact of the loop bounds. No official input uses it.
4. A substring longer than the string is legal; the answer is 0.

## Suggested precondition (for the human contract; D may rewrite)

```
pre: len(substring) > 0
```

Use it. Declare precise parameter types (e.g. `List[int]`)
so that CrossHair generates inputs of the right type (`--contract-signature`).

## Analysis bound B_T

```
len(string) <= 4 and len(substring) <= 2
```

Inserted as the first `pre:` in bounded and combined runs; a proof then holds only within it.

## Disclosure

Written after the final V2 AI responses were generated and before any contract was run on
this task. The AI contracts for this task were not read while writing this domain or the mutants.

## Consistency checks (6 December 2026)

- All 4 official-test inputs are legal.
- All six mutant witnesses in `mutants/manifest.json` are legal; all lie within B_T.
