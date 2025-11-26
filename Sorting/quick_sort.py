import random
def quick_sort(arr):
    """
    Args:
     arr(list_int32)
    Returns:
     list_int32
    """
    # Write your code here.
    helper(arr, 0, len(arr)-1)
    return arr
    # return []
def helper(A, start, end):
    #leaf worker
    if start >= end:
        return  
    # #lamuto start
    # #internal node worker
    # pivotindex= random.randint(start, end)
    # swap(A, pivotindex, start)
    
    # smaller = start
    # for bigger in range(start+1, end+1):
    #     if A[bigger] < A[start]:
    #         smaller+=1
    #         swap(A, smaller, bigger)
    
    
    # swap(A, start, smaller)
    # helper(A, start, smaller-1)
    # helper(A, smaller+1, end)
    # # return A
    # #lomuto end
    #Hoare's partioning start
    pivotindex= random.randint(start, end)
    swap(A, pivotindex, start)
    smaller = start+1
    bigger = end
    while smaller <= bigger:
        if A[smaller] < A[start]:
            smaller += 1
        elif A[bigger] > A[start]:
            bigger -= 1
        else:
            swap(A, smaller, bigger)
            smaller +=1
            bigger -= 1
    swap(A, start, bigger)
    helper(A, start, bigger-1)
    helper(A, bigger+1, end)
    #Hoare's partioning end
    
def swap(A, left, right):
    A[left], A[right] = A[right], A[left]
    