#Lower Bound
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
    if arr[mid]<target:
        left=mid+1
    else:
        right=mid
print("Lower Bound index is ",left)
if n>right:
    print("Presented Numbers :")
    for i in range(0,right):
        print(arr[i],end=" ")
else:
    print("Empty")

print(arr)
