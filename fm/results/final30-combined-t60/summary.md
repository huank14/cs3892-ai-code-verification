# Verification summary

Source: `results.jsonl` (1631 jobs). MS = killed / mutants (symbolic, re-executed, discriminating against the reference). Over-restrictive = the contract rejects the reference on a legal input (symbolic x in D_T, or an official-test / witness input). Dom-excl = the precondition excludes an official-test input. MS_eff = 0 if over-restrictive, else MS. In-D kills = kills whose input is in D_T.

| task | contract | reference | over-restrictive | dom-excl | killed / mutants | in-D kills | exc | non-discr. | proven-accepted | inconclusive | err | concrete kills | MS | MS_eff |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HumanEval/0 | deepseek-v2_0_1 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/0 | deepseek-v2_0_2 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/0 | deepseek-v2_0_3 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/0 | human | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/0 | qwen-v2_0_1 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/12 | deepseek-v2_12_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/12 | deepseek-v2_12_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/12 | deepseek-v2_12_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/12 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/12 | qwen-v2_12_1 | REJECTED | yes |  | 1 / 6 | 1 | 0 | 5 | 0 | 0 | 0 | 6 | 0.17 | 0.00 |
| HumanEval/12 | qwen-v2_12_2 | REJECTED | yes |  | 0 / 6 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0.00 | 0.00 |
| HumanEval/12 | qwen-v2_12_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/120 | deepseek-v2_120_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/120 | deepseek-v2_120_2 | INCONCLUSIVE |  |  | 0 / 6 | 0 | 0 | 2 | 0 | 4 | 0 | 6 | 0.00 | 0.00 |
| HumanEval/120 | deepseek-v2_120_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/120 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/120 | qwen-v2_120_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 3 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/120 | qwen-v2_120_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 2 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/120 | qwen-v2_120_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 3 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/14 | deepseek-v2_14_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/14 | deepseek-v2_14_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/14 | deepseek-v2_14_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/14 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/14 | qwen-v2_14_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/14 | qwen-v2_14_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/14 | qwen-v2_14_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/16 | deepseek-v2_16_1 | REJECTED |  |  | 4 / 6 | 3 | 0 | 2 | 0 | 0 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/16 | deepseek-v2_16_2 | INCONCLUSIVE |  |  | 6 / 6 | 4 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/16 | deepseek-v2_16_3 | REJECTED |  |  | 4 / 6 | 3 | 0 | 2 | 0 | 0 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/16 | human | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/16 | qwen-v2_16_1 | INCONCLUSIVE |  |  | 6 / 6 | 2 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/16 | qwen-v2_16_2 | REJECTED |  |  | 5 / 6 | 2 | 0 | 1 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/16 | qwen-v2_16_3 | REJECTED |  |  | 5 / 6 | 3 | 0 | 1 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/18 | deepseek-v2_18_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 2 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/18 | deepseek-v2_18_2 | REJECTED |  |  | 2 / 6 | 2 | 0 | 4 | 0 | 0 | 0 | 6 | 0.33 | 0.33 |
| HumanEval/18 | deepseek-v2_18_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 4 / 6 | 1 | 1 | 0 | 0 | 1 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/18 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/18 | qwen-v2_18_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 2 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/18 | qwen-v2_18_3 | REJECTED | yes | yes | 0 / 6 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0.00 | 0.00 |
| HumanEval/26 | deepseek-v2_26_1 | INCONCLUSIVE |  |  | 4 / 6 | 4 | 0 | 0 | 0 | 2 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/26 | deepseek-v2_26_2 | INCONCLUSIVE |  |  | 4 / 6 | 4 | 0 | 0 | 0 | 2 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/26 | deepseek-v2_26_3 | INCONCLUSIVE |  |  | 4 / 6 | 4 | 0 | 0 | 0 | 2 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/26 | human | INCONCLUSIVE |  |  | 4 / 6 | 4 | 0 | 0 | 0 | 2 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/26 | qwen-v2_26_1 | INCONCLUSIVE |  |  | 4 / 6 | 4 | 0 | 0 | 0 | 2 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/26 | qwen-v2_26_2 | INCONCLUSIVE |  |  | 4 / 6 | 4 | 0 | 0 | 0 | 2 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/27 | deepseek-v2_27_1 | REJECTED |  |  | 4 / 6 | 0 | 0 | 2 | 0 | 0 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/27 | deepseek-v2_27_2 | INCONCLUSIVE |  |  | 6 / 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/27 | deepseek-v2_27_3 | REJECTED |  |  | 4 / 6 | 0 | 0 | 2 | 0 | 0 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/27 | human | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/27 | qwen-v2_27_2 | REJECTED |  |  | 5 / 6 | 0 | 0 | 1 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/28 | deepseek-v2_28_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/28 | deepseek-v2_28_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/28 | deepseek-v2_28_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/28 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/28 | qwen-v2_28_2 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/28 | qwen-v2_28_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/29 | deepseek-v2_29_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/29 | deepseek-v2_29_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/29 | deepseek-v2_29_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/29 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/29 | qwen-v2_29_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/29 | qwen-v2_29_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/29 | qwen-v2_29_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/3 | deepseek-v2_3_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/3 | deepseek-v2_3_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/3 | deepseek-v2_3_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/3 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/3 | qwen-v2_3_1 | REJECTED | yes |  | 4 / 6 | 4 | 0 | 2 | 0 | 0 | 0 | 6 | 0.67 | 0.00 |
| HumanEval/3 | qwen-v2_3_2 | REJECTED | yes |  | 0 / 6 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0.00 | 0.00 |
| HumanEval/3 | qwen-v2_3_3 | REJECTED | yes |  | 3 / 6 | 3 | 0 | 3 | 0 | 0 | 0 | 6 | 0.50 | 0.00 |
| HumanEval/33 | deepseek-v2_33_1 | REJECTED_EXCEPTION |  |  | 6 / 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1.00 | 1.00 |
| HumanEval/33 | deepseek-v2_33_2 | REJECTED_EXCEPTION |  |  | 3 / 6 | 2 | 1 | 2 | 0 | 0 | 0 | 0 | 0.50 | 0.50 |
| HumanEval/33 | deepseek-v2_33_3 | REJECTED_EXCEPTION |  |  | 6 / 6 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1.00 | 1.00 |
| HumanEval/33 | human | INCONCLUSIVE |  |  | 1 / 6 | 1 | 0 | 0 | 0 | 5 | 0 | 0 | 0.17 | 0.17 |
| HumanEval/33 | qwen-v2_33_1 | REJECTED_EXCEPTION |  |  | 6 / 6 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1.00 | 1.00 |
| HumanEval/33 | qwen-v2_33_2 | INCONCLUSIVE |  |  | 4 / 6 | 4 | 0 | 0 | 0 | 2 | 0 | 0 | 0.67 | 0.67 |
| HumanEval/33 | qwen-v2_33_3 | REJECTED_EXCEPTION |  |  | 0 / 6 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0.00 | 0.00 |
| HumanEval/34 | deepseek-v2_34_1 | REJECTED_EXCEPTION |  |  | 4 / 6 | 2 | 1 | 0 | 0 | 0 | 1 | 6 | 0.67 | 0.67 |
| HumanEval/34 | deepseek-v2_34_2 | REJECTED_EXCEPTION |  |  | 4 / 6 | 1 | 1 | 0 | 0 | 0 | 1 | 6 | 0.67 | 0.67 |
| HumanEval/34 | deepseek-v2_34_3 | INCONCLUSIVE |  |  | 5 / 6 | 2 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/34 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 0 | 0 | 0 | 1 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/34 | qwen-v2_34_1 | REJECTED_EXCEPTION |  |  | 4 / 6 | 1 | 1 | 0 | 0 | 0 | 1 | 6 | 0.67 | 0.67 |
| HumanEval/34 | qwen-v2_34_2 | REJECTED_EXCEPTION |  |  | 6 / 6 | 4 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/34 | qwen-v2_34_3 | REJECTED_EXCEPTION |  |  | 4 / 6 | 0 | 1 | 0 | 0 | 0 | 1 | 6 | 0.67 | 0.67 |
| HumanEval/37 | deepseek-v2_37_1 | INCONCLUSIVE |  |  | 3 / 6 | 0 | 1 | 0 | 0 | 1 | 1 | 6 | 0.50 | 0.50 |
| HumanEval/37 | deepseek-v2_37_2 | INCONCLUSIVE |  |  | 4 / 6 | 1 | 1 | 1 | 0 | 0 | 0 | 6 | 0.67 | 0.67 |
| HumanEval/37 | deepseek-v2_37_3 | REJECTED_EXCEPTION |  |  | 3 / 6 | 0 | 1 | 2 | 0 | 0 | 0 | 6 | 0.50 | 0.50 |
| HumanEval/37 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 1 / 6 | 1 | 1 | 0 | 0 | 4 | 0 | 6 | 0.17 | 0.17 |
| HumanEval/37 | qwen-v2_37_1 | REJECTED_EXCEPTION | yes |  | 2 / 6 | 0 | 1 | 3 | 0 | 0 | 0 | 6 | 0.33 | 0.00 |
| HumanEval/37 | qwen-v2_37_2 | INCONCLUSIVE |  |  | 4 / 6 | 0 | 1 | 0 | 0 | 1 | 0 | 5 | 0.67 | 0.67 |
| HumanEval/37 | qwen-v2_37_3 | INCONCLUSIVE |  |  | 3 / 6 | 0 | 1 | 1 | 0 | 1 | 0 | 6 | 0.50 | 0.50 |
| HumanEval/40 | deepseek-v2_40_1 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/40 | deepseek-v2_40_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/40 | deepseek-v2_40_3 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/40 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/40 | qwen-v2_40_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/40 | qwen-v2_40_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/43 | deepseek-v2_43_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/43 | deepseek-v2_43_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/43 | deepseek-v2_43_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/43 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/43 | qwen-v2_43_1 | REJECTED | yes |  | 0 / 6 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0.00 | 0.00 |
| HumanEval/47 | deepseek-v2_47_1 | REJECTED |  |  | 5 / 6 | 0 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/47 | deepseek-v2_47_2 | REJECTED_EXCEPTION |  |  | 3 / 6 | 3 | 1 | 1 | 0 | 1 | 0 | 6 | 0.50 | 0.50 |
| HumanEval/47 | deepseek-v2_47_3 | REJECTED_EXCEPTION |  |  | 3 / 6 | 3 | 1 | 1 | 0 | 1 | 0 | 6 | 0.50 | 0.50 |
| HumanEval/47 | human | INCONCLUSIVE |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/47 | qwen-v2_47_1 | REJECTED | yes |  | 0 / 6 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0.00 | 0.00 |
| HumanEval/47 | qwen-v2_47_2 | REJECTED | yes |  | 0 / 6 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0.00 | 0.00 |
| HumanEval/5 | deepseek-v2_5_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 5 | 0.83 | 0.83 |
| HumanEval/5 | deepseek-v2_5_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 5 | 0.83 | 0.83 |
| HumanEval/5 | deepseek-v2_5_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 5 | 0.83 | 0.83 |
| HumanEval/5 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 5 | 0.83 | 0.83 |
| HumanEval/5 | qwen-v2_5_1 | REJECTED | yes |  | 3 / 6 | 3 | 1 | 2 | 0 | 0 | 0 | 6 | 0.50 | 0.00 |
| HumanEval/5 | qwen-v2_5_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 5 | 0.83 | 0.83 |
| HumanEval/5 | qwen-v2_5_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 5 | 0.83 | 0.83 |
| HumanEval/51 | deepseek-v2_51_1 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/51 | deepseek-v2_51_2 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/51 | deepseek-v2_51_3 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/51 | human | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/51 | qwen-v2_51_1 | INCONCLUSIVE |  |  | 6 / 6 | 5 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/51 | qwen-v2_51_3 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/54 | deepseek-v2_54_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/54 | deepseek-v2_54_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/54 | deepseek-v2_54_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/54 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/54 | qwen-v2_54_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/54 | qwen-v2_54_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/54 | qwen-v2_54_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/57 | deepseek-v2_57_1 | REJECTED_EXCEPTION |  |  | 5 / 6 | 1 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/57 | deepseek-v2_57_2 | REJECTED_EXCEPTION |  |  | 5 / 6 | 1 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/57 | deepseek-v2_57_3 | INCONCLUSIVE |  |  | 5 / 6 | 3 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/57 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/58 | deepseek-v2_58_1 | REJECTED_EXCEPTION |  |  | 5 / 6 | 1 | 0 | 0 | 0 | 0 | 1 | 6 | 0.83 | 0.83 |
| HumanEval/58 | deepseek-v2_58_2 | REJECTED_EXCEPTION |  |  | 5 / 6 | 3 | 0 | 0 | 0 | 0 | 1 | 6 | 0.83 | 0.83 |
| HumanEval/58 | deepseek-v2_58_3 | REJECTED_EXCEPTION |  |  | 5 / 6 | 1 | 0 | 0 | 0 | 0 | 1 | 6 | 0.83 | 0.83 |
| HumanEval/58 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 0 | 0 | 0 | 1 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/58 | qwen-v2_58_1 | REJECTED_EXCEPTION |  |  | 6 / 6 | 2 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/58 | qwen-v2_58_2 | REJECTED_EXCEPTION |  |  | 4 / 6 | 2 | 0 | 1 | 0 | 0 | 1 | 6 | 0.67 | 0.67 |
| HumanEval/6 | deepseek-v2_6_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/6 | deepseek-v2_6_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/6 | deepseek-v2_6_3 | REJECTED |  |  | 2 / 6 | 2 | 0 | 4 | 0 | 0 | 0 | 6 | 0.33 | 0.33 |
| HumanEval/6 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/6 | qwen-v2_6_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 2 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/6 | qwen-v2_6_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 3 / 6 | 2 | 0 | 0 | 3 | 0 | 0 | 2 | 0.50 | 0.50 |
| HumanEval/62 | deepseek-v2_62_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/62 | deepseek-v2_62_2 | INCONCLUSIVE |  |  | 6 / 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/62 | deepseek-v2_62_3 | INCONCLUSIVE |  |  | 6 / 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/62 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/62 | qwen-v2_62_1 | REJECTED |  |  | 6 / 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/62 | qwen-v2_62_2 | REJECTED |  |  | 6 / 6 | 3 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/62 | qwen-v2_62_3 | REJECTED | yes |  | 5 / 6 | 0 | 0 | 1 | 0 | 0 | 0 | 6 | 0.83 | 0.00 |
| HumanEval/68 | deepseek-v2_68_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 0 | 0 | 0 | 1 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/68 | deepseek-v2_68_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 0 | 0 | 0 | 1 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/68 | deepseek-v2_68_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 0 | 0 | 0 | 1 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/68 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 0 | 0 | 0 | 1 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/68 | qwen-v2_68_2 | REJECTED | yes |  | 1 / 6 | 1 | 0 | 5 | 0 | 0 | 0 | 6 | 0.17 | 0.00 |
| HumanEval/68 | qwen-v2_68_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 0 | 0 | 0 | 1 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/7 | deepseek-v2_7_1 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/7 | deepseek-v2_7_2 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/7 | deepseek-v2_7_3 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/7 | human | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/7 | qwen-v2_7_1 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/7 | qwen-v2_7_3 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/8 | deepseek-v2_8_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/8 | deepseek-v2_8_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/8 | deepseek-v2_8_3 | INCONCLUSIVE |  |  | 5 / 6 | 5 | 0 | 0 | 0 | 1 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/8 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/8 | qwen-v2_8_1 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/8 | qwen-v2_8_2 | INCONCLUSIVE |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/8 | qwen-v2_8_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/87 | deepseek-v2_87_1 | INCONCLUSIVE |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/87 | deepseek-v2_87_2 | INCONCLUSIVE |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/87 | deepseek-v2_87_3 | INCONCLUSIVE |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/87 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/87 | qwen-v2_87_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 5 / 6 | 5 | 1 | 0 | 0 | 0 | 0 | 6 | 0.83 | 0.83 |
| HumanEval/9 | deepseek-v2_9_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/9 | deepseek-v2_9_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/9 | deepseek-v2_9_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/9 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/9 | qwen-v2_9_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/9 | qwen-v2_9_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/9 | qwen-v2_9_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 6 / 6 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 1.00 | 1.00 |
| HumanEval/90 | deepseek-v2_90_1 | ACCEPTED_PROVEN_BOUNDED |  |  | 4 / 6 | 4 | 2 | 0 | 0 | 0 | 0 | 4 | 0.67 | 0.67 |
| HumanEval/90 | deepseek-v2_90_2 | ACCEPTED_PROVEN_BOUNDED |  |  | 4 / 6 | 4 | 2 | 0 | 0 | 0 | 0 | 4 | 0.67 | 0.67 |
| HumanEval/90 | deepseek-v2_90_3 | ACCEPTED_PROVEN_BOUNDED |  |  | 4 / 6 | 4 | 2 | 0 | 0 | 0 | 0 | 4 | 0.67 | 0.67 |
| HumanEval/90 | human | ACCEPTED_PROVEN_BOUNDED |  |  | 4 / 6 | 4 | 2 | 0 | 0 | 0 | 0 | 4 | 0.67 | 0.67 |
| HumanEval/90 | qwen-v2_90_3 | REJECTED | yes |  | 0 / 6 | 0 | 0 | 6 | 0 | 0 | 0 | 6 | 0.00 | 0.00 |

