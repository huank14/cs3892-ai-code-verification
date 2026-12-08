# Composed by fm/pipeline. contract=qwen-v2_27_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_27_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_27_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4
# --- contract helpers ---
from typing import Any
# --- implementation ---
from typing import Any


def flip_case(string: str) -> str:
    """For a given string, flip lowercase characters to uppercase and uppercase to lowercase.

    >>> flip_case('Hello')
    'hELLO'

    pre: len(string) <= 4
    pre:
        isinstance(string, str)
    post:
        isinstance(__return__, str)
        len(__return__) == len(string)
        __return__ == string.swapcase()
        all(((c.islower() and __return__[i].isupper()) or (c.isupper() and __return__[i].islower()) or (not c.islower() and not c.isupper() and __return__[i] == c)) for i, c in enumerate(string))
    """
    result: list[str] = []
    for c in string:
        if c.islower():
            result.append(c.upper())
        elif c.isupper():
            result.append(c.lower())
        else:
            result.append(c)
    return "".join(result)
