# Verifying AI-Generated Code: Specifications as the Contract

CS 3892 / 5892 — Fall 2026  
Group E — Topic 7

## Team

- Jiahao Zhang
- Bingsong Liu
- Zoey Tang
- Keyu Huang

## Project

This project studies whether LLM-generated formal specifications are strong
enough to detect incorrect AI-generated implementations.

We use PEP 316 contracts and CrossHair to analyze Python programs from
HumanEval. Contract strength will be evaluated using deliberately incorrect
mutants and compared with human-written reference contracts.

## Planned Toolchain

- Python
- PEP 316 contracts
- CrossHair
- Z3
- OpenAI HumanEval

## Experimental Plan

- 30 deterministic HumanEval tasks
- DeepSeek-V4.1-Flash and Qwen/Qwen3.8-27B-FP8
- 3 independent generations per model and task
- Human-written reference contracts
- At least 5 behaviorally distinct mutants per task
- Contract strength measured by mutation score

## Current Status

The CrossHair toolchain has been tested on a toy contract and HumanEval/0.
The toy contracts, the exact commands, and the verbatim verifier output are in
[`fm/`](fm/README.md) (CrossHair 0.0.110, Z3 5.1.0, Python 3.13.5).
The verification pipeline is implemented in [`fm/pipeline/`](fm/README.md) and has run the full
six-task pilot (human and Qwen contracts against 36 validated mutants); results are in
[`fm/MILESTONE_FM.md`](fm/MILESTONE_FM.md).

The completed AI pilot contains 36 Qwen responses across two prompts and six
HumanEval tasks. Code, original outputs, reproduction instructions and the FM
handoff are in [`ai/`](ai/README.md). Readable contracts were 6/18 for V1 and
13/18 for V2; this descriptive pilot is separate from the final 30-task evaluation. See
[`ai/DIFFICULTY.md`](ai/DIFFICULTY.md) for the proposed ceiling-effect diagnosis;
generation compatibility must not be reported as contract strength.

The final V2 AI generation and output audit are complete. The repository contains all
180 responses (30 tasks, 2 model configurations, 3 attempts each) and the input index
for CrossHair. See the [final AI handoff](ai/final/README.md) for the frozen task list,
per-configuration results, and the command to run the final FM matrix after task fixtures
are ready.

## Reproducibility

Prompts, model settings, contracts, mutants, verifier outputs, runtimes,
and counterexamples will be archived in this repository.

## How to run the tool

Windows, Python 3.13, from the repository root:

    cd fm
    python -m venv .venv
    .venv/Scripts/python -m pip install -r requirements.txt

    # milestone demo: one wrong program (mutant m4 of HumanEval/40), two contracts (Qwen and human), about 6 s
    .venv/Scripts/python -m pipeline.demo --task HumanEval/40 --contract qwen_v1_40_2,human --impl mutant_m4 --bounded

    # full matrix: every contract against every implementation of the pilot tasks
    .venv/Scripts/python -m pipeline.run_matrix --tasks all --timeout 60 --workers 12 --mode combined --contract-signature --out results/<run-name>

On macOS/Linux use `.venv/bin/python`. All commands, analysis modes, and how to read the
verdicts are in [`fm/README.md`](fm/README.md); AI generation is reproduced from [`ai/`](ai/README.md).
