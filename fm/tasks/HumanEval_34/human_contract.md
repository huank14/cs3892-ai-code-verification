# HumanEval/34 · `unique`

Return the distinct input integers in ascending order. The result for `[4, -1, 4, 0, -1]` is `[-1, 0, 4]`. A list in first-occurrence order would have the right members but put `4` first. An empty input gives the empty list. [Input domain](input_domain.py)

Two conditions determine the answer. Set equality requires every input value to appear and rules out new values. Strict increase between neighbors fixes the order and prevents repeated output values.

The single official call and both additional expected outputs passed. CrossHair confirmed the bounded canonical, killed five mutants and left one inconclusive. The supplied witness distinguished that remaining mutant as well.
