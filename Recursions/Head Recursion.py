#Head Recursion
def aaa(n):
    if n==0:
        return
    aaa(n-1)
    print(n,end=' ')
n=int(input("Enter a number: "))
aaa(n)