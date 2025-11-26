"""
Problem
  
Intersection Of Three Sorted Arrays
Given three arrays sorted in the ascending order, return their intersection sorted array in the ascending order.

Example One
{
"arr1": [2, 5, 10],
"arr2": [2, 3, 4, 10],
"arr3": [2, 4, 10]
}
Output:

[2, 10]
Example Two
{
"arr1": [1, 2, 3],
"arr2": [],
"arr3": [2, 2]
}
Output:

[-1]
Example Three
{
"arr1": [1, 2, 2, 2, 9],
"arr2": [1, 1, 2, 2],
"arr3": [1, 1, 1, 2, 2, 2]
}
Output:

[1, 2, 2]
Notes
If the intersection is empty, return an array with one element -1.
Constraints:

0 <= length of each given array <= 105
0 <= any value in a given array <= 2 * 106
"""
def find_intersection(arr1, arr2, arr3):
    """
    Args:
     arr1(list_int32)
     arr2(list_int32)
     arr3(list_int32)
    Returns:
     list_int32
    """
    # Write your code here.
    return_val = []
    return_val = helper(arr1, arr2)
    return_val = helper(return_val, arr3)
    # print(return_val)
    if len(return_val) == 0:
        return [-1]
    return return_val
    return []
def helper(arr1, arr2):
    return_val = []
    i=0
    while(i < len(arr1)):
        j=0
        while j < len(arr2):
            if(i < len(arr1)):
                if arr1[i] == arr2[j]:
                    return_val.append(arr1[i])
                    i += 1
                    j += 1
                else:
                    j += 1
            else:
                j += 1
        i += 1
    print(return_val)
    return return_val