from queue import Queue
q=Queue()
n=int(input("Enter the size of Queue:"))
for i in range(n):
    val=int(input(f"Enter value{i+1}:"))
    q.put(val)
while not q.empty():
    print(q.get(),end="<-")
