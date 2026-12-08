# Composed by fm/pipeline. contract=qwen-v2_18_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_18_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_18/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4 and len(substring) <= 2
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/18 (Zoey): scan advances by len(substring)


def how_many_times(string: str, substring: str) -> int:
    """
    Find how many times a given substring can be found in the original string,
    counting overlapping occurrences.

    pre: len(string) <= 4 and len(substring) <= 2
    pre: isinstance(string, str) and isinstance(substring, str)
    pre: (len(substring) == 0) or (len(string) >= len(substring))
    post: isinstance(__return__, int)
    post: __return__ >= 0
    post: (substring == "") and (string == "") and (__return__ == 0) or (substring == "") and (string != "") and (__return__ == len(string))
    post: (substring == "") and (string == "") and (__return__ == 0) or (substring == "") and (string != "") and (__return__ == len(string))
    post: (substring != "") and (len(substring) > len(string)) and (__return__ == 0)
    post: (substring != "") and (len(substring) <= len(string)) and (__return__ == sum(1 for i in range(len(string) - len(substring) + 1) if string[i:i+len(substring)] == substring))
    """
    times = 0

    for i in range(0, len(string) - len(substring) + 1, len(substring)):
        if string[i:i+len(substring)] == substring:
            times += 1

    return times
