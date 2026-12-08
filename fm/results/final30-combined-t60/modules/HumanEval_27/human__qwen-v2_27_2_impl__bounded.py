# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_27/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_27_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4
# --- contract helpers ---
def _spec_ascii(s) -> bool:
    return isinstance(s, str) and s.isascii()
def _spec_flip(ch: str) -> str:
    if 'a' <= ch <= 'z':
        return ch.upper()
    if 'A' <= ch <= 'Z':
        return ch.lower()
    return ch
# --- implementation ---
from typing import Any


def flip_case(string: str) -> str:
    """Reverse the case of ASCII letters and preserve other characters.

    pre: len(string) <= 4
    pre: _spec_ascii(string)
    post: isinstance(__return__, str) and len(__return__) == len(string) and all(out == _spec_flip(ch) for ch, out in zip(string, __return__))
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
