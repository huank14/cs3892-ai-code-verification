# HumanEval/26 · `remove_duplicates`

The input may be any integer list, including an empty one. An integer survives only if it occurs exactly once in the original list. For `[9, 3, 9, 2, 2, 1]` both nines and both twos disappear. The answer is `[3, 1]`, in the order those two values first appeared. A list consisting entirely of repeated values returns `[]`. [Legal inputs](input_domain.py)

The postcondition inspects each position and keeps the value when its count in the full input is one. Counting on a partially filtered list could let the last copy of a repeated value through.

All three official calls passed. The canonical verdict was `INCONCLUSIVE`. CrossHair killed four mutants and left two inconclusive. Each of the six supplied witnesses distinguished its mutant.
