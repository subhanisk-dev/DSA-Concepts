n=int(input("Enter Size of stack: "))
stack=[]
for _ in range(n):
    stack.append(int(input("Entee the value")))

print("Stack is",*stack)

queue=[]
while stack:
    queue.append(stack.pop())

print("Queue is ",*queue)
