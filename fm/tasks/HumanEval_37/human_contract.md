# HumanEval/37 · `sort_even`

“Even” refers to the index. In `[5, 7, 2, 0, 2]` the even-indexed values are `[5, 2, 2]`. Sorting just those values gives `[2, 7, 2, 0, 5]`. The zero belongs to an odd index and stays there. Empty lists and integer lists of either odd or even length are legal. [Domain](input_domain.py)

The postcondition compares the even slice with the sorted original even slice and the odd slice with its original values in order. Together these comparisons account for every element, including an unpaired final even index.

All three official calls passed. The canonical received a bounded confirmation. CrossHair found one postcondition kill and one implementation exception on `[]`. Four searches were inconclusive, although all six supplied witnesses distinguished their mutants.
