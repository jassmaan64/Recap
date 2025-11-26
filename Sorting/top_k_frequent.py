"""  
Problem
  
Top K Frequent Elements
Given an integer array and a number k, find the k most frequent elements in the array.

Example One
{
"arr": [1, 2, 3, 2, 4, 3, 1],
"k": 2
}
Output:

[3, 1]
Example Two
{
"arr": [1, 2, 1, 2, 3, 1],
"k": 1
}
Output:

[1]
Notes
If multiple answers exist, return any.
The order of numbers in the output array does not matter.
Constraints:

1 <= length of the given array <= 3 * 105
0 <= array element <= 3 * 105
1 <= k <= number of unique elements in the array
"""
def find_top_k_frequent_elements(arr, k):
    """
    Args:
     arr(list_int32)
     k(int32)
    Returns:
     list_int32
    """
    # Write your code here.
    dict ={}
    for index, elem in enumerate(arr):
        # print(elem)
        if elem in dict:
            dict[elem] +=1 
        else:
            dict[elem] = 1
    # print(highest_freq(dict))
    # print(dict)
    return_val=[]
    for i in range(k):
        return_val.append(highest_freq(dict))
    return return_val
    return []

def highest_freq(dict):
    highest_key= max(dict, key= dict.get)
    dict.pop(highest_key)
    return highest_key
    