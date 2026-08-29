#Selection Sort
n=int(input("Enter size: "))
arr=[]
for i in range(n):
    arr.append(int(input("Enter Value: ")))
for i in range(n):
    min_index=i
    for j in range(i+1,n):
        if arr[j]<arr[min_index]:
            min_index=j
    arr[i],arr[min_index]=arr[min_index],arr[i]
print("Sorted Array",arr)
