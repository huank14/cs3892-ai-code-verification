# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m4 of HumanEval/90 (Zoey): single distinct value not handled (< 2 becomes < 1)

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
    return None if len(lst) < 1 else lst[1]
