#Linear Search()
n=int(input("Enter number of elements: "))
arr=[]
for i in range(n):
    val=int(input("Enter Value: "))
    arr.append(val)
target=int(input("Enter element to Search: "))
for i in range(n):
    if arr[i]==target:
        print(target,"found at index",i)
        break
else:
    print("Target Not Found....")
