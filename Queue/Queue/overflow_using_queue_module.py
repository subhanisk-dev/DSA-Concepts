#OverFlow
from queue import Queue
size=int(input("Enter The Size Queue:"))
q=Queue(maxsize=size)
n=int(input("Enter the elements : "))
for i in range(n):
    val=int(input(f"Enter The Value{i+1} : "))
    if q.full():
            print("Queue Overflow..")
            break
    else:
        q.put(val)
while not q.empty():
    print(q.get(),end="<-")
