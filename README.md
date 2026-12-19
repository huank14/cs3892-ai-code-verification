# Verifying AI-Generated Code: Specifications as the Contract

Vanderbilt University · CS 3892 / 5892 · Fall 2026 · Group E · Topic 7

Jiahao Zhang, Bingsong Liu, Zoey Tang, and Keyu Huang

Can a model write a contract that catches bugs in another solution to the same problem?
On each of 30 HumanEval tasks, we asked each model (Qwen and DeepSeek) three times
for a Python function and a PEP 316 contract. Of 180 responses, 179 contained a unique
target function that passed the official tests. CrossHair could parse 157 contracts
with an explicit postcondition.
We tested each of those contracts and 30 human-reviewed reference contracts against the
same six faulty implementations (mutants) per task.

## Reproduce the headline result

Check out the commit on the first page of the report. Run each Bash block from the
repository root. This first block uses only the Python standard library (tested on Python
3.12 and 3.13). It reads the 1,631 archived verifier records without running generated
code, calling a model API, or using a GPU. It writes to a new directory on every run.

```bash
(
  set -e
  cd fm
  out=$(mktemp -d results/scratch-report.XXXXXX)
  cp results/final30-combined-t60/results.jsonl "$out/"
  python3 -m pipeline.summarize "$out" > "$out/summary.log"
  python3 -m pipeline.aggregate "$out" --samples ../ai/final/results/attempts.json
  echo "Results in fm/$out"
)
```

Read the `median MS_eff (end-to-end)` column in the printed table or the new
`aggregate.md`. The directory also contains `aggregate.json` and `summary.csv`.
The CSV has one row per parsed contract.

| Contract source | Parsed / total | Median MS_eff (end-to-end) | Raw kills / checks | Determinate checks |
| --- | ---: | ---: | ---: | ---: |
| Human-reviewed reference | 30/30 | **1.00** | 159/180 | 166/180 |
| Qwen3.8-27B-FP8 | 67/90 | **0.67** | 303/402 | 390/402 |
| DeepSeek-V4.1-Flash (`deepseek-flash`) | 90/90 | **1.00** | 464/540 | 516/540 |

DeepSeek matched the reference median. Qwen fell 33 percentage points below it.
Restricting the comparison to parsed contracts raises Qwen's median to 1.00.

CrossHair gave a determinate verdict on **1,072 of 1,122 mutant checks (95.5%)**.
The denominator is 187 parsed contracts times six mutants. The remaining 509 jobs
checked the canonical solutions (187) and generated implementations (322).

### Why the two sample files differ

The verifier uses [samples.json](ai/final/results/samples.json) for the 179 responses
with a unique target function. Qwen's third response for HumanEval/58 defined `common`
twice. The [original aggregate](fm/results/final30-combined-t60/aggregate.md) used that
verifier index and lists 89 Qwen attempts. The report counts all 90, assigning zero to
the duplicate. Pass [attempts.json](ai/final/results/attempts.json) to `pipeline.aggregate`
as shown above to include all 180 attempts.

### How scoring works

A mutant counts as a kill (`REJECTED`) when replaying a CrossHair counterexample
violates the postcondition on the mutant and the reference output satisfies it on the
same input. The raw score is kills divided by six. Exceptions and inconclusive checks
stay in the denominator and earn no credit. The effective score (`MS_eff`) equals the
raw score unless the contract fails to parse or rejects a correct reference output
on a legal input. In either case it scores zero. We take the median separately for
each source. Determinate checks include proven acceptances and confirmed rejections,
including exceptions and rejections that also affect the reference.

The primary score counts counterexamples allowed by the contract's precondition, which
can admit inputs outside the task domain. For the stricter count, see `killed_in_domain`
in `summary.csv`. The [scoring code](fm/pipeline/summarize.py) and
[aggregation code](fm/pipeline/aggregate.py) define both the scores and verdict counts.

## Run CrossHair locally

The following steps execute Python from the repository. Use an isolated environment
without credentials. The archived run used Linux, Python 3.13, CrossHair 0.0.110 and
Z3 5.1.0. Install the [pinned dependencies](fm/requirements.txt) once. In Git Bash
on Windows, use `python` and `.venv/Scripts/python.exe` for the two Python paths.

```bash
(
  set -e
  cd fm
  python3 -m venv .venv
  .venv/bin/python -m pip install -r requirements.txt
)
```

### Try one counterexample

```bash
(
  cd fm && .venv/bin/python -m pipeline.demo --task HumanEval/6 \
    --impl mutant_m2 --contract human --bounded --timeout 10
)
```

The [mutant](fm/tasks/HumanEval_6/mutants/m2.py) adds one to the maximum nesting depth.
On `()` it returns `[2]`. The correct output is `[1]`. Expect `REJECTED` and a replay
of the counterexample. To compare both contracts, change `--contract human` to
`--contract qwen-v2_6_2,human` and increase `--timeout` to `60`. The
[Qwen contract](ai/final/results/qwen-v2/HumanEval_6_2.py) checks the shape and
nonnegativity of the result but misses the depth error. Its `ACCEPTED_PROVEN_BOUNDED`
verdict applies only within the search bounds.

### Rerun all 1,631 verification jobs

The [recorded run](fm/results/final30-combined-t60/run_meta.json) took about 68 minutes
on ACCRE with 32 workers and a 60-second budget per condition. Lower `--workers` on
smaller machines. Combined mode starts with each task's bounds and can then search
without those bounds. The run metadata records uncommitted changes (`git_dirty`),
and timed searches can vary across machines. Use the archived records above to
recover the exact reported values.

```bash
(
  set -e
  cd fm
  out=$(mktemp -d results/scratch-full.XXXXXX)
  .venv/bin/python -m pipeline.run_matrix --tasks all \
    --samples ../ai/final/results/samples.json \
    --mode combined --contract-signature --timeout 60 --workers 32 --out "$out"
  .venv/bin/python -m pipeline.aggregate "$out" --samples ../ai/final/results/attempts.json
  echo "Results in fm/$out"
)
```

## Data and methods

- The [task manifest](ai/tasks/final-v2-manifest.json) records the [HumanEval revision](https://github.com/openai/human-eval/tree/b9453e8f1865df0a0057a1383767caa400acfbcf), six development tasks and 24 new tasks.
- The [V2 prompt](ai/prompt-format-v2.txt), [generation and audit instructions](ai/final/README.md) and [audit results](ai/final/results/summary.json) document the two model configurations.
- Each [task directory](fm/tasks/) contains the input domain, reference implementation, reference contract and mutant witnesses. See [reference contract provenance](fm/keyu/PROVENANCE.md) for the review process.
- The [verification guide](fm/README.md) explains the verdicts. The [final run directory](fm/results/final30-combined-t60/) contains the raw records, run settings and archived summaries.
