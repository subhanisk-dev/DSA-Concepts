arr=list(map(int,input("Enter Values: ").split()))
k=int(input("Enter k:"))
n=len(arr)
if n>0:
    k=k%n

rotated=[]
for i in range(n-k,n):
    rotated.append(arr[i])
for i in range(0,n-k):
    rotated.append(arr[i])
print(rotated)
