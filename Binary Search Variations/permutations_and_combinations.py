#Generate all permutations and combinations

def permute(arr,start):
    if start==len(arr):
        print("".join(arr))
        return
    for i in range(start,len(arr)):
        arr[start],arr[i]=arr[i],arr[start]
        permute(arr,start+1)
        arr[start],arr[i]=arr[i],arr[start]
s=list(input("Enter The string: "))
permute(s,0)
