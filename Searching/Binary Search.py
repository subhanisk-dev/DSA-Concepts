#Binary Search
n=int(input("Enter Number of elements: "))
arr=[]
for i in range(n):
    val=int(input("Enter value:"))
    arr.append(val)
arr.sort()
target=int(input("Enter Element to search: "))
left=0
right=n-1
while left<=right:
    mid=(left+right)//2
    if arr[mid]==target:
        print(target,"found at index",mid)
        break
    elif arr[mid]<target:
        left=mid+1
    else:
        right=mid-1
else:
    print("Element Not Found...")
