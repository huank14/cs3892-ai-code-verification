# Final AI experiment (V2)

Jiahao owns the task manifest, generation, output audit, and handoff. Bingsong owns the CrossHair matrix and demo, Zoey owns input domains, mutants and aggregate evaluation, and Keyu owns human-reviewed reference contracts. See the November 17 milestone slides for the division of work.

`ai/tasks/final-v2-manifest.json` records the 30 selected HumanEval tasks, selection rationale, source revision and split. `ai/tasks/final-v2.jsonl` contains only task IDs, entry points and prompts. The evaluation-only gzip file in `ai/data/` contains the associated official tests and canonical solutions from the MIT-licensed upstream dataset. Restrict the model-facing job to the prompt-only file. Keep the six development tasks and 24 new tasks identifiable throughout evaluation.

## Generate from the repository root

Run these commands in the experimental environment with the appropriate endpoint live. `run-v2.sh` checks the first recorded response before sending the rest of each batch. The runner resumes against the same manifest and keeps previously recorded attempts, including failures.

```bash
mkdir -p runtime
bash ai/final/run-v2.sh qwen
bash ai/final/run-v2.sh deepseek
```

Qwen uses the cached checkpoint `c3a462cc3d38cf351f3b26cbd763469eeb74ef81` at the loopback vLLM endpoint, with thinking off and deployment sampling defaults. DeepSeek uses `deepseek-flash` with thinking enabled and low reasoning effort. Set `DEEPSEEK_API_KEY` privately in the run environment. Keep credentials outside the checkout. The default optional source file is `~/.config/deepseek.env` on walla. The complete plan is 90 attempts per model.

## Results and provenance

Both V2 batches completed on December 3, 2026. The local generation runner and Qwen service were on Walla. DeepSeek responses came from its API. The Qwen configuration used vLLM 0.19.0, an 8,192-token context and the checkpoint defaults `temperature=1.0`, `top_p=0.95`, `top_k=20`. The service configuration and run exit codes are in `runtime/`.

The verified AI audit has 180 attempts, 180 responses, 179 code test passes and 157 parsed contracts. See `METHODS.md` for the configuration-level results and `results/summary.json` for the split counts. `check_sample.py` runs on Python 3.10.12. CrossHair evaluation and mutation scoring are separate team outputs.

## Reproduce the AI audit from saved outputs

Use the pinned diagnostic CrossHair environment from `ai/requirements-diagnostic.txt`. The first command performs formatting and parser analysis without executing generated Python. The second runs finite official tests and reference probes in a Linux bubblewrap namespace with no network route, no host home or secret environment, and read-only mounted inputs. The final command joins the two sets of checks by archived sample identity and response hash.

```bash
python ai/final/audit.py ai/runs/qwen-final-v2 ai/runs/deepseek-final-v2
python3 ai/final/run_checks.py --smoke-only
python3 ai/final/run_checks.py
python ai/final/audit.py --checks ai/final/results/checks.json \
  ai/runs/qwen-final-v2 ai/runs/deepseek-final-v2
```

A single-run audit can use either model's directory while the other model is still running. Do not combine this with joint-run counts. Use `attempts.json` for all planned slots, including attempts with generation or syntax failure, `samples.json` for sources with a Python target, and `summary.json` for per-model counts by split. `checks.json` stores finite checks. The scripts preserve results on failures and report incomplete attempts explicitly.

## Handoff to FM

The 30-task manifest and evaluation-only dataset are the inputs for task scaffolding. Existing `fm/pipeline/make_tasks.py` accepts the dataset path as its Python `main` parameter. Its generated metadata still writes the pilot filename, which the FM owner should correct when creating the new task folders. Team members provide the legal domains, validated mutant manifests, human contracts, and analysis bounds.

Once the 30 FM task folders have their reference contracts, validated mutants, legal domains and bounds, run from the repository root in the FM evaluation environment:

```bash
cd fm
.venv/bin/python -m pipeline.run_matrix --tasks all \
  --samples ../ai/final/results/samples.json \
  --timeout 60 --workers 12 --mode combined --contract-signature \
  --out results/final-v2-combined-t60
```

On Windows use `.venv/Scripts/python`. To use the six pilot fixtures for an integration check, specify their task IDs explicitly and use a separate output directory. `--tasks all` runs the task folders present in the checkout, so confirm the inventory matches the 30-task manifest before reporting final metrics.

The FM loader prepends `qwen_` to all AI contract IDs, including DeepSeek. Use the model-bearing `sample_id` or the explicit `model` field for grouping. `samples.json` contains 179 executable sources with unique target definitions, including 157 parsed contracts. Join to all 180 rows in `attempts.json` for end-to-end statistics. The official test results and reference probes here cover the recorded finite inputs.

Presentation material and the report method draft are in `PRESENTATION.md` and `METHODS.md`. Use the integrated final commit on the title slide once the team has frozen it.
