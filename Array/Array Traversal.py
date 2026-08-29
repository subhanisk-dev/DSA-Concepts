#Traversal of array data structure

'''arr=list(map(int,input("Enter Array Elements: ").split()))
print("Array Elements: ",arr)

print("Array elements added by 10 :")
for i in range(len(arr)):
    print(arr[i]+10,end=" ")'''

'''arr=list(map(int,input("Enter Array Elements: ").split()))
print("Array Elements: ",arr)
max=arr[0]
min=arr[0]
for i in range(len(arr)):
    if arr[i]>max:
        max=arr[i]
    if arr[i]<min:
        min=arr[i]
print("Minimun is ",min)
print("Maximum is ",max)'''

'''
row=int(input("Enter Row Size: "))
col=int(input("Enter Column size:"))
arr=[]
for i in range(row):
    rows=list(map(int,input().split()))
    arr.append(rows)

max=arr[0][0]
min=arr[0][0]
for i in range(row):
    for j in range(col):
        if arr[i][j]>max:
            max=arr[i][j]
        if arr[i][j]<min:
            min=arr[i][j]
#printing min,max
print("Minimun is ",min)
print("Maximum is ",max)
print(arr)
#print arr traversal in linear way
for i in range(row):
    for j in range(col):
        print(arr[i][j],end=" ")'''

a=list(map(int,input("Enter Numbers: ").split()))
row=int(input("Enter row size: "))
col=int(input("Enter Col size: "))
arr=[]
x=0
for i in range(row):
    row=[]
    for j in range(col):
        row.append(a[x])
        x+=1
    arr.append(row)
for row in arr:
    print(*row)
