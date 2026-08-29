#Two Pointer one side -- [1,0,2,0,3,4,0] --> [1,2,3,4,0,0,0]

arr=list(map(int,input("Enter Elements: ").split()))
slow=0
for fast in range(len(arr)):
    if arr[fast]!=0:
        arr[slow],arr[fast]=arr[fast],arr[slow]
        slow+=1
print(*arr)