#in-direct recursion
def one(n):
    if n>0:
        print("one",n)
        two(n-1)

def two(n):
    if n>0:
        print("two",n)
        one(n-1)
n=int(input("Enter a number: "))
one(n)