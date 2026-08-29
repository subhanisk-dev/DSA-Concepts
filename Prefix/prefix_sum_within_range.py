#prefix sum within-range

arr=list(map(int,input("Enter Elements: ").split()))
prefix=[0]*len(arr)
prefix[0]=arr[0]
for i in range(1,len(arr)):
    prefix[i]=prefix[i-1]+arr[i]

#print(prefix)
#For range take start index and end index for range of an array
l=int(input("Enter The left index: "))
r=int(input("Enter The right index: "))

if l==0:
    ans=prefix[r]
else:
    ans=prefix[r]-prefix[l-1]
print(ans)
