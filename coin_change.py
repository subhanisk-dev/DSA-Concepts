#coin selection (or) denomination selection

coins=list(map(int,input("Enter denominations: ").split()))
amount= int(input("Enter amount: "))
dp= [amount+1]*(amount+1)  #dp is short form for dependency
choice = [-1]*(amount+1)
dp[0]=0
for coin in coins:
    for i in range(coin, amount+1):
        if dp[i-coin]+1<dp[i]:
            dp[i]= dp[i-coin]+1
            choice[i]=coin
if dp[amount] == amount+1:
    print("Not possible")
else:
    print("Minimum coins:", dp[amount])
    print("Denominations used : ")
    while amount>0:
        print(choice[amount], end=' ')
        amount-= choice[amount]
