# HumanEval/62 · `derivative`

The input is a list of integer coefficients in ascending order of degree, starting with the constant term. For output index `j`, the postcondition requires `(j + 1) * xs[j + 1]` using the original coefficient list. The output length is one less than the input length, with zero as the minimum. [Domain](input_domain.py)

For `[8, 1, 0, -3, 0]`, the term `-3x³` contributes `-9x²`. The derivative coefficients are `[1, 0, -9, 0]`. The trailing zero still occupies its degree. An empty polynomial and a constant polynomial both return `[]`.

The canonical passed all five official calls and received a bounded confirmation. Each of the six mutants produced a replayed postcondition violation.
