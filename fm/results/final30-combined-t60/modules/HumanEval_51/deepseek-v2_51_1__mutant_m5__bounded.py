# Composed by fm/pipeline. contract=deepseek-v2_51_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_51_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_51/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(text) <= 4
# --- contract helpers ---
from typing import Final
_VOWELS: Final[str] = "aeiouAEIOU"
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/51 (Zoey): whitespace removed as well


def remove_vowels(text: str) -> str:
    """
    Return text with all vowels (a, e, i, o, u in either case) removed.

    pre: len(text) <= 4
    pre: isinstance(text, str)
    post: __return__ == ''.join(ch for ch in text if ch not in _VOWELS)
    post: all(ch not in _VOWELS for ch in __return__)
    """
    return "".join([s for s in text if s.lower() not in ["a", "e", "i", "o", "u"] and not s.isspace()])
