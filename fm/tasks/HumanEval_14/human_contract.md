# HumanEval/14 · `all_prefixes`

Any string is legal. Take one slice for each endpoint from 1 through the string length. This gives every nonempty prefix in order, including the whole string. For `'𝄞a'` the list is `['𝄞', '𝄞a']`. With `''` there are no endpoints and the result is `[]`. [Domain](input_domain.py)

All three official calls passed. CrossHair confirmed the canonical within the bound and killed all six mutants by postcondition violation.
