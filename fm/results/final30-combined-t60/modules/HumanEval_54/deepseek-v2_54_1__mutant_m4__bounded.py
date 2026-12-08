# Composed by fm/pipeline. contract=deepseek-v2_54_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_54_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_54/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(s0) <= 3 and len(s1) <= 3
# --- contract helpers ---
from __future__ import annotations
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/54 (Zoey): compares the number of distinct characters only


def same_chars(s0: str, s1: str) -> bool:
    """
    Return whether two strings contain exactly the same set of characters.

    pre: len(s0) <= 3 and len(s1) <= 3
    pre: isinstance(s0, str) and isinstance(s1, str)
    post: isinstance(__return__, bool)
    post: __return__ == (set(s0) == set(s1))

    >>> same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
    True
    >>> same_chars('abcd', 'dddddddabc')
    True
    >>> same_chars('dddddddabc', 'abcd')
    True
    >>> same_chars('eabcd', 'dddddddabc')
    False
    >>> same_chars('abcd', 'dddddddabce')
    False
    >>> same_chars('eabcdzzzz', 'dddzzzzzzzddddabc')
    False
    """
    return len(set(s0)) == len(set(s1))
