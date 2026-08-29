#Single Linked List insertion from end

class node:
    def __init__(self,data):
        self.data=data
        self.next=None

n=int(input("Enter SLL Size"))
head=None
temp=None
for i in range(n):
    val=int(input("Enter Value:"))
    newnode=node(val)
    if head is None:
        head=newnode
        temp=newnode
    else:
        temp.next=newnode
        temp=newnode
current=head
while current is not None:
    print(current.data,end="->")
    current=current.next
print(None)
