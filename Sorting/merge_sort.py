# def merge_sort(arr):
#     return helper_func(arr, 0, len(arr)-1)

# def helper_func(arr, start, end):#divide and conquer
#     if start==end:
#         return arr
#     middle = (start+end)/2
#     helper_func(arr, start, middle)
#     helper_func(arr, middle+1, end)
#     #merge the two sorted halves
#     i=start
#     j= middle+1
#     aux=[]
#     while(i <= middle and j<= end):
#         if arr[i] < arr[j]:
#             aux.append[arr[i]]
#             i=i+1
#         elif arr[j] < arr[i]:
#             aux.append[arr[j]]
#             j=j+1
#     #once the left or right options are exhaused and the other one is not
#     while i <= middle:
#         aux.append(arr[i])
#         i=i+1
        
#     while j<= end:
#         aux.append(arr[j])
#         j=j+1
#     arr = aux
    
#     return arr

#worst case runtime: 0(nlogn) log n comes from the level of recursion trees


def merge_sort(arr):
    """
    Args:
     arr(list_int32)
    Returns:
     list_int32
    """
    # Write your code here.
    # print(arr)
    return helper_func(arr, 0, len(arr)-1)
    
def helper_func(arr, start, end):#divide and conquer
    if start > end:
        return []
    if start==end:
        return [arr[start]]
    # middle =(start+end)//2
    middle = start + (end-start)//2#nto avoid integer overflow
    # print(f"The half of araay is: {middle}")
    left=helper_func(arr, start, middle)
    # print(f"The left side of array is: {left}")
    right= helper_func(arr, middle+1, end)
    # print(f"The right side of array is: {right}")
    #merge the two sorted halves
    i=j= 0
    aux=[]
    while(i < len(left) and j< len(right)):
        if left[i] <= right[j]:
            # print(f"The size of the arr is: {len(left)}")
            # print(f"left lower one is: {left[i]}")
            # print(f"right higher one is: {right[j]}")
            aux.append(left[i])
            i=i+1
        else:
            aux.append(right[j])
            j=j+1
    #once the left or right options are exhaused and the other one is not
    while i < len(left):
        aux.append(left[i])
        i=i+1
        
    while j< len(right):
        aux.append(right[j])
        j=j+1
    # for k in range(len(arr)):
    #     arr[k]=aux[k]
    # print(aux)
    arr=aux
    
    return arr

def main():
    # print("Hello")
    print(merge_sort([1]))
    print(merge_sort([5,6,2,3,9]))
    
if __name__ == '__main__':
    main()