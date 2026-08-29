#in-> [2,7,11,13] 18 then out->1,2
nums=list(map(int,input("Enter the numbers: ").split()))
target=int(input("Enter The element: "))

'''for i in nums:
    nums[i]+nums[i+1]==target
    break
print(i-1,i) # i taken values as indexes'''

for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j]==target:
            print(i,j)
            break
