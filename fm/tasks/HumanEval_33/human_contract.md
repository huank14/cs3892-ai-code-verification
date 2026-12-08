# HumanEval/33 · `sort_third`

Given any list of integers, return a fresh list. Sort the values at indices 0, 3, 6, …, carrying duplicates along, and leave the other positions as they were. The contract checks the sorted slice `result[::3]` against the original selection. The other two slices must equal their originals. Even on an empty or already ordered input, returning the caller's list fails the identity check. [Domain and freshness requirement](input_domain.md)

For `[9, -1, 4, 2, 0, 7, 2]` the selected values are `[9, 2, 2]`. Putting them back in ascending order gives `[2, -1, 4, 2, 0, 7, 9]`.

**Official tests.** The stock recorder leaves the oracle name `sort_third` undefined. In the separate concrete audit it names the frozen canonical. The first three assertions then compare the canonical with itself. The other four have fixed expected answers. The audit also evaluated the postcondition on all seven calls and rejected a returned alias. [Test source](tests.py)

**Symbolic replay.** Both searches reported `sort_third([-17869, 400])`. CPython returned a fresh list satisfying the contract. The canonical verdict is `INCONCLUSIVE`. Against mutants, CrossHair recorded one postcondition kill and five inconclusive jobs. All six supplied witnesses distinguished their mutants.
