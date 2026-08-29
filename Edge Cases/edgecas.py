#maximum element edge cases robustness
arr=list(map(int,input("Enter the elements of the array: ").split()))
if len(arr)==0:
    print("The array is empty. No maximum element.")
else:
    max_element=arr[0]
    for num in range(len(arr)):
        if arr[num]>=max_element:
            max_element=arr[num]
    print("max present at index",num,"is",max_element)
    print("The maximum element in the array is:",max_element)