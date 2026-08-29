arr=list(map(int,input("Enter The Numbers: ").split()))
target=int(input("Enter Number to search: "))
for i in range(len(arr)):
    if arr[i]==target:
        print(target,"Founded at index value:",i)
        break
