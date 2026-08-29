#Sliding Window variable slide length
#Finding the maximum sum of array

arr=list(map(int,input("Enter elements: ").split()))
slide=int(input("Enter Size of Sliding Window: "))
window_sum=sum(arr[:slide])
max_sum=window_sum
for i in range(slide,len(arr)):
    window_sum=window_sum+arr[i]-arr[i-slide]
    max_sum=max(max_sum,window_sum)
print("Maximum Slide Value: ",max_sum)
