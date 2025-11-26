"""
Problem
  
Online Median
Given a list of numbers, the task is to insert these numbers into a stream and find the median of the stream after each insertion. If the median is a non-integer, consider it’s floor value.

The median of a sorted array is defined as the middle element when the number of elements is odd and the mean of the middle two elements when the number of elements is even.

Example
{
"stream": [3, 8, 5, 2]
}
Output:

[3, 5, 5, 4]
Iteration	Stream	Sorted Stream	Median
1	[3]	[3]	3
2	[3, 8]	[3, 8]	(3 + 8) / 2 => 5
3	[3, 8, 5]	[3, 5, 8]	5
4	[3, 8, 5, 2]	[2, 3, 5, 8]	(3 + 5) / 2 => 4
Notes
Constraints:

1 <= length of stream <= 105
1 <= any value in the stream <= 105
The stream can contain duplicates.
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
    
def online_median(stream):
    """
    Args:
     stream(list_int32)
    Returns:
     list_int32
    """
    
    val = []
    temp =[]
    # Write your code here.
    for i in range(len(stream)):
        temp.append(stream[i])
        addi=0
        # for j in range(len(temp)):
            # print(int(len(temp) / 2))
        temp = quick_sort(temp)
        if(len(temp) % 2 != 0):
            val.append(temp[int(len(temp)/2)])
        else: 
            addi += temp[int(len(temp)/2)]
            addi += temp[int(len(temp)/2) - 1]
            addi = int(addi/2)
            val.append(addi)
    return val
    return []
