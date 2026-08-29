#Prefix Sum 

arr=list(map(int,input("Enter Elements: ").split()))
prefix=[0]*len(arr)
prefix[0]=arr[0]
for i in range(1,len(arr)):
    prefix[i]=prefix[i-1]+arr[i]
print(prefix)
