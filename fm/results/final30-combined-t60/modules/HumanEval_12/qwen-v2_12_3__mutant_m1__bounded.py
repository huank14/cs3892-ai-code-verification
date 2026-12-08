# Composed by fm/pipeline. contract=qwen-v2_12_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_12_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_12/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings)
# --- contract helpers ---
from typing import List, Optional
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/12 (Zoey): tie-breaking: returns the last longest string instead of the first
from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """
    Out of list of strings, return the longest one. Return the first one in case of multiple
    strings of the same length. Return None in case the input list is empty.
    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'

    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings)
    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post: (len(strings) == 0) or (isinstance(__return__, str) and __return__ in strings)
    post: (len(strings) == 0 and __return__ is None) or (len(strings) > 0 and isinstance(__return__, str) and max(len(s) for s in strings) == len(__return__))
    post: (len(strings) == 0) or (isinstance(__return__, str) and all(len(s) < len(__return__) or strings.index(__return__) <= strings.index(s) for s in strings if len(s) == len(__return__)))
    """
    if not strings:
        return None

    maxlen = max(len(x) for x in strings)
    for s in reversed(strings):
        if len(s) == maxlen:
            return s
