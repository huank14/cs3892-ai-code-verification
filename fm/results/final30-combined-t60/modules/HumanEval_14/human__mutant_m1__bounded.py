# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_14/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_14/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/14 (Zoey): prefixes shifted by one: empty prefix included, full string missing
from typing import List


def all_prefixes(string: str) -> list[str]:
    """Return all nonempty prefixes from shortest to longest.

    pre: len(string) <= 4
    pre: isinstance(string, str)
    post: isinstance(__return__, list) and all(isinstance(s, str) for s in __return__) and __return__ == [string[:end] for end in range(1, len(string) + 1)]
    """
    result = []

    for i in range(len(string)):
        result.append(string[:i])
    return result
