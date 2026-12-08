# HumanEval/120 · `maximum`

Return the largest `k` input values, in ascending order and with all copies that fall within the top `k`. For `([4, -1, 4, 2], 3)` the result is `[2, 4, 4]`. The frozen input list has 1 through 1,000 integers, each from −1,000 through 1,000 inclusive. The integer `k` may range from zero through the list length. [Domain](input_domain.py)

The canonical sorts its argument in place. The contract takes the sorted values from the pre-call snapshot and slices from index `n - k`. With `k = 0` this starts at the end and returns `[]`. The opening sentence calls `k` positive, but the explicit constraint and official test include zero. The audit models a call with `[1, 2]` and `k = 1` that overwrites the list with `[99, 99]`. Returning `[99]` fails because the original maximum was 2.

All eleven official calls passed. CrossHair confirmed the canonical within the bound and killed all six mutants.
