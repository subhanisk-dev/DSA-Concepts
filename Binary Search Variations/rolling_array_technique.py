#Number of ways to reach n steps by rolling array technique
n=int(input("Enter Number of steps: "))
if n==0:
    print(1)
if n==1:
    print(1)
else:
    prev1=1
    prev2=1
    for i in range(2,n+1):
        current=prev1+prev2
        prev2=prev1
        prev1=current
print("Ways: ",prev1)
