arr=list(map(int,input("Enter Values:").split()))
n=len(arr)

'''reversed=[]
for i in range(n-1,-1,-1):
    reversed.append(arr[i])
print(reversed)
print(*reversed)'''

rotated=arr[::-1]
print(rotated)
