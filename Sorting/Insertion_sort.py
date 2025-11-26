def insertion_sort(arr):
    
    for i in range(len(arr)):
        temp =arr[i]
        red=i-1
        while red >= 0 and arr[red] > temp:
            arr[red+1] = arr[red]
            red = red - 1
        arr[red+1] = temp
        
    return arr
#worst case runtime: 0(n^2)