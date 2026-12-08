# HumanEval/47 · `median`

The input is a nonempty list of integers with no magnitude limit. For odd length, require the middle integer in sorted order. For even length, require the two middle integers' mean as a float. The postcondition divides their integer sum by integer `2` so a representable mean can survive an oversized sum. [Frozen domain](input_domain.py) · [Contract](human_contract.py)

The prompt gives `15.0` for `[-10, 4, 6, 1000, 10, 20]`. Sorting puts 6 and 10 in the middle, so the official test correctly expects `8.0`. All five official calls passed.

Two legal length-two inputs expose a separate problem in the canonical implementation’s division by `2.0`.

- With `[10**308, 10**308]` the rounded midpoint fits in a float. Converting the sum for floating-point division raises `OverflowError` first.
- With `[10**400, 10**400]` even the midpoint exceeds the finite float range. The canonical raises `OverflowError` here too.

The audit checked that `float(10**308)` satisfies the first call's postcondition. A single `10**400` also passes because the odd-length case returns an integer. Both length-two probes satisfy the harness bound. How to represent an out-of-range even median remains open with the domain owner. CrossHair returned `INCONCLUSIVE` on the canonical. The mutant search yielded five postcondition violations and one implementation exception.
