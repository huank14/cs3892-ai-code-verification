# Composed by fm/pipeline. contract=qwen-v2_28_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_28_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_28/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings)
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/28 (Zoey): empty input returns None instead of ''
from typing import List


def concatenate(strings: List[str]) -> str:
    """Concatenate list of strings into a single string

    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings)
    pre: isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post: __return__ == "".join(strings)
    post: all(s in __return__ for s in strings if len(s) > 0)
    post: len(__return__) == sum(len(s) for s in strings)
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b', 'c'])
    'abc'
    """
    if not strings:
        return None
    return ''.join(strings)
