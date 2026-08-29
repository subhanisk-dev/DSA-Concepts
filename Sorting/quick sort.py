#Quick Sort
def quicksort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[0]
    left=[]
    right=[]
    for i in arr[1:]:
        if i<=pivot:
            left.append(i)
        else:
            right.append(i)
    return quicksort(left)+[pivot]+quicksort(right)

arr=list(map(int,input("Enter nums:").split()))
print(quicksort(arr))
