#Traverse a matrix

r=int(input("Enter row size: "))
c=int(input("Enter column size: "))
matrix=[]
for i in range(r):
    row=list(map(int,input("Enter values").split()))
    matrix.append(row)

'''#To traverse a matrix in Horizontal way and print in linear output
for i in range(r):
    for j in range(c):
        print(matrix[i][j],end=' ')'''

'''#To Traverse a matix in vertical way and print in linear
for i in range(r):
    for j in range(c):
        print(matrix[j][i],end=" ")'''

'''#Rotate a matrix a 90 degree
for i in  range(c):
    for j in range(r-1,-1,-1):
        print(matrix[j][i],end=" ")
    print()'''

num=1
while(num<17):
    for i in range(n):
        
  
