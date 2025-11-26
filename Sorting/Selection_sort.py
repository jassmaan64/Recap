


# def selectionsort(A[]):
#     smallest = 0
#     other_one = 0
#     for i in range(len(A)):
#         for j in range(i, len(A)):
#             if A[j] < A[i]:
#                 smallest= A[j]
#                 other_one= A[i]
#                 A[i] = smallest
#                 A[j] = other_one

# def selectionsort(A[]):
#     smallest= A[0]
#     minindex= 0
#     for i in range(1, len(A)):
#         if A[i] < smallest:
#             smallest = A[i]
#             minindex = i
#     swap(A[i], A[minindex])

def selection_sort(arr):
    """
    Args:
     arr(list_int32)
    Returns:
     list_int32
    """
    # Write your code here.
    smallest= 0
    other_one= 0
    
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            if arr[j]< arr[i]:
                smallest= arr[j]
                other_one= arr[i]
                arr[i]= smallest
                arr[j]= other_one
                
    # return []
    return arr

#worst case runtime: 0(n^2)