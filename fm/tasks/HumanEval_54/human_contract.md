# HumanEval/54 · `same_chars`

The two strings may contain any Unicode characters. The Boolean result asks whether every character in the first occurs in the second and vice versa. Checking membership in both directions rules out an extra character on either side. Repetitions can differ. [Legal inputs](input_domain.py)

For instance, `('aéé', 'éaa')` returns `True`. Matching is case-sensitive. The audit also compared a single U+00E9 character (`'é'`) with the sequence U+0065, U+0301 (`'e\u0301'`). They have different character sets. Two empty strings satisfy both membership checks.

All seven official calls passed. The canonical received a bounded confirmation, and CrossHair replayed a postcondition violation for each of the six mutants.
