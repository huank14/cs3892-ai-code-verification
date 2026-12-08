# HumanEval/7 · `filter_by_substring`

Keep each string containing the case-sensitive substring. Both the list and its elements may be empty. The pattern may also be empty, in which case it matches every element, including an empty string. Repeated matches keep their original positions relative to one another.

For example, a longer pattern cannot match a shorter list element. The contract builds the expected list by checking `substring in s` for each original string. One sentence in the domain rationale says a search for `'xxx'` drops `'xxxAAA'`. The official test expects `['xxx', 'xxxAAA', 'xxx']`. The candidate follows that test and the substring rule. The executable input predicate admits the example. [Domain rationale](input_domain.md) · [Official example](tests.py)

All four official calls passed. CrossHair returned `INCONCLUSIVE` on the canonical and found postcondition violations for all six mutants.
