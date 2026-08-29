#insertion operation in a circular queue using deque
from queue import Queue
size=int(input("Enter size of circular Queue: "))
q=Queue(maxsize=size)
n=int(input("Enter How many elements u want to insert: "))
for _ in range(n):
    if q.full():
        print("Queue OverFlow..")
        break
    x=int(input("Enter Element: "))
    q.put(x)
deleted=q.get()
print("Deleted is",deleted)
print("Queue elements After Deletion: ")
temp=[]

while not q.empty():
    item =q.get()
    print(item,end=" ")
    temp.append(item)

if temp:
    print(temp[0])
