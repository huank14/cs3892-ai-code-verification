# Aggregate results: `final30-combined-t60`

EVALUATION_PROTOCOL Sections 5-8. End-to-end: every attempted sample (generation failure = 0). Conditional: parsed samples only. Models are not pooled.

| Contracts | attempted | parsed | median MS_eff (end-to-end) | median MS_eff (parsed) | mean MS_eff (end-to-end) | MS_eff = 1 | MS_eff = 0 | over-restrictive | useful | gap vs human (pp) | determinacy (x mutants) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Human | 30 | 30 | 1.00 | 1.00 | 0.88 | 19 | 0 | 0 | 28 | | 166/180 (92.2%) |
| Qwen3.8-27B-FP8 V2 | 89 | 67 | 0.67 | 1.00 | 0.53 | 35 | 37 | 14 | 50 | +33 | 390/402 (97.0%) |
| deepseek-flash V2 | 90 | 90 | 1.00 | 1.00 | 0.86 | 49 | 1 | 0 | 82 | +0 | 516/540 (95.6%) |

Determinacy over all contract x mutant checks: 1072/1122 (95.5%) (target >= 80%).

Generation failures: Qwen3.8-27B-FP8 V2: {'syntax_error': 14, 'missing_postcondition': 8}; deepseek-flash V2: none

## Paired per-task view

S(T) = mean end-to-end MS_eff of the model's samples on T; d(T) = MS_eff(human) - S(T).

| Task | Human | Qwen3.8-27B-FP8 V2 S(T) | deepseek-flash V2 S(T) |
|---|---|---|---|
| HumanEval/0 | 1.00 | 0.33 | 1.00 |
| HumanEval/3 | 1.00 | 0.00 | 1.00 |
| HumanEval/5 | 0.83 | 0.55 | 0.83 |
| HumanEval/6 | 1.00 | 0.50 | 0.78 |
| HumanEval/7 | 1.00 | 0.67 | 1.00 |
| HumanEval/8 | 1.00 | 1.00 | 0.94 |
| HumanEval/9 | 1.00 | 1.00 | 1.00 |
| HumanEval/12 | 1.00 | 0.33 | 1.00 |
| HumanEval/14 | 1.00 | 1.00 | 1.00 |
| HumanEval/16 | 1.00 | 0.89 | 0.78 |
| HumanEval/18 | 1.00 | 0.28 | 0.61 |
| HumanEval/26 | 0.67 | 0.45 | 0.67 |
| HumanEval/27 | 1.00 | 0.28 | 0.78 |
| HumanEval/28 | 1.00 | 0.67 | 1.00 |
| HumanEval/29 | 1.00 | 1.00 | 1.00 |
| HumanEval/33 | 0.17 | 0.56 | 0.83 |
| HumanEval/34 | 0.83 | 0.78 | 0.72 |
| HumanEval/37 | 0.17 | 0.39 | 0.56 |
| HumanEval/40 | 1.00 | 0.67 | 1.00 |
| HumanEval/43 | 1.00 | 0.00 | 1.00 |
| HumanEval/47 | 0.83 | 0.00 | 0.61 |
| HumanEval/51 | 1.00 | 0.67 | 1.00 |
| HumanEval/54 | 1.00 | 1.00 | 1.00 |
| HumanEval/57 | 0.83 | 0.00 | 0.83 |
| HumanEval/58 | 0.83 | 0.83 | 0.83 |
| HumanEval/62 | 1.00 | 0.67 | 1.00 |
| HumanEval/68 | 0.83 | 0.28 | 0.83 |
| HumanEval/87 | 0.83 | 0.28 | 0.83 |
| HumanEval/90 | 0.67 | 0.00 | 0.67 |
| HumanEval/120 | 1.00 | 1.00 | 0.67 |

| | mean d | median d | tasks d > 0.15 | tasks d < -0.15 |
|---|---|---|---|---|
| Qwen3.8-27B-FP8 V2 | +0.35 | +0.33 | 19 | 2 |
| deepseek-flash V2 | +0.02 | +0.00 | 6 | 2 |

## Contract x mutant verdicts

| Contracts | ACCEPTED_PROVEN | ACCEPTED_PROVEN_BOUNDED | CONTRACT_ERROR | INCONCLUSIVE | REJECTED | REJECTED_EXCEPTION | REJECTED_NONDISCRIMINATING | TOOL_ERROR |
|---|---|---|---|---|---|---|---|---|
| human | 0 | 0 | 0 | 14 | 159 | 7 | 0 | 0 |
| Qwen3.8-27B-FP8 V2 | 0 | 3 | 0 | 9 | 303 | 10 | 74 | 3 |
| deepseek-flash V2 | 0 | 0 | 1 | 18 | 464 | 27 | 25 | 5 |
