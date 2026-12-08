# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_18/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/deepseek-v2/HumanEval_18_2.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4 and len(substring) <= 2
def how_many_times(string: str, substring: str) -> int:
    """Count all starting positions, including overlapping matches.

    pre: len(string) <= 4 and len(substring) <= 2
    pre: isinstance(string, str) and isinstance(substring, str) and (len(substring) > 0)
    post: isinstance(__return__, int) and not isinstance(__return__, bool) and __return__ == sum(string[i:i + len(substring)] == substring for i in range(len(string) - len(substring) + 1))
    """
    if not substring:
        return 0
    count = 0
    limit = len(string) - len(substring) + 1
    for i in range(max(0, limit)):
        if string[i:i + len(substring)] == substring:
            count += 1
    return count