## Human reference contract vs. Qwen implementations

- HumanEval/0: deepseek-v2_0_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_0_2=INCONCLUSIVE deepseek-v2_0_3=INCONCLUSIVE qwen-v2_0_1=INCONCLUSIVE
- HumanEval/12: deepseek-v2_12_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_12_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_12_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_12_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_12_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_12_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/120: deepseek-v2_120_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_120_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_120_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_120_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_120_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_120_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/14: deepseek-v2_14_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_14_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_14_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_14_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_14_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_14_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/16: deepseek-v2_16_1=INCONCLUSIVE deepseek-v2_16_2=CONTRACT_LOAD_ERROR deepseek-v2_16_3=INCONCLUSIVE qwen-v2_16_1=INCONCLUSIVE qwen-v2_16_2=INCONCLUSIVE qwen-v2_16_3=CONTRACT_LOAD_ERROR
- HumanEval/18: deepseek-v2_18_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_18_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_18_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_18_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_18_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/26: deepseek-v2_26_1=INCONCLUSIVE deepseek-v2_26_2=INCONCLUSIVE deepseek-v2_26_3=INCONCLUSIVE qwen-v2_26_1=INCONCLUSIVE qwen-v2_26_2=INCONCLUSIVE qwen-v2_26_3=INCONCLUSIVE
- HumanEval/27: deepseek-v2_27_1=INCONCLUSIVE deepseek-v2_27_2=CONTRACT_LOAD_ERROR deepseek-v2_27_3=CONTRACT_LOAD_ERROR qwen-v2_27_2=INCONCLUSIVE
- HumanEval/28: deepseek-v2_28_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_28_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_28_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_28_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_28_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_28_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/29: deepseek-v2_29_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_29_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_29_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_29_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_29_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_29_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/3: deepseek-v2_3_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_3_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_3_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_3_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_3_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_3_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/33: deepseek-v2_33_1=INCONCLUSIVE deepseek-v2_33_2=INCONCLUSIVE deepseek-v2_33_3=INCONCLUSIVE qwen-v2_33_1=INCONCLUSIVE qwen-v2_33_2=INCONCLUSIVE qwen-v2_33_3=INCONCLUSIVE
- HumanEval/34: deepseek-v2_34_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_34_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_34_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_34_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_34_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_34_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/37: deepseek-v2_37_1=INCONCLUSIVE deepseek-v2_37_2=INCONCLUSIVE deepseek-v2_37_3=INCONCLUSIVE qwen-v2_37_1=INCONCLUSIVE qwen-v2_37_2=INCONCLUSIVE qwen-v2_37_3=INCONCLUSIVE
- HumanEval/40: deepseek-v2_40_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_40_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_40_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_40_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_40_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/43: deepseek-v2_43_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_43_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_43_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_43_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_43_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_43_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/47: deepseek-v2_47_1=INCONCLUSIVE deepseek-v2_47_2=INCONCLUSIVE deepseek-v2_47_3=INCONCLUSIVE qwen-v2_47_1=INCONCLUSIVE qwen-v2_47_2=INCONCLUSIVE qwen-v2_47_3=INCONCLUSIVE
- HumanEval/5: deepseek-v2_5_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_5_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_5_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_5_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_5_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_5_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/51: deepseek-v2_51_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_51_2=CONTRACT_LOAD_ERROR deepseek-v2_51_3=INCONCLUSIVE qwen-v2_51_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_51_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_51_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/54: deepseek-v2_54_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_54_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_54_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_54_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_54_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_54_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/57: deepseek-v2_57_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_57_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_57_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/58: deepseek-v2_58_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_58_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_58_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_58_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_58_2=ACCEPTED_PROVEN_BOUNDED
- HumanEval/6: deepseek-v2_6_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_6_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_6_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_6_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_6_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_6_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/62: deepseek-v2_62_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_62_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_62_3=CONTRACT_LOAD_ERROR qwen-v2_62_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_62_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_62_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/68: deepseek-v2_68_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_68_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_68_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_68_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_68_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/7: deepseek-v2_7_1=INCONCLUSIVE deepseek-v2_7_2=INCONCLUSIVE deepseek-v2_7_3=INCONCLUSIVE qwen-v2_7_1=INCONCLUSIVE qwen-v2_7_2=INCONCLUSIVE qwen-v2_7_3=INCONCLUSIVE
- HumanEval/8: deepseek-v2_8_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_8_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_8_3=INCONCLUSIVE qwen-v2_8_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_8_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_8_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/87: deepseek-v2_87_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_87_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_87_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_87_1=ACCEPTED_PROVEN_BOUNDED
- HumanEval/9: deepseek-v2_9_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_9_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_9_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_9_1=ACCEPTED_PROVEN_BOUNDED qwen-v2_9_2=ACCEPTED_PROVEN_BOUNDED qwen-v2_9_3=ACCEPTED_PROVEN_BOUNDED
- HumanEval/90: deepseek-v2_90_1=ACCEPTED_PROVEN_BOUNDED deepseek-v2_90_2=ACCEPTED_PROVEN_BOUNDED deepseek-v2_90_3=ACCEPTED_PROVEN_BOUNDED qwen-v2_90_3=ACCEPTED_PROVEN_BOUNDED

## Verdict counts

- ACCEPTED_PROVEN_BOUNDED: 282
- COMPOSE_ERROR: 16
- CONTRACT_ERROR: 1
- CONTRACT_LOAD_ERROR: 6
- INCONCLUSIVE: 168
- REJECTED: 951
- REJECTED_EXCEPTION: 65
- REJECTED_NONDISCRIMINATING: 134
- TOOL_ERROR: 8

## Determinate verdicts (counterexample or confirmed over all paths)

- all jobs: 1432/1631 = 88%
- contract x mutant: 1072/1122 = 96%
- contract x reference: 138/187 = 74%
- contract x Qwen implementation: 222/322 = 69%
