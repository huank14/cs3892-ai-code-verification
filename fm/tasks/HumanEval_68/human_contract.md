# HumanEval/68 · `pluck`

Choose the smallest even value and return `[value, index]` using its earliest zero-based index. In `[4, 0, 8, 0, 2]` the valid result is `[0, 1]`. The zero at index 3 ties on value but occurs too late. If every value is odd, return `[]`.

The frozen domain allows lists of up to 10,000 nonnegative integers. It includes the empty list, as does the official test, despite the statement's lower bound of one. The symbolic run limited the length to four. The concrete audit also placed the only even value at index 9,999 of a legal 10,000-element input. [Frozen predicate](input_domain.py) · [Official tests](tests.py)

For a returned pair, the contract checks the index and its value, excludes any smaller even input, and looks before the index for a previous occurrence of the same minimum. An empty result requires every input value to be odd.

Eight official calls passed. CrossHair confirmed the canonical within the search bound, killed five mutants and left one inconclusive. All six supplied witnesses distinguished their mutants.
