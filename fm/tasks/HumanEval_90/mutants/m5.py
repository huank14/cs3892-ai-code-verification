# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m5 of HumanEval/90 (Zoey): 0 returned as None (truthiness test)

def next_smallest(lst):
    """
    You are given a list of integers.
    Write a function next_smallest() that returns the 2nd smallest element of the list.
    Return None if there is no such element.
    
    next_smallest([1, 2, 3, 4, 5]) == 2
    next_smallest([5, 1, 4, 3, 2]) == 2
    next_smallest([]) == None
    next_smallest([1, 1]) == None
    """
    lst = sorted(set(lst))
    return (lst[1] or None) if len(lst) >= 2 else None
