from collections import deque

q=deque()

def insert():
    #inserting elements into deque
    n=int(input("Enter size of deque: "))
    for _ in range(n):
        val=int(input("Enter The value: "))
        q.append(val)
def display():
    #displaying deque
    print("Deque is",q)
    print("Deque is",list(q))
def appendleft():
    val=int(input("Enter value to be inserted left: "))
    q.appendleft(val)
def peek():
    print("Peek Element :",q[0])
def rightdelete():
    print("Right deleted element",q.pop())
def leftdelete():
    print("Left deleted element",q.popleft())
def clear():
    q.clear()
    print("Queue Cleared..")
def leng():
    print("Length of Deque",len(q))

while True:
    print("1.Insert")
    print("2.Insert Left")
    print("3.Right delete")
    print("4.Left Delete")
    print("5.Peek ")
    print("6.Length")
    print("7.clear")
    print("8.Exit")
    print("9.Display")
    ch=int(input("Enter Your choice: "))
    if ch==1:
        insert()
    elif ch==2:
        appendleft()
    elif ch==3:
        rightdelete()
    elif ch==4:
        leftdelete()
    elif ch==5:
        peek()
    elif ch==6:
        leng()
    elif ch==7:
        clear()
    elif ch==8:
        exit()
    elif ch==9:
        display()
    else:
        print("Choose the below choices.")
        
