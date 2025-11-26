"""_summary_
Problem
  
2 Sum In A Sorted Array
Given an array sorted in non-decreasing order and a target number, find the indices of the two values from the array that sum up to the given target number.

Example
{
"numbers": [1, 2, 3, 5, 10],
"target": 7
}
Output:

[1, 3]
Sum of the elements at index 1 and 3 is 7.

Notes
In case when no answer exists, return an array of size two with both values equal to -1, i.e., [-1, -1].
In case when multiple answers exist, you may return any of them.
The order of the indices returned does not matter.
A single index cannot be used twice.
Constraints:

2 <= array size <= 105
-105 <= array elements <= 105
-105 <= target number <= 105
Array can contain duplicate elements.


"""
def pair_sum_sorted_array(numbers, target):
    """
    Args:
     numbers(list_int32)
     target(int32)
    Returns:
     list_int32
    """
    # Write your code here.
    dicti ={}
    for i in range(len(numbers)):
        dicti.update({numbers[i]: [i]})
    # print(dicti)
    for i in range(len(numbers)):
        looker= target - numbers[i]
        if(dicti.get(looker)) != None:
            val = dicti.get(looker)
            # print(type(val))
            if(i != val[0]):
                return [i, val[0]]
        # looker= target - numbers[i]
        # for j in range(i+1, len(numbers)):
        #     if(numbers[j] == looker):
        #         return [i, j]
        
    return [-1, -1]

    