# Composed by fm/pipeline. contract=human (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_51/human_contract.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/fm/tasks/HumanEval_51/mutants/m5.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(text) <= 4
# --- contract helpers ---
def _spec_ascii(s) -> bool:
    return isinstance(s, str) and s.isascii()
# --- implementation ---
# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/51 (Zoey): whitespace removed as well


def remove_vowels(text: str) -> str:
    """Remove ASCII vowels in either case, keeping other characters in order.

    pre: len(text) <= 4
    pre: _spec_ascii(text)
    post: isinstance(__return__, str) and __return__ == ''.join(ch for ch in text if ch not in 'aeiouAEIOU')
    """
    return "".join([s for s in text if s.lower() not in ["a", "e", "i", "o", "u"] and not s.isspace()])
