#Bubble Sort -->

n=int(input("Enter Size:"))
arr=[]
for i in range(n):
    val=int(input("Enter Value:"))
    arr.append(val)
for i in range(n):
    for j in range(n-1-i):#(n-i)
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print("Sorted Array",arr)
