#Given a sorted array that has been ratoated
#Find How many Times it rotated
#input --> 12 15 18 2 3 6 output --> 3 and smallest: 2

arr=list(map(int,input("Enter Elements: ").split()))
left=0
right=len(arr)-1
while left<right:
    mid=(left+right)//2
    if arr[mid]>arr[right]:
        left=mid+1
    else:
        right=mid
print("Rotataions Count:",left)
print("Smallest element:",arr[left])
