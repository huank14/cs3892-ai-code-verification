# HumanEval/51 · `remove_vowels`

Remove `a`, `e`, `i`, `o` and `u` in either case from an ASCII string. The contract joins the characters outside `aeiouAEIOU` in the order it encounters them. This keeps repeated consonants, punctuation and whitespace, including a trailing newline. [ASCII domain](input_domain.py)

For `'Yy\nA!a'` the answer is `'Yy\n!'`. Both forms of `y` survive. A string consisting entirely of vowels returns the empty string, which is also the result on empty input.

Seven official calls and three additional expected outputs passed. CrossHair returned `INCONCLUSIVE` for the canonical and killed all six mutants.
