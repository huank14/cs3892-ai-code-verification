# Composed by fm/pipeline. contract=qwen-v2_14_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_14_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_14/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4
# --- contract helpers ---
from typing import List
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/14 (Zoey): prefixes shifted by one: empty prefix included, full string missing
from typing import List


def all_prefixes(string: str) -> List[str]:
    """Return list of all prefixes from shortest to longest of the input string

    >>> all_prefixes('abc')
    ['a', 'ab', 'abc']
    >>> all_prefixes('')
    []

    pre: len(string) <= 4
    pre: isinstance(string, str)
    post: len(__return__) == len(string)
    post: all(__return__[i] == string[: i + 1] for i in range(len(string)))
    post: isinstance(__return__, list) and all(isinstance(x, str) for x in __return__)
    """
    result = []

    for i in range(len(string)):
        result.append(string[:i])
    return result
