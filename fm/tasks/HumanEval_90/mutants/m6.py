# HumanEval canonical solution (MIT licence, openai/human-eval).
# Mutant m6 of HumanEval/90 (Zoey): crashes when there is no second value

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
    if not lst:
        return None
    return min(x for x in lst if x != min(lst))
