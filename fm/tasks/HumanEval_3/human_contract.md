# HumanEval/3 · `below_zero`

The balance starts at zero. A list of integer deposits and withdrawals can be empty and can contain zero. Return `True` if any prefix ends below zero, even if later deposits cover the withdrawal. Reaching exactly zero keeps the account solvent. [Input domain](input_domain.py)

The postcondition equates the Boolean result with the existence of a negative prefix sum. For `[-2, 4]` the first prefix supplies a witness even though the final balance is positive. For `[1, -1]` the balance only returns to zero, so the answer is `False`.

All six official calls passed. CrossHair confirmed the canonical within the length bound and found a postcondition violation for each of the six mutants.
