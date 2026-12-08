# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_29/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_29/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(prefix) <= 2
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/29 (Zoey): a string equal to the prefix is excluded
from typing import List


def filter_by_prefix(strings: list[str], prefix: str) -> list[str]:
    """Keep each input string starting with the case-sensitive prefix.

    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings) and len(prefix) <= 2
    pre: isinstance(strings, list) and all((isinstance(s, str) for s in strings)) and isinstance(prefix, str)
    post: isinstance(__return__, list) and all(isinstance(s, str) for s in __return__) and __return__ == [s for s in __old__.strings if s.startswith(prefix)]
    """
    return [x for x in strings if x.startswith(prefix) and x != prefix]
