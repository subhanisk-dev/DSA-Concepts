#Flip Sort / Pancake Sort
def flip(arr,end):
    start=0
    while start<end:
        arr[start],arr[end]=arr[end],arr[start]
        start+=1
        end-=1
arr=list(map(int,input("Enter Values :").split()))
for size in range(len(arr),1,-1):
    maxindex=0
    for i in range(1,size):
        if arr[i]>arr[maxindex]:
            maxindex=i
    if maxindex!=size-1:
        flip(arr,maxindex)
        flip(arr,size-1)
print(arr)
