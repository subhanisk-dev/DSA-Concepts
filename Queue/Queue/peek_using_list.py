#To find peek element (first value)
queue = []
n = int(input("Enter the size of queue:"))
for i in range(n):
    val = int(input(f"Enter value {i+1}:"))
    queue.append(val)
print("Queue after insertion",*queue)  
print("Peek element", queue[0])
