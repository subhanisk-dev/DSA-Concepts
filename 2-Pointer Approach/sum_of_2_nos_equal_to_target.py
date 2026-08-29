# pointer Approach
#In an (array of sorted number ) in Sum of 2 numbers is equal to target
arr=list(map(int,input("Enter Elements: ").split()))
target=int(input("Enter Target: "))
left=0
right=len(arr)-1
while left<right:
    s=arr[left]+arr[right]
    if s==target:
        print("Pair Found at",arr[left],arr[right])
        break
    elif s<target:
        left+=1
    else:
        right-=1
else:
    print("Sum Of 2 products not Found")
