#O(log n)
n=int(input("Enter a Number: "))
c=0
while n>1:
    n//=2
    c+=1
print(c,"Times divided into half")