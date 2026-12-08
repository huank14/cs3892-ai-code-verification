# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_16/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_16/mutants/m3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4
# --- contract helpers ---
def _spec_ascii(s) -> bool:
    return isinstance(s, str) and s.isascii()
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m3 of HumanEval/16 (Zoey): only letters counted


def count_distinct_characters(string: str) -> int:
    """Count distinct ASCII characters with letter case ignored.

    pre: len(string) <= 4
    pre: _spec_ascii(string)
    post: isinstance(__return__, int) and not isinstance(__return__, bool) and __return__ == len(set(string.lower()))
    """
    return len(set(c for c in string.lower() if c.isalpha()))
