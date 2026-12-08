# HumanEval/43 · `pairs_sum_to_zero`

Look for two positions in an integer list whose values sum to zero. For a value at index `i`, the contract searches for its negation in the suffix starting at `i + 1`. A match there guarantees two different positions. [Frozen domain](input_domain.py)

This distinction matters for zero. A single `[0]` returns `False` because the suffix is empty. Two zeros return `True` because the second can pair with the first. An empty list has no pair. The result must be a Boolean.

All nine official calls passed. CrossHair confirmed the canonical within the bound and found a replayable postcondition violation for each of the six mutants.
