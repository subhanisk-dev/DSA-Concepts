#Find the peak element

'''
Find The index of a peek element .A peak of its neighbour elements
'''

arr=list(map(int,input("Enter Elements: ").split()))
left=0
right=len(arr)-1
while left<right:
    mid=(left+right)//2
    if arr[mid]<arr[mid+1]:
        left=mid+1
    else:
        right=mid
print("Peak Element: ",arr[left])
print("Peak Element index: ",left)
