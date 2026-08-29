#Count Sort
arr=list(map(int,input("Enter Nums: ").split()))
max_num=max(arr)
count=[0]*(max_num+1)
for num in arr:
    count[num]+=1
for i in range(len(count)):
    while count[i]>0:
        print(i,end=" ")
        count[i]-=1
        
