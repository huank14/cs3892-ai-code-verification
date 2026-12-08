# Validation record for the 24 added reference contracts

This run covers the 24 additions to the six milestone tasks (/0, /6, /8, /12, /28 and /40). The checkout contains 30 reference contracts. Keyu has completed the semantic review of all 24 additions.
All 24 PEP 316 contracts compiled, parsed and composed with their canonical and six mutants, with and without search bounds. The audit checked signatures, helpers and expression-tree equality with the frozen input predicates. The integer predicates exclude Booleans.

## Results

The concrete audit admitted all 125 official calls and their outputs, including /33 with its oracle binding. It passed 77 additional expected outputs, excluded 90 illegal inputs and rejected 123 deliberate wrong outputs.

CrossHair returned 17 bounded canonical confirmations, seven inconclusive jobs and zero replay-confirmed rejections. All 24 unbounded phases were inconclusive. Confirmations apply within the task bound and CrossHair’s Python model.

All **144/144 supplied witnesses** distinguished their mutants on legal, in-bound inputs. CrossHair independently found **130/144 replay-confirmed discrepancies** on legal inputs where the canonical passed. The scoring protocol counts **123/144 postcondition-based kills (85.4%)** and **7/144 implementation exceptions** separately. The remaining **14/144** searches were inconclusive. [Scoring protocol](../EVALUATION_PROTOCOL.md)

## Per-task results

Concrete columns count passed checks. Witnesses were supplied. Replayed discrepancies came from symbolic search. The last column gives **postcondition kills / implementation exceptions / inconclusive**.

| ID | Function | Official | Extra legal | Illegal excluded | Wrong outputs rejected | Canonical | Witnesses | Replayed | K / E / I |
|---:|---|---:|---:|---:|---:|---|---:|---:|---|
| 3 | `below_zero` | 6 | 3 | 4 | 5 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |
| 5 | `intersperse` | 3 | 3 | 3 | 5 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 5/1/0 |
| 7 | `filter_by_substring` | 4 | 3 | 3 | 5 | `INCONCLUSIVE` | 6/6 | 6/6 | 6/0/0 |
| 9 | `rolling_max` | 4 | 3 | 4 | 4 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |
| 14 | `all_prefixes` | 3 | 2 | 2 | 4 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |
| 16 | `count_distinct_characters` | 5 | 3 | 2 | 5 | `INCONCLUSIVE` | 6/6 | 6/6 | 6/0/0 |
| 18 | `how_many_times` | 4 | 4 | 3 | 6 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |
| 26 | `remove_duplicates` | 3 | 3 | 4 | 5 | `INCONCLUSIVE` | 6/6 | 4/6 | 4/0/2 |
| 27 | `flip_case` | 3 | 3 | 2 | 4 | `INCONCLUSIVE` | 6/6 | 6/6 | 6/0/0 |
| 29 | `filter_by_prefix` | 2 | 3 | 3 | 5 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |
| 33 | `sort_third` | 7 | 2 | 4 | 5 | `INCONCLUSIVE` | 6/6 | 1/6 | 1/0/5 |
| 34 | `unique` | 1 | 2 | 4 | 4 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 5/6 | 5/0/1 |
| 37 | `sort_even` | 3 | 3 | 4 | 4 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 2/6 | 1/1/4 |
| 43 | `pairs_sum_to_zero` | 9 | 4 | 4 | 5 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |
| 47 | `median` | 5 | 5 | 5 | 8 | `INCONCLUSIVE` | 6/6 | 6/6 | 5/1/0 |
| 51 | `remove_vowels` | 7 | 3 | 2 | 4 | `INCONCLUSIVE` | 6/6 | 6/6 | 6/0/0 |
| 54 | `same_chars` | 7 | 4 | 2 | 6 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |
| 57 | `monotonic` | 8 | 5 | 4 | 7 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 5/1/0 |
| 58 | `common` | 4 | 2 | 4 | 4 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 5/6 | 5/0/1 |
| 62 | `derivative` | 5 | 3 | 4 | 5 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |
| 68 | `pluck` | 8 | 4 | 6 | 6 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 5/6 | 5/0/1 |
| 87 | `get_row` | 6 | 3 | 4 | 6 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 5/1/0 |
| 90 | `next_smallest` | 7 | 3 | 4 | 5 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 4/2/0 |
| 120 | `maximum` | 11 | 4 | 9 | 6 | `ACCEPTED_PROVEN_BOUNDED` | 6/6 | 6/6 | 6/0/0 |

## Cases that affect interpretation

