# HumanEval/5 · `intersperse`

Both the list elements and `delimeter` are integers. The spelling of the parameter follows the canonical signature. A delimiter can already occur anywhere in the input. With `numbers = [2, 0, 2]` and delimiter `0`, the required result is `[2, 0, 0, 0, 2]`. [Frozen domain](input_domain.py)

The even positions of the result reproduce the original elements. Every odd position contains the delimiter. For a list of length `n`, the required output length is `max(0, 2*n - 1)`. This rules out an extra delimiter at either end and gives an empty result when there are no elements to separate.

The canonical passed all three official calls and received a bounded confirmation. Five mutants violated the postcondition. The sixth raised `IndexError` on the legal call `intersperse([], 0)`.
