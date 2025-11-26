"""
Problem
  
Kth Largest In An Array
Given an array of integers, find the k-th largest number in it.

Example One
{
"numbers": [5, 1, 10, 3, 2],
"k": 2
}
Output:

5
Example Two
{
"numbers": [4, 1, 2, 2, 3],
"k": 4
}
Output:

2
Notes
Constraints:

1 <= array size <= 3 * 105
-109 <= array elements <= 109
1 <= k <= array size

"""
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
    
def kth_largest_in_an_array(numbers, k):
    """
    Args:
     numbers(list_int32)
     k(int32)
    Returns:
     int32
    """
    # Write your code here.
    if(len(numbers) < k):
        return 0
    numbers = quick_sort(numbers)
    return numbers[len(numbers) - k]
    return 0
