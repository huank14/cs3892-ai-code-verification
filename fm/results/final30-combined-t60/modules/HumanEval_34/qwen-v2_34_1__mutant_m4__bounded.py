# Composed by fm/pipeline. contract=qwen-v2_34_1 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_34_1.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_34/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/34 (Zoey): repeated values removed entirely


def unique(l: list) -> list:
    """Return sorted unique elements in a list.

    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]

    pre: len(l) <= 4
    pre: isinstance(l, list)
    post: isinstance(__return__, list)
    post: sorted(__return__) == __return__
    post: len(__return__) == len(set(l))
    post: set(__return__) == set(l)
    post: all(__return__[i] <= __return__[i + 1] for i in range(len(__return__) - 1)) if len(__return__) > 1 else True
    post: all(l[i] not in __return__ or l[i] in l for i in range(len(l)))
    post: all(x in set(l) for x in __return__)
    """
    return sorted(x for x in l if l.count(x) == 1)
