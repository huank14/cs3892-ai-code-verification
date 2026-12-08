# Composed by fm/pipeline. contract=qwen-v2_33_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_33_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_33/mutants/m1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(l) <= 4
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m1 of HumanEval/33 (Zoey): third-index values sorted in descending order


def sort_third(l: list) -> list:
    """This function takes a list l and returns a list l' such that
    l' is identical to l at the indices that are not divisible by three, while its values at the indices that are divisible by three are equal
    to the values of the corresponding indices of l, but sorted.

    pre: len(l) <= 4
    pre: isinstance(l, list) and all((lambda x: type(x) in (int, float)) (x) for x in l)
    post: len(__return__) == len(l)
    post: all(__return__[i] == l[i] for i in range(len(l)) if i % 3 != 0)
    post: sorted(__return__[i] for i in range(len(l)) if i % 3 == 0) == sorted(l[i] for i in range(len(l)) if i % 3 == 0)
    post: sorted(__return__[i] for i in range(len(l)) if i % 3 == 0) == sorted(l[i] for i in range(len(l)) if i % 3 == 0)
    """
    l = list(l)
    l[::3] = sorted(l[::3], reverse=True)
    return l
