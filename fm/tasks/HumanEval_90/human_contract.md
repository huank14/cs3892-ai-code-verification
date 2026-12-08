# HumanEval/90 · `next_smallest`

For a list of integers, return the second distinct value in ascending order. A proposed integer must occur in the input and have exactly one distinct input value below it. In `[-2, 1, -2, 5]`, the only value below `1` is `-2`, even though it occurs twice. The answer is `1`. [Domain](input_domain.py)

The other branch permits `None` when there are fewer than two distinct values. This covers the empty list, a singleton, and any number of copies of the same integer.

All seven official calls passed and the canonical received a bounded confirmation. Four mutants violated the postcondition. Two raised exceptions on the legal input `[0]`, where the canonical returns `None`.
