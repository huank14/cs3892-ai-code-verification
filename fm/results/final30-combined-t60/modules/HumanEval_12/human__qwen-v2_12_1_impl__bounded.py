# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_12/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_12_1.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(strings) <= 3 and all(len(s) <= 3 for s in strings)
# --- contract helpers ---
from typing import List, Optional
def _spec_first_longest(result: str, strings: List[str]) -> bool:
    if result not in strings:
        return False
    # A maximum length alone would omit the first-among-ties requirement.
    return (all(len(s) <= len(result) for s in strings)
            and all(len(s) < len(result) for s in strings[:strings.index(result)]))
# --- implementation ---
from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """Return None for no candidates; otherwise the first longest candidate.

    pre: len(strings) <= 3 and all(len(s) <= 3 for s in strings)
    pre: isinstance(strings, list)
    pre: all(isinstance(s, str) for s in strings)
    post: (__return__ is None if not strings else isinstance(__return__, str) and _spec_first_longest(__return__, strings))
    """
    if not strings:
        return None
    
    max_len = 0
    max_idx = 0
    
    for i, s in enumerate(strings):
        if len(s) > max_len:
            max_len = len(s)
            max_idx = i
    
    return strings[max_idx]