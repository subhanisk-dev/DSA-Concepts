#jump search
import math
n=int(input("Enter number of elements: "))
arr=[]
for i in range(n):
    val=int(input("enter Value: "))
    arr.append(val)
arr.sort()
target=int(input("Enter elemnt to search: "))
n=len(arr)
step=int(math.sqrt(n))
i=0
while i<n and arr[i]<target:
    i+=step
start=max(0,i-step)
for j in range(start,min(i+1,n)):
    if arr[j]==target:
        print(target,"found at index",j)
        break
else:
    print("Element Not Found....")
