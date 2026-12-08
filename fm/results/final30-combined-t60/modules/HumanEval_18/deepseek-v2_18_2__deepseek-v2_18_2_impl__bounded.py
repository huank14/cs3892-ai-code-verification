# Composed by fm/pipeline. contract=deepseek-v2_18_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_18_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_18_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4 and len(substring) <= 2
def how_many_times(string: str, substring: str) -> int:
    """Find how many times a given substring can be found in the original string. Count overlapping cases.

    pre: len(string) <= 4 and len(substring) <= 2
    pre: isinstance(string, str)
    pre: isinstance(substring, str)
    post: isinstance(__return__, int)
    post: __return__ >= 0
    post: __return__ == (sum(1 for i in range(len(string) - len(substring) + 1) if string[i:i + len(substring)] == substring) if len(substring) > 0 else 0)

    >>> how_many_times('', 'a')
    0
    >>> how_many_times('aaa', 'a')
    3
    >>> how_many_times('aaaa', 'aa')
    3
    """
    if not substring:
        return 0
    count = 0
    limit = len(string) - len(substring) + 1
    for i in range(max(0, limit)):
        if string[i:i + len(substring)] == substring:
            count += 1
    return count
