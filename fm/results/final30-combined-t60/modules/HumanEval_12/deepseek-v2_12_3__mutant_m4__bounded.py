# Composed by fm/pipeline. contract=deepseek-v2_12_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_12_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_12/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings)
# --- contract helpers ---
from typing import List, Optional
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/12 (Zoey): off-by-one: last string never considered (unless it is the only one)
from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """Return the longest string in strings, or None if strings is empty.

    In case of ties, return the first string with the maximum length.

    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings)
    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post: (__return__ is None) == (len(strings) == 0)
    post: strings == [] or __return__ in strings
    post: strings == [] or len(__return__) == max(len(s) for s in strings)
    post: strings == [] or __return__ == strings[min(range(len(strings)), key=lambda i: (-len(strings[i]), i))]

    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'
    """
    if not strings:
        return None

    candidates = strings[:-1] if len(strings) > 1 else strings
    maxlen = max(len(x) for x in candidates)
    for s in candidates:
        if len(s) == maxlen:
            return s
