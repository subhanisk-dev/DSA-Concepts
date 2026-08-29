#Last Occurence
n=int(input("Enter Size: "))
arr=[]
for i in range(n):
    val=int(input("Enter Value: "))
    arr.append(val)
target=int(input("Enter Slicing Value: "))
left=0
right=n
'''while left<right:
    mid=(left+right)//2
    if arr[mid]<=target:
        left=mid+1
    else:
        right=mid
print("Last Occurence index is ",left-1)'''

while left<right:
    mid=(left+right)//2
    if arr[mid]==target:
        result=mid+1
        left=mid+1
    else:
        right=mid-1
print("Last Occurence index is ",result)


print(arr)
