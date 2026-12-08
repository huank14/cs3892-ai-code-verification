# HumanEval/16 · `count_distinct_characters`

The domain is ASCII, including spaces, digits, punctuation and control characters. Count distinct characters after folding letter case. In `'aA! 1!'` the four distinct characters are `'a'`, `'!'`, space and `'1'`. The empty string has count zero. [ASCII predicate](input_domain.py)

The postcondition takes the size of the set of characters in `string.lower()` and requires an integer result. A Boolean can compare equal to zero or one in Python, so the type check matters even on short strings.

The five official calls and three additional legal cases passed. The canonical verdict was `INCONCLUSIVE`. The six mutants each had a replayed postcondition violation.
