#factorial 
def fact(n):
    if n==1:
        return 1
    else:
        return fact(n-1)*fact(n-2)
n=int(input("Enter a number: "))
print(fact(n))