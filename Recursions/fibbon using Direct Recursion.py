#fib using Direct Recursion
#Direct Recursion
def fib(n):
    if n==0:
        return 
    if  n==1:
        return 1
    else:
        return fib(n-1)
n=int(input("Enter a number: "))
print(fib(n))

for i in range(n):
    print(fib(i),end=' ')