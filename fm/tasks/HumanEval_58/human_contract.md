# HumanEval/58 · `common`

Given two integer lists, return their common values once each, in ascending order. Either list may be empty or contain duplicates. For `[3, -1, 3, 0]` and `[0, 3, 3, -1]`, the common values are `[-1, 0, 3]`. The copies of `3` in both lists contribute a single entry. [Domain](input_domain.py)

The contract compares the set of results with the intersection of the two input sets. A second check requires each neighbor to be strictly larger than its predecessor. Set equality alone would accept duplicate or unsorted answers.

All four official calls passed. CrossHair confirmed the canonical within the bound, killed five mutants and left one inconclusive. All six supplied witnesses distinguished their mutants.
