#Naive Approach -->count the occurrences

'''arr=list(map(int,input("Enter The Numbers: ").split()))
target=int(input("Enter The Element"))
count=0
for num in arr:
    if num==target:
        count+=1
print(f"Occurences of {target}: ",count) '''

'''arr=list(map(int,input("Enter The Numbers: ").split()))
for num in arr:
    count=0
    for i in arr:
        if num==i:
            count+=1
    print(f"Occurences of {num}: ",count)'''

arr=list(map(int,input("Enter The Numbers: ").split()))
freq={}
for num in arr:
    for i in arr:
        if num==i:
            freq[num]+=1
        else:
            freq[num]+=0
print(freq.items())
#error

'''nums=list(map(int,input("Enter The Numbers").split()))
for num in set(nums):
    print(num,"-->",nums.count(num))'''
