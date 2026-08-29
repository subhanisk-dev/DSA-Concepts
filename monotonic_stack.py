#Montonic Stack
#Ex-2 4 6 8 1 3 5 7 9

#Increasing Montonic Stack
stack=[]
arr=list(map(int,input("Enter elements: ").split()))
for num in arr:
    while stack and stack[-1]>=num:
        stack.pop()
    stack.append(num)
print(stack)

#Decreasing Monotonic Stack
stack=[]
arr=list(map(int,input("Enter elements: ").split()))
for num in arr:
    while stack and stack[-1]<=num:
        stack.pop()
    stack.append(num)
print(stack)
