# HumanEval/27 · `flip_case`

On an ASCII string, flip each lowercase letter to uppercase and each uppercase letter to lowercase. Digits, spaces, punctuation and control characters stay in their original positions. The empty string is legal. [Domain](input_domain.py)

The contract checks equal input and output lengths, then compares each pair of characters with `_spec_flip`. The helper tests the two ASCII letter ranges. Thus `'aZ-2!\n'` becomes `'Az-2!\n'` with its final newline intact. Unicode case conversions outside ASCII fall outside this experiment.

The three official calls passed. CrossHair returned `INCONCLUSIVE` for the canonical and found a postcondition violation in every mutant.
