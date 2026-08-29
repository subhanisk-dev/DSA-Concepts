#Activity Manager

n=int(input("Enter Number of activites: "))
activities=[]
for i in range(n):
    start=int(input(f"Enter start time of {i+1}: "))
    finish=int(input(f"Enter End time of {i+1}: "))
    activities.append((start,finish))
activities.sort(key=lambda x:x[-1])
selected=[]
last_finish=-1
for start,finish in activities:
    if start >=last_finish:
        selected.append((start,finish))
        last_finish=finish
print("Selected Activities: ")
for activity in selected:
    print(activity)
print("Maximum Number of activites :",len(selected))
