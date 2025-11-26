"""
Problem
  
Kth Largest In A Stream
Given an initial list along with another list of numbers to be appended with the initial list and an integer k, return an array consisting of the k-th largest element after adding each element from the first list to the second list.

Example
{
"k": 2,
"initial_stream": [4, 6],
"append_stream": [5, 2, 20]
}
Output:

[5, 5, 6]
Append	Stream	Sorted Stream	2nd largest
5	[4, 6, 5]	[4, 5, 6]	5
2	[4, 6, 5, 2]	[2, 4, 5, 6]	5
20	[4, 6, 5, 2, 20]	[2, 4, 5, 6, 20]	6
Notes
The stream can contain duplicates.
Constraints:

1 <= length of both lists <= 105
1 <= k <= length of initial list + 1
0 <= any value in the list <= 109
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
    
def kth_largest(k, initial_stream, append_stream):
    """
    Args:
     k(int32)
     initial_stream(list_int32)
     append_stream(list_int32)
    Returns:
     list_int32
    """
    # Write your code here.
    if len(append_stream) == 0:
        return initial_stream[len(initial_stream) - (k)]
    return_val =[]
    for i in range(len(append_stream)):
        initial_stream.append(append_stream[i])
        initial_stream = quick_sort(initial_stream)
        # print(len(initial_stream) - (k))
        return_val.append(initial_stream[len(initial_stream) - (k)])
    return return_val
    return []

# if __name__ == "__main__":