**/33.** The stock recorder left `sort_third` undefined in `tests.py`, causing `NameError` in the canonical and six mutant concrete subjobs. The other 23 canonical subjobs passed on 256 official and witness inputs. The separate audit bound the name to the frozen canonical. Three assertions then compare it with itself. Four use fixed answers. The audit checked the postcondition on all seven calls and rejected a returned alias. Both symbolic phases reported `sort_third([-17869, 400])`. CPython returned a fresh, correctly ordered list satisfying the contract, leaving the verdict `INCONCLUSIVE`. [Official tests](../tasks/HumanEval_33/tests.py)

**/47.** The prompt prints `15.0`. The middle values are 6 and 10, giving the official answer `8.0`. Two legal probes within the length bound raised `OverflowError`. For `[10**308, 10**308]` the mean fits, but the canonical’s `/ 2.0` converts the oversized sum before dividing. For `[10**400, 10**400]` the midpoint itself exceeds the finite float range. The numeric convention for that case remains open. [Median contract and probes](../tasks/HumanEval_47/human_contract.md)

**Other domain clarifications.** /7 keeps `'xxxAAA'` when searching for `'xxx'` despite conflicting prose in the rationale. /68 admits the empty list and caps legal length at 10,000. /120 admits `k = 0` and measures the top k against the original values even when the canonical sorts in place.

## Source and environment

| Source | Commit or tree |
|---|---|
| Main with the V2 runner | `9130985f9bac2a6a90fa64cec9e85806350455f3` |
| Zoey’s final fixture commit | `71d65983c04d945f2170896812a52b48edcc5cad` |
| Common ancestor | `90a0e4794375248d09552f1fcb6881045d8fe02e` |
| Local integration commit / tree | `d90b4e3e4c027af541eb3c0cadfbda04a7d132ee` / `8e57225168e59a7338f9ba6e258fc7977ba98d68` |
| Local frozen candidate commit / tree | `7569f120506811898155aff2768ec1b3e63cfe56` / `ae018b1942202cd0feaaca452bd51777d8e0f7fa` |

The canonical checkout was clean. The mutant run used the same contract hashes with generated evidence and review files present. Compare the integration tree when rebuilding the merge locally. [Historical SHA-256 records](final_sources.json)

Linux x86-64 ran CPython 3.12.16, CrossHair 0.0.110 and Z3 5.1.0 (`z3-solver==5.1.0.0`). Both matrices used 60 seconds per condition, combined mode, contract signatures and the final V2 index. The canonical run used 12 workers and the mutant run used nine. All ten pipeline tests passed. `pip check` found no broken requirements.

## Reproduce

Run in Bash from `fm/` in the integrated checkout. The prefix below keeps new outputs beside the archived runs. The original prefix was `keyu-final`. Solver search within a time budget can vary with machine load.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python -m unittest discover -s pipeline/tests -v

prefix=keyu-final-reproduction
.venv/bin/python -m keyu.final_audit --out "results/$prefix-audit/audit.json"
tasks=(HumanEval/{3,5,7,9,14,16,18,26,27,29,33,34,37,43,47,51,54,57,58,62,68,87,90,120})
inputs=(--tasks "${tasks[@]}" --samples ../ai/final/results/samples.json --contracts human)
.venv/bin/python -m pipeline.run_matrix "${inputs[@]}" --kinds reference \
  --timeout 60 --workers 12 --mode combined --contract-signature \
  --out "results/$prefix-reference-t60"
.venv/bin/python -m pipeline.run_matrix "${inputs[@]}" --kinds mutant \
  --timeout 60 --workers 9 --mode combined --contract-signature \
  --out "results/$prefix-mutants-t60"
```

## Archived evidence

| Record | Files |
|---|---|
| Concrete cases, domain hashes, witness replays and both median probes | [Audit results](../results/keyu-final-audit/audit.json) · [audit code](final_audit.py) · [case definitions](final_cases.py) |
| Canonical CrossHair | [Job records and replays](../results/keyu-final-reference-t60/results.jsonl) · [run metadata](../results/keyu-final-reference-t60/run_meta.json) |
| Mutant CrossHair | [Job records and replays](../results/keyu-final-mutants-t60/results.jsonl) · [run metadata](../results/keyu-final-mutants-t60/run_meta.json) |

The runner regenerates `modules/`, `logs/` and its summary files. Recorded absolute paths identify the original machine. The team’s integrated human/Qwen/DeepSeek matrix is a separate experiment. [Milestone validation](VALIDATION.md) · [Provenance](PROVENANCE.md)
