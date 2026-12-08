# HumanEval/9 · `rolling_max`

For each position in a list of integers, return the largest value seen up to and including that position. This gives one output per input. The postcondition compares the whole result with the maxima of all nonempty prefixes of the original list. [Domain](input_domain.py)

Starting the running maximum at zero would lose information on an all-negative input. For `[-4, -8, -2, -2, -3]` the answer is `[-4, -4, -2, -2, -2]`. An empty list has no nonempty prefixes and returns `[]`. The result must contain integers. On input `[1]`, the audit rejected `[True]` even though Python compares it equal to `[1]`.

The four official calls passed. The canonical received a bounded confirmation. All six symbolic mutant checks produced a replayed postcondition violation.
