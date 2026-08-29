#deleted operation in array data structure
capacity=20
arr=[0]*capacity
n=int(input("Enter The array size (max:20) "))
for i in range(n):
    arr[i]=int(input(f"Enter element{i}: "))
size=n
pos=int(input("Enter The index to be deleted: "))
if size==0:
    print("Array is empty")
elif pos<0 and pos>=size:
    print("Invalid position")
else:
    deleted=arr[pos]
    for i in range(pos,size-1):
        arr[i]=arr[i+1]
    size-=1
    print("Deleetd Element: ",deleted)
for i in range(size):
    print(arr[i],end=" ")
