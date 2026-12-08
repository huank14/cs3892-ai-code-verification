# HumanEval/57 · `monotonic`

An integer list is monotonic if every adjacent pair is nondecreasing or every pair is nonincreasing. One direction must work across the whole list. Equality is allowed in either direction. Empty and singleton lists have no adjacent pair that could violate either condition. [Input domain](input_domain.py)

For `[4, 4, 1, 0]` the tied pair leaves the decreasing direction available, so the result is `True`. For `[2, 1, 2]` each direction fails on one of the pairs.

The canonical passed eight official calls and received a bounded confirmation. Five mutants violated the postcondition. A sixth raised `IndexError` on the empty list.
