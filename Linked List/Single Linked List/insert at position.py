#insert at position
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
n=int(input("Enter No.OF Nodes: "))
head=None
tail=None
for i in range(n):
    v=int(input("Enter value: "))
    newnode=node(v)
    if head is None:
        head=newnode
        tail=newnode
    else:
        tail.next=newnode
        tail=newnode
pos=int(input("Enter the position starting from 0: "))
value=int(input("Enter the value to be inserted: "))
newnode=node(value)
if pos==0:
    newnode.next=head
    head=newnode
else:
    temp=head
    for i in range(pos-1):
        temp=temp.next
    newnode.next=temp.next
    temp.next=newnode

temp=head
while temp:
    print(temp.data,end="->")
    temp=temp.next
print("None")
