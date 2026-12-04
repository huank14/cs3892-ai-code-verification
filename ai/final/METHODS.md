# AI section for the final report

## Generation protocol

The AI component produces Python implementations and behavioral contracts for deterministic function tasks from HumanEval. The final task manifest retains six tasks used for development and adds 24 task statements selected before final generation. The additional tasks cover prefix and substring behavior, ordering, duplicates, numerical boundaries, and tie-breaking. The new-task analysis measures performance beyond the tasks used to refine the prompt. HumanEval is public, so this split gives no evidence about which tasks appeared in either model's training data.

Each model receives the task statement and the frozen V2 prompt in a fresh conversation. The prompt asks for one Python module and an executable PEP 316 contract, using a complete Python expression on each condition line. Canonical implementations, official tests, human contracts, mutants, and verifier feedback are kept out of generation. The design requests three responses for each of 30 tasks from each configuration. All attempts remain in the experiment ledger. We use Qwen3.8-27B-FP8 with thinking disabled and DeepSeek-V4.1-Flash through `deepseek-flash` with thinking enabled at low effort. These configurations differ in both model and inference settings.

## Auditing generated code and contracts

We preserve raw responses and request metadata, including the returned model label and completion status. We first record whether the response yields a code-contract pair under the original extractor. We then make a separate fence-only copy, using the same closing-fence recovery rule as the development pilot. We compile each PEP 316 condition with CrossHair's parser and require an explicit postcondition to count the contract as parseable. Code tests and concrete reference probes run on Walla under Python 3.10.12 in separate Linux namespaces. When an official test body calls the entry point by name to compute an expected value (HumanEval/33), that name resolves to the canonical implementation. Contract syntax was audited with CrossHair 0.0.110 in the pinned AI diagnostic environment. Test passes and concrete probes apply to those inputs. An accepted wrong output or rejection of a correct output is evidence about that specific contract and input. The team's formal evaluation compares each contract with the shared reference implementation and validated mutants using separately fixed scoring rules.

## AI results

| Model configuration | Responses | Code tests passed, out of all attempts | Parseable contract, out of all attempts | Parseable on the 24 new tasks |
|---|---:|---:|---:|---:|
| Qwen3.8-27B-FP8, thinking off | 90/90 | 89/90 | 67/90 (74.4%) | 54/72 (75.0%) |
| DeepSeek-V4.1-Flash, low effort | 90/90 | 90/90 | 90/90 (100%) | 72/72 (100%) |

All 180 requests received a response and reported `finish_reason=stop`. All 179 outputs with a unique Python target passed the official tests. The remaining Qwen response defined the target twice, so it is included in the denominator and was not run. Among the 23 Qwen outputs without a parseable contract, 14 had contract syntax errors, eight lacked a recognized explicit postcondition, and one had a duplicate target. Strict extraction reported 67/90 Qwen pairs and 89/90 DeepSeek pairs. The original extractor and the CrossHair parser use different criteria. Twenty-two Qwen responses were missing a closing code fence, and their fence-only copies remained eligible for syntax analysis.

On finite official inputs, 13 of the 67 parseable Qwen contracts rejected a correct reference output at least once. One excluded an official input with its precondition, and one raised a contract-evaluation error. No DeepSeek output showed those three events on the recorded inputs. A check that sees no failure only covers the tested inputs. On the six development tasks, the parseable counts were 13/18 and 18/18, respectively. The same ordering held in the 24 new-task subset.

For an example of a contract that accepts an incorrect output, Qwen's second sample for HumanEval/6 returns `[1]` for `"()"`, and passed its official tests. Its contract accepts `[0]` on the same input. The postconditions constrain list shape, group count and nonnegative entries without requiring the maximum depth. The isolated concrete probe replayed the discrepancy. The team's verifier demonstration uses the corresponding always-zero-depth mutant and the human contract from the same task. The shared FM evaluation provides the formal mutation scores and determinacy rates.
