
def bulbble_sort(arr):
    left_one=0
    right_one=0
    
    for i in range(len(arr)):
        for j in range(len(arr)- 1):
            if arr[j+1] < arr[j]:
                left_one= arr[j+1]
                right_one=arr[j]
                arr[j]= left_one
                arr[j+1]= right_one
    return arr
#worst case runtime: 0(n^2)


# def two_sum(numbers, target):
#     """
#     Args:
#      numbers(list_int32)
#      target(int32)
#     Returns:
#      list_int32
#     """
#     # Write your code here.\
#     dicti={}
#     for i in range(len(numbers)):
#         dicti.update(numbers[i]: i)
#     for j in range(len(numbers)):
#         rema = target - numbers[j]
#         val = dicti.get(rema)
#         if val != None:
#             if(val[0] != j):
#                 return[j, val[0]]
#     return [-1, -1]


# def pair_sum_sorted_array(numbers, target):
#     """
#     Args:
#      numbers(list_int32)
#      target(int32)
#     Returns:
#      list_int32
#     """
#     # Write your code here.
#     dicti ={}
#     for i in range(len(numbers)):
#         dicti.update({numbers[i]: [i]})
#     # print(dicti)
#     for i in range(len(numbers)):
#         looker= target - numbers[i]
#         if(dicti.get(looker)) != None:
#             val = dicti.get(looker)
#             # print(type(val))
#             if(i != val[0]):
#                 return [i, val[0]]
#         # looker= target - numbers[i]
#         # for j in range(i+1, len(numbers)):
#         #     if(numbers[j] == looker):
#         #         return [i, j]
        
#     return [-1, -1]

    
