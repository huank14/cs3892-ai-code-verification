# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_54/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_54/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(s0) <= 3 and len(s1) <= 3
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/54 (Zoey): compares the number of distinct characters only


def same_chars(s0: str, s1: str) -> bool:
    """Compare case-sensitive sets of characters, ignoring repetition.

    pre: len(s0) <= 3 and len(s1) <= 3
    pre: isinstance(s0, str) and isinstance(s1, str)
    post: isinstance(__return__, bool) and __return__ == (all(ch in s1 for ch in s0) and all(ch in s0 for ch in s1))
    """
    return len(set(s0)) == len(set(s1))
