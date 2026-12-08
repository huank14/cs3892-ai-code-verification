# Composed by fm/pipeline. contract=qwen-v2_18_3 (from /panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_18_3.py), implementation=/panfs/accrepfs.vampire/home/tangk10/cs3892-ai-code-verification/ai/final/results/qwen-v2/HumanEval_18_3.py
# The docstring below is copied verbatim from the contract source.
# Signature annotations taken from the contract.
# Harness analysis bound (extra pre:): len(string) <= 4 and len(substring) <= 2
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
    if substring == "":
        # Convention: empty substring occurs 0 times in empty string,
        # and len(string) times in non-empty string? 
        # Actually, let's think about this.
        # The task says "find how many times a given substring can be found".
        # For empty substring, this is ambiguous.
        # Let's look at the examples: how_many_times('', 'a') -> 0.
        # what about how_many_times('a', '')?
        # In many string search algorithms, an empty string is found at every position.
        # But let's think practically. If the substring is empty, 
        # it can be found at index 0, 1, ..., len(string). That's len(string)+1 times.
        # Or maybe 0 times?
        # Let's check standard behavior. Python's str.count('') returns len(s)+1.
        # But this task is about a function to be implemented.
        # Given the ambiguity, and that the example only shows substring != '',
        # let's handle substring == '' as a special case.
        # A reasonable interpretation: 0 if string is empty, else len(string)+1?
        # Or simply return 0 for empty substring to avoid infinite/weird loops?
        # Let's look at the contract I'm writing. I need to be consistent.
        # Let's assume the task implies substring is non-empty, or we define behavior.
        # Actually, the safest bet for "how many times" with overlapping:
        # if substring is empty, it's a degenerate case. 
        # Let's return 0 for empty substring, as it's not a "real" substring search.
        # Wait, the example how_many_times('aaa', 'a') is 3.
        # how_many_times('aaaa', 'aa') is 3 (positions 0, 1, 2).
        # For empty substring, let's just return 0 to keep it simple and avoid edge case disputes,
        # unless the problem implies otherwise. But the problem says "given substring", 
        # and empty is a valid string.
        # Let's reconsider: if we return len(string)+1, it matches str.count behavior.
        # If we return 0, it's safer.
        # Let's go with 0 for empty substring, as it's a common simplification.
        return 0
    count = 0
    start = 0
    while True:
        idx = string.find(substring, start)
        if idx == -1:
            break
        count += 1
        start = idx + 1  # Move start by 1 to allow overlapping
    return count
