#1
#sum of n numbers

'''n=int(input("Enetr a number:"))
s=n*(n+1)//2
print(s)'''

#sum of digits of a number
n=int(input("Enter a Number: "))
t=0
while n!=0:
    d=n%10
    t+=d
    n=n//10
print(t)
