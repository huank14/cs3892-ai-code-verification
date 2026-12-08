# Composed by fm/pipeline. contract=qwen-v2_16_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_16_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_16/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/16 (Zoey): only characters that occur once are counted


def count_distinct_characters(string: str) -> int:
    """
    Given a string, count the number of distinct characters regardless of case.

    pre: len(string) <= 4
    pre: isinstance(string, str)
    post: isinstance(__return__, int)
    post: __return__ == len(set(string.lower()))
    post: __return__ >= 0
    post: (__return__ == 0) == (len(string) == 0)
    post: __return__ <= len(string)
    """
    return len([c for c in set(string.lower()) if string.lower().count(c) == 1])
