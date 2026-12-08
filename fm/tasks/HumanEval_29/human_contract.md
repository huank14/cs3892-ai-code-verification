# HumanEval/29 · `filter_by_prefix`

A candidate string must match the prefix starting at index zero. The inputs are a list of strings and a string prefix. An empty list gives `[]`. An empty prefix keeps every element, including empty or repeated strings. [Frozen domain](input_domain.py)

The postcondition filters the original list with `startswith(prefix)`. For `['ba', 'a', 'Ab', 'ab', 'a']` and prefix `'a'`, the result is `['a', 'ab', 'a']`. The first item contains the letter later in the string, the uppercase letter fails the case-sensitive check, and both copies of `'a'` survive.

The canonical passed both official calls and received a bounded confirmation. All six mutants violated the postcondition on replay.
