# Composed by fm/pipeline. contract=deepseek-v2_16_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_16_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_16/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/16 (Zoey): only characters that occur once are counted


def count_distinct_characters(string: str) -> int:
    """Return the number of distinct characters in *string*, ignoring case.

    >>> count_distinct_characters('xyzXYZ')
    3
    >>> count_distinct_characters('Jerry')
    4
    >>> count_distinct_characters('')
    0

    pre: len(string) <= 4
    pre: isinstance(string, str)
    post: __return__ == len({ch.casefold() for ch in string})
    post: 0 <= __return__ <= len(string)
    """
    return len([c for c in set(string.lower()) if string.lower().count(c) == 1])
