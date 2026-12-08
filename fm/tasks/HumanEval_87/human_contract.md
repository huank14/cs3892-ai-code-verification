# HumanEval/87 · `get_row`

The input is a list of integer rows and an integer target. Rows can have different lengths or be empty. Return every matching coordinate as a two-integer tuple, ordered by increasing row and, within each row, decreasing column. [Domain](input_domain.py)

For rows `[[], [1, 2, 1], [1]]` and target `1`, the answer is `[(1, 2), (1, 0), (2, 0)]`. The contract visits each row in order and scans backward from that row's own last column. An empty outer list or an absent target yields `[]`. It also checks the tuple type, so a list of two-element lists fails even when the indices are right.

The canonical passed six official calls and received a bounded confirmation. Five mutants violated the postcondition. One raised `IndexError` on a ragged input containing an empty row.
