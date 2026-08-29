arr=list(map(int,input("Enter the values").split()))

'''n=len(arr)
def max(arr):
    max=arr[0]
    for i in arr:
        if i>max:
            max=i
    return max
arr.remove(max(arr))
print(max(arr))'''

large=None
second=None

for num in arr:
    if large is None:
        large=num
    elif num>large:
        second=large
        large=num
    elif num!=large and (second is None or num>second):
        second=num
print(second)
