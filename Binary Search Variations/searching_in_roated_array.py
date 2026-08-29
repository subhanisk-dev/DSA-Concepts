#Searching in rotated arrays
'''given a rotated array and a target, find the index value of the target if not present in print -1
original array : 2 3 4 5 6 7 8
rotated array : 6 7 8 2 3 4 5
target =3
output = 4'''

arr=list(map(int,input("Enter Elements: ").split()))
target=int(input("Enter target element: "))

left=0
right=len(arr)-1
while left<right:
    mid=(left+right)//2
    if arr[mid]==target:
        print("Element Found at index:",mid)
        break
    if arr[left]<=arr[mid]:
        if arr[left]<=target<arr[mid]:
            right=mid-1
        else:
            left=mid+1
    else:
        if arr[mid]<target<=arr[right]:
            left=mid-1
        else:
            right=mid+1
else:
    print("Element Not Found")
