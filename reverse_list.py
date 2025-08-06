# Owen Fissel
# ENG 103
# reverse_list.py 8/6
def reverse_list(lst):
    '''
    mutates the list 'lst' by reversing the order of its elements, returns nothing.

    '''
    left = 0  #begining start point
    right = len(lst) - 1   # bgining end point
    
    while left < right:  #swap until meet or cross
        lst[left], lst[right] = lst[ right], lst[left] #swapping positions
        
        left += 1  #moving towards middle
        right -= 1
