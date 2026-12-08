# HumanEval/18 · `how_many_times`

The text may be any string, including `''`. The pattern must be a nonempty string. Count matching start positions, which can overlap. In `'aaa'`, the pattern `'aa'` starts at indices 0 and 1, so the integer answer is 2. [Input domain](input_domain.py)

The postcondition compares a pattern-length slice at each possible start and sums the matches. When the pattern is longer than the text, the range of starts is empty and the sum is zero. A call with an empty pattern falls outside the contract.

All four official calls and four additional expected outputs passed. CrossHair confirmed the canonical within the bound and killed all six mutants.
