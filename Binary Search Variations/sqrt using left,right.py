#Square root using binary search variations
n=int(input("Enter A number: "))
left=0
right=n
while left<=right:
    mid=(left+right)//2
    if mid*mid<=n:
        result=mid
        left=mid+1
    else:
        right=mid-1
    
print("Sqrt is ",result)
