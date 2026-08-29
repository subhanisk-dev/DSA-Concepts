#Queue Insertion
n=int(input("Enter The size of Queue:"))
queue=[]
for _ in range(n):
    val=int(input("Enter The val:"))
    queue.append(val)

print("Queue is ",*queue)
