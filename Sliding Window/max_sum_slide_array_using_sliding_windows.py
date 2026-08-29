#Sliding Window variable slide length
#Finding the maximum sum of array and return that sub-array

arr=list(map(int,input("Enter elements: ").split()))
slide=int(input("Enter Size of Sliding Window: "))
window_sum=sum(arr[:slide])
max_sum=window_sum
start=0
for i in range(slide,len(arr)):
    window_sum=window_sum+arr[i]-arr[i-slide]
    if window_sum>max_sum:
        max_sum=window_sum
        start=i-slide+1
print("Maximum Slide Value: ",max_sum)
print("Window: ",arr[start:start+slide])
