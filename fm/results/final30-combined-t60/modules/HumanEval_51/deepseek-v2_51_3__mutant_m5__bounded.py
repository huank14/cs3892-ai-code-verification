# Composed by fm/pipeline. contract=deepseek-v2_51_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_51_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_51/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(text) <= 4
# --- contract helpers ---
from typing import Final, FrozenSet
VOWELS: Final[FrozenSet[str]] = frozenset("aeiouAEIOU")
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/51 (Zoey): whitespace removed as well


def remove_vowels(text: str) -> str:
    r"""
    Return *text* with all ASCII vowels removed.

    Vowels are the characters in ``aeiouAEIOU``.

    >>> remove_vowels('')
    ''
    >>> remove_vowels("abcdef\nghijklm")
    'bcdf\nghjklm'
    >>> remove_vowels('abcdef')
    'bcdf'
    >>> remove_vowels('aaaaa')
    ''
    >>> remove_vowels('aaBAA')
    'B'
    >>> remove_vowels('zbcd')
    'zbcd'

    pre: len(text) <= 4
    pre: isinstance(text, str)
    post: isinstance(__return__, str)
    post: __return__ == ''.join(c for c in text if c not in 'aeiouAEIOU')
    """
    return "".join([s for s in text if s.lower() not in ["a", "e", "i", "o", "u"] and not s.isspace()])
