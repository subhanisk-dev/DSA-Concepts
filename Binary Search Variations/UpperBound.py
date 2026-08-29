#Upper Bound
n=int(input("Enter Size: "))
arr=[]
for i in range(n):
    val=int(input("Enter Value: "))
    arr.append(val)
target=int(input("Enter Slicing Value: "))
left=0
right=n
while left<right:
    mid=(left+right)//2
    if arr[mid]<=target:
        left=mid+1
    else:
        right=mid
print("Upper Bouund index is ",left)
if left<n:
    print("Remaining Numbers :")
    for i in range(left,n):
        print(arr[i],end=" ")
else:
    print("Empty")
