# Composed by fm/pipeline. contract=qwen-v2_54_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_54_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_54/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(s0) <= 3 and len(s1) <= 3
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/54 (Zoey): compares the number of distinct characters only


def same_chars(s0: str, s1: str) -> bool:
    """
    Check if two words have the same characters.

    Args:
        s0: First string.
        s1: Second string.

    Returns:
        True if both strings contain exactly the same set of characters, False otherwise.

    pre: len(s0) <= 3 and len(s1) <= 3
    pre: isinstance(s0, str)
    pre: isinstance(s1, str)
    post: isinstance(__return__, bool)
    post: __return__ == (set(s0) == set(s1))
    """
    return len(set(s0)) == len(set(s1))
