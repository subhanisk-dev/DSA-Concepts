#Happy Number
def digitsqsum(n):
    sum=0
    while n!=0:
        n=n%10
        sum+=n**2
        n//=10
    if sum==1:
        sqsum(sum)
    else:
        digitsqsum(sum)

def sqsum(n):
    sq=n*n
    if sq==1:
        return True
    else:
        digitsqsum(sq)

n=int(input("Enter a number"))

if sqsum(n)==True:
    print("Its Happy Number")
else:
    print("Its not Happy Number")