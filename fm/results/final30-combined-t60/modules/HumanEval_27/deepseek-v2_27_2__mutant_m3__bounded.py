# Composed by fm/pipeline. contract=deepseek-v2_27_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_27_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_27/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4
# --- contract helpers ---
from __future__ import annotations
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/27 (Zoey): only lower-case letters flipped


def flip_case(string: str) -> str:
    """Flip lowercase characters to uppercase and uppercase to lowercase.

    pre: len(string) <= 4
    pre: isinstance(string, str)
    post: isinstance(__return__, str)
    post: __return__ == ''.join(ch.swapcase() for ch in string)

    >>> flip_case('Hello')
    'hELLO'
    """
    return ''.join(c.upper() if c.islower() else c for c in string)
