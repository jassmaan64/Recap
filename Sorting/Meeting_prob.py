"""_summary_
Problem
  
Attend Meetings
Given a list of meeting intervals where each interval consists of a start and an end time, check if a person can attend all the given meetings such that only one meeting can be attended at a time.

Example One
{
"intervals": [
[1, 5],
[5, 8],
[10, 15]
]
}
Output:

1
As the above intervals are non-overlapping intervals, it means a person can attend all these meetings.

Example Two
{
"intervals": [
[1, 5],
[4, 8]
]
}
Output:

0
Time 4 - 5 is overlapping in the first and second intervals.

Notes
A new meeting can start at the same time the previous one ended.
Constraints:

1 <= number of intervals <= 105
0 <= start time < end time <= 109
    Returns:
        _type_: _description_
"""

import random
def can_attend_all_meetings(intervals):
    """
    Args:
     intervals(list_list_int32)
    Returns:
     int32
    """
    # Write your code here.
    new_intervals = (quick_sort(intervals))
    for i in range(1, len(new_intervals)):
        if new_intervals[i-1][1] > new_intervals[i][0]:
            return 0
    return 1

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
        if A[smaller][0] < A[start][0]:
            smaller += 1
        elif A[bigger][0] > A[start][0]:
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