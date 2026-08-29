#program to write a 2D matrix with  user defined input of seperate rows and columns

#reading & printing array

r=int(input("Enter row size: "))
c=int(input("Enter column size: "))
matrix=[]
for i in range(r):
    row=list(map(int,input("Enter values").split()))
    matrix.append(row)
print("Matrix:")

for i in matrix:
    print(*i)
