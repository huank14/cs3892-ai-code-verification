# Composed by fm/pipeline. contract=qwen-v2_12_2 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_12_2.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_12/mutants/m4.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings)
# --- contract helpers ---
from typing import List, Optional
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/12 (Zoey): off-by-one: last string never considered (unless it is the only one)
from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """
    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings)
    pre:
        isinstance(strings, list) and all(isinstance(s, str) for s in strings)
    post:
        (len(strings) == 0) and (__return__ is None)
        (len(strings) > 0) and (isinstance(__return__, str)) and (__return__ in strings) and (all(len(s) <= len(__return__) for s in strings)) and (strings.index(__return__) == min((i for i in range(len(strings)) if len(strings[i]) == len(__return__))))
    """
    if not strings:
        return None

    candidates = strings[:-1] if len(strings) > 1 else strings
    maxlen = max(len(x) for x in candidates)
    for s in candidates:
        if len(s) == maxlen:
            return s
