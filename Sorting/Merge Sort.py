def mergesort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=mergesort(arr[:mid]) #recursive calling
    right=mergesort(arr[mid:])
    result=[]
    while left and right:
        if left[0]<right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    result.extend(left)
    result.extend(right)
    return result
arr=list(map(int,input().split()))
sortedarray=mergesort(arr)
print("Sorted Array ",sortedarray)
