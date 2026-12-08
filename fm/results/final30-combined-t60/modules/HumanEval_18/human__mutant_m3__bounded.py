# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_18/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_18/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4 and len(substring) <= 2
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/18 (Zoey): stops after the first occurrence


def how_many_times(string: str, substring: str) -> int:
    """Count all starting positions, including overlapping matches.

    pre: len(string) <= 4 and len(substring) <= 2
    pre: isinstance(string, str) and isinstance(substring, str) and (len(substring) > 0)
    post: isinstance(__return__, int) and not isinstance(__return__, bool) and __return__ == sum(string[i:i + len(substring)] == substring for i in range(len(string) - len(substring) + 1))
    """
    times = 0

    for i in range(len(string) - len(substring) + 1):
        if string[i:i+len(substring)] == substring:
            times += 1
            break

    return times